#!/usr/bin/env node
"use strict";

const fs = require("fs");

const POLICY = "aws-posture-signals-v1";
const PUBLIC_CIDRS = new Set(["0.0.0.0/0", "::/0"]);
const ADMIN_PORTS = [22, 3389];

function finding(id, severity, signalClass, where, direction, extra) {
  return Object.assign({ id, severity, class: signalClass, where, safe_direction: direction }, extra || {});
}

function strings(value) {
  if (typeof value === "string") return [value];
  if (Array.isArray(value) && value.every(item => typeof item === "string")) return value;
  if (value === undefined || value === null) return [];
  return null;
}

function principalStar(principal) {
  if (principal === "*") return true;
  if (principal === null || typeof principal !== "object" || Array.isArray(principal)) return false;
  return Object.values(principal).some(value => value === "*" || (Array.isArray(value) && value.includes("*")));
}

function iam(document) {
  let statements = document.Statement;
  if (statements && !Array.isArray(statements) && typeof statements === "object") statements = [statements];
  if (!Array.isArray(statements) || statements.length === 0) {
    return { policy: POLICY, status: "incomplete", findings: [], reasons: ["IAM document has no Statement"], uncertainties: [] };
  }
  const findings = [];
  for (let index = 0; index < statements.length; index += 1) {
    const statement = statements[index];
    const where = `Statement[${index + 1}]`;
    if (statement === null || typeof statement !== "object" || Array.isArray(statement)) {
      findings.push(finding("statement_not_object", "medium", "policy-shape", where, "Replace the statement with an object before judging its privilege."));
      continue;
    }
    if (statement.Effect !== "Allow") continue;
    const actions = strings(statement.Action);
    const resources = strings(statement.Resource);
    if (actions === null || resources === null) {
      findings.push(finding("statement_shape", "medium", "policy-shape", where, "Action and Resource must be strings or lists of strings for this check."));
      continue;
    }
    const hasCondition = statement.Condition && typeof statement.Condition === "object" && !Array.isArray(statement.Condition) && Object.keys(statement.Condition).length > 0;
    if (actions.some(item => item === "*" || item === "*:*")) {
      findings.push(finding("broad_action", "high", "least-privilege", where, "Replace Action * with the actions the workload uses. A broad allow is a smell, not a confirmed exploit."));
    } else if (actions.some(item => item.endsWith(":*"))) {
      findings.push(finding("service_wildcard", "medium", "least-privilege", where, "A service wildcard is broader than the call sites. Narrow it after checking the service authorization reference."));
    }
    if (resources.some(item => item === "*")) {
      findings.push(finding("unscoped_resource", "medium", "least-privilege", where, "Resource * is a review smell. Some AWS actions require it. Confirm against the service authorization reference before calling it a defect."));
    }
    if (principalStar(statement.Principal)) {
      findings.push(finding(
        "public_principal",
        hasCondition ? "medium" : "high",
        "trust-boundary",
        where,
        hasCondition
          ? "A condition is present. Confirm it is the intended account, organization or source boundary. This check does not evaluate the condition."
          : "An Allow with Principal * trusts every principal. Add the intended account, organization or service principal."
      ));
    }
    if (Object.prototype.hasOwnProperty.call(statement, "NotAction")) {
      findings.push(finding("notaction_allow", "medium", "least-privilege", where, "NotAction on Allow denies by omission and is easy to widen. List the actions that are actually required."));
    }
  }
  return { policy: POLICY, status: "ok", findings, reasons: ["static smell test; not IAM Access Analyzer"], uncertainties: [] };
}

function ports(rule) {
  if (Object.prototype.hasOwnProperty.call(rule, "port")) return [rule.port, rule.port];
  const start = Object.prototype.hasOwnProperty.call(rule, "from_port") ? rule.from_port : rule.FromPort;
  const end = Object.prototype.hasOwnProperty.call(rule, "to_port") ? rule.to_port : rule.ToPort;
  return [start, end];
}

function cidr(rule) {
  return rule.cidr || rule.CidrIp || rule.CidrIpv6;
}

function expand(document) {
  if (Array.isArray(document.rules)) return document.rules;
  const expanded = [];
  for (const permission of document.IpPermissions || []) {
    if (permission === null || typeof permission !== "object") continue;
    const ranges = [...(permission.IpRanges || []), ...(permission.Ipv6Ranges || [])];
    for (const item of ranges) {
      if (item === null || typeof item !== "object") continue;
      expanded.push({ protocol: permission.IpProtocol, from_port: permission.FromPort, to_port: permission.ToPort, cidr: item.CidrIp || item.CidrIpv6 });
    }
  }
  return expanded;
}

function securityGroup(document) {
  const rules = expand(document);
  if (!rules.length) return { policy: POLICY, status: "incomplete", findings: [], reasons: ["security group has no rules in the evidence"], uncertainties: [] };
  const findings = [];
  rules.forEach((rule, index) => {
    if (rule === null || typeof rule !== "object") return;
    if (!PUBLIC_CIDRS.has(cidr(rule))) return;
    const protocol = String(rule.protocol || rule.IpProtocol || "").toLowerCase();
    const [start, end] = ports(rule);
    const where = `rule[${index + 1}]`;
    const allPorts = protocol === "-1" || protocol === "all" || (start === 0 && end === 65535);
    let admin = false;
    let web = false;
    if (Number.isInteger(start) && Number.isInteger(end)) {
      admin = ADMIN_PORTS.some(port => start <= port && port <= end);
      web = start === end && (start === 80 || start === 443);
    }
    if (allPorts || admin) findings.push(finding("public_admin_exposure", "high", "network-exposure", where, "Remove 0.0.0.0/0 and ::/0 from administrative or all-port rules. Use a named network, a bastion boundary or a private path."));
    else if (web) findings.push(finding("public_web_listener", "info", "network-exposure", where, "A public web listener can be intentional. Confirm the application behind it is the one that should be reachable."));
    else findings.push(finding("public_cidr", "medium", "network-exposure", where, "A public CIDR is an exposure decision. Record why this port is reachable and who the caller is."));
  });
  return { policy: POLICY, status: "ok", findings, reasons: ["public CIDR smells only; private rules are not a proof of safety"], uncertainties: [] };
}

function cves(item) {
  const found = [];
  for (const vulnerability of item.Vulnerabilities || []) {
    if (vulnerability && typeof vulnerability.Id === "string" && vulnerability.Id.startsWith("CVE-")) found.push(vulnerability.Id);
  }
  return found;
}

function asff(item) {
  if (item === null || typeof item !== "object" || Array.isArray(item) || !(item.Id || item.Title)) {
    return { policy: POLICY, status: "rejected", findings: [], reasons: ["ASFF evidence needs Id or Title"], uncertainties: [] };
  }
  const severity = item.Severity && typeof item.Severity === "object" ? item.Severity : {};
  const resources = [];
  for (const resource of item.Resources || []) {
    if (resource && typeof resource.Id === "string") resources.push(resource.Id);
  }
  const compliance = item.Compliance && typeof item.Compliance === "object" ? item.Compliance : {};
  const ids = cves(item);
  const summary = finding("asff_finding", String(severity.Label || "unknown").toLowerCase(), "asff", String(item.Id || item.Title), "Keep the product severity. Map any CVE id with cve-cvss-exposure-map. Do not invent a remediation that the finding does not state.", {
    title: item.Title, types: (item.Types || []).filter(entry => typeof entry === "string"), compliance_status: compliance.Status, resources, cve_ids: ids
  });
  return { policy: POLICY, status: "ok", findings: [summary], reasons: ["ASFF fields copied from the supplied evidence"], uncertainties: ids.length ? [] : ["no_cve_in_evidence"] };
}

function review(document) {
  if (document === null || typeof document !== "object" || Array.isArray(document)) {
    return { policy: POLICY, status: "rejected", findings: [], reasons: ["evidence must be an object"], uncertainties: [] };
  }
  if (document.kind === "iam-policy") {
    const body = document.document || document.policy || {};
    return iam(body && typeof body === "object" ? body : {});
  }
  if (document.kind === "security-group") return securityGroup(document);
  if (document.kind === "asff") {
    const body = document.finding || {};
    return asff(body && typeof body === "object" ? body : {});
  }
  return { policy: POLICY, status: "rejected", findings: [], reasons: ["kind must be iam-policy, security-group or asff"], uncertainties: [] };
}

function main(argv) {
  if (argv.length !== 1) {
    process.stderr.write("usage: review-aws-posture.js <evidence.json>\n");
    return 2;
  }
  let document;
  try {
    document = JSON.parse(fs.readFileSync(argv[0], "utf8"));
  } catch (error) {
    process.stderr.write(String(error.message || error) + "\n");
    return 2;
  }
  const result = review(document);
  process.stdout.write(JSON.stringify(result, null, 2) + "\n");
  return result.status === "rejected" ? 2 : 0;
}

module.exports = { review, POLICY };

if (require.main === module) process.exit(main(process.argv.slice(2)));
