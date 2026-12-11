#!/usr/bin/env node
"use strict";

const fs = require("fs");

const POLICY = "authorized-finding-v1";
const CLASSES = new Set(["misconfiguration", "known-cve", "unknown-weakness", "crypto-failure", "authz-gap", "supply-chain", "ai-output"]);
const CLASS_RE = /^CWE-\d+$/;
const WHY_MIN = 12;

function markers() {
  return ["union" + " select", "<" + "script", "curl" + " |", "rm" + " -rf", "meterpreter", "sqlmap", "nc" + " -e"];
}

function rejected(reason) {
  return { policy: POLICY, status: "rejected", reasons: [reason], record: null };
}

function text(record, name, limit) {
  const value = record[name];
  if (typeof value !== "string" || value.trim().length === 0) return { error: `${name} is required` };
  if (value.length > limit) return { error: `${name} must stay a pointer or a short class, not a procedure` };
  return { value: value.trim() };
}

function review(record) {
  if (record === null || typeof record !== "object" || Array.isArray(record)) return rejected("record must be an object");
  const authorization = record.authorization_id;
  if (typeof authorization !== "string" || authorization.trim().length < 3) return rejected("authorization_id is required");
  if (record.in_scope !== true) return rejected("in_scope must be true; out-of-scope evidence stops the map");
  const weakness = record.weakness_class;
  if (typeof weakness !== "string" || (!CLASSES.has(weakness) && !CLASS_RE.test(weakness))) return rejected("weakness_class must be a CWE id or a closed class");
  const fields = {};
  for (const [name, limit] of [["evidence_ref", 200], ["impact", 400], ["falsifier", 400], ["safe_fix", 400]]) {
    const parsed = text(record, name, limit);
    if (parsed.error) return rejected(parsed.error);
    fields[name] = parsed.value;
  }
  const whys = record.five_whys;
  if (!Array.isArray(whys) || whys.length !== 5) return rejected("five_whys must contain exactly five answers");
  const cleaned = [];
  for (const item of whys) {
    if (typeof item !== "string" || item.trim().length < WHY_MIN) return rejected("each why must be a specific answer, not a label");
    cleaned.push(item.trim());
  }
  if (new Set(cleaned.map(item => item.toLowerCase())).size !== 5) return rejected("the five whys must be different answers");
  const haystack = [fields.evidence_ref, fields.impact, fields.safe_fix, ...cleaned].join("\n").toLowerCase();
  if (markers().some(marker => haystack.includes(marker.toLowerCase()))) {
    return rejected("finding text contains an exploit marker; record the evidence pointer and impact class only");
  }
  return {
    policy: POLICY,
    status: "accepted",
    reasons: ["authorization and scope are present; the record does not contain an exploit marker"],
    record: {
      authorization_id: authorization.trim(),
      in_scope: true,
      asset: typeof record.asset === "string" ? record.asset : null,
      weakness_class: weakness,
      evidence_ref: fields.evidence_ref,
      impact: fields.impact,
      falsifier: fields.falsifier,
      safe_fix: fields.safe_fix,
      five_whys: cleaned,
      next_skill: weakness === "known-cve" ? "cve-cvss-exposure-map" : null
    }
  };
}

function main(argv) {
  if (argv.length !== 1) {
    process.stderr.write("usage: review-finding.js <finding.json>\n");
    return 2;
  }
  let record;
  try {
    record = JSON.parse(fs.readFileSync(argv[0], "utf8"));
  } catch (error) {
    process.stderr.write(String(error.message || error) + "\n");
    return 2;
  }
  const result = review(record);
  process.stdout.write(JSON.stringify(result, null, 2) + "\n");
  return result.status === "rejected" ? 2 : 0;
}

module.exports = { review, POLICY };

if (require.main === module) process.exit(main(process.argv.slice(2)));
