#!/usr/bin/env node
"use strict";

const fs = require("fs");

const POLICY = "owasp-devops-v1";
const ACCEPTED = new Set(["lockfile", "dependency-review", "secret-scan", "pipeline-permissions", "build-provenance", "security-log"]);
const REQUIRED = ["lockfile", "dependency-review", "secret-scan", "pipeline-permissions", "build-provenance", "security-log"];
const PASS_KINDS = {"dependency-review": ["advisory-tool"], "secret-scan": ["scanner-result"], "pipeline-permissions": ["workflow-text"], "build-provenance": ["provenance"], "security-log": ["log-evidence"]};
const SIGNAL_MAP = {"missing_lockfile": [["lockfile", "fail"]], "token_write_all": [["pipeline-permissions", "fail"]], "untrusted_checkout_candidate": [["pipeline-permissions", "fail"]], "unpinned_token_permissions": [["pipeline-permissions", "fail"]], "aws_access_key": [["secret-scan", "fail"]], "private_key_banner": [["secret-scan", "fail"]], "assigned_secret": [["secret-scan", "fail"]]};
const OWASP_OF = {"lockfile": "A03:2025", "dependency-review": "A03:2025", "secret-scan": "A02:2025", "pipeline-permissions": "A08:2025", "build-provenance": "A08:2025", "security-log": "A09:2025"};

function markers() {
  return ["union" + " select", "<" + "script", "curl" + " |", "rm" + " -rf", "meterpreter", "sqlmap", "nc" + " -e"];
}

function rejected(reason) {
  return { policy: POLICY, status: "rejected", reasons: [reason], rows: [], not_assessed: [], five_whys: [] };
}

function blob(record, controls) {
  const parts = [];
  if (typeof record.notes === "string") parts.push(record.notes);
  for (const item of controls) {
    if (!item || typeof item !== "object") continue;
    for (const key of ["evidence_ref", "safe_fix"]) {
      if (typeof item[key] === "string") parts.push(item[key]);
    }
  }
  if (Array.isArray(record.five_whys)) {
    for (const item of record.five_whys) if (typeof item === "string") parts.push(item);
  }
  return parts.join("\n");
}

function whys(record) {
  const value = record.five_whys;
  if (!Array.isArray(value) || value.length !== 5) return { error: "five_whys must contain exactly five answers when a control fails" };
  const cleaned = [];
  for (const item of value) {
    if (typeof item !== "string" || item.trim().length < 12) return { error: "each why must be a specific answer, not a label" };
    cleaned.push(item.trim());
  }
  if (new Set(cleaned.map(item => item.toLowerCase())).size !== 5) return { error: "the five whys must be different answers" };
  return { cleaned };
}

function review(record) {
  if (record === null || typeof record !== "object" || Array.isArray(record)) return rejected("record must be an object");
  const authorization = record.authorization_id;
  if (typeof authorization !== "string" || authorization.trim().length < 3) return rejected("authorization_id is required");
  if (record.in_scope !== true) return rejected("in_scope must be true");
  const controls = record.controls || [];
  const signals = record.signals || [];
  if (!Array.isArray(controls) || !Array.isArray(signals)) return rejected("controls and signals must be lists");
  if (controls.length === 0 && signals.length === 0) return rejected("provide controls or signals from the sibling scanner");
  const lowered = blob(record, controls).toLowerCase();
  if (markers().some(marker => lowered.includes(marker.toLowerCase()))) {
    return rejected("record contains an exploit marker; keep the evidence pointer and the control id only");
  }
  const rows = {};
  const notes = [];
  function put(cid, status, evidence, note) {
    const current = rows[cid];
    if (current && current.status === "fail") return;
    if (status === "fail" || !current || current.status !== "pass") {
      rows[cid] = { id: cid, owasp: OWASP_OF[cid] || cid, status, evidence_ref: evidence, note };
    }
  }
  for (const signal of signals) {
    if (typeof signal !== "string" || !Object.prototype.hasOwnProperty.call(SIGNAL_MAP, signal)) return rejected("unknown signal: " + String(signal));
    for (const pair of SIGNAL_MAP[signal]) put(pair[0], pair[1], "signal:" + signal, "derived from a sibling signal; not a pass for any other control");
  }
  for (const item of controls) {
    if (item === null || typeof item !== "object" || Array.isArray(item)) return rejected("each control must be an object");
    const cid = item.id;
    if (!ACCEPTED.has(cid)) return rejected("unknown control id: " + String(cid));
    let status = item.status;
    if (!["pass", "fail", "unknown"].includes(status)) return rejected("status must be pass, fail or unknown");
    let evidence = item.evidence_ref;
    if ((status === "pass" || status === "fail") && (typeof evidence !== "string" || evidence.trim().length === 0)) {
      status = "unknown";
      notes.push(cid + " had no evidence_ref, so it is unknown");
      evidence = null;
    } else if (typeof evidence === "string") {
      evidence = evidence.trim();
      if (evidence.length > 200) return rejected("evidence_ref must stay a pointer");
    }
    const allowed = PASS_KINDS[cid];
    if (status === "pass" && allowed && !allowed.includes(item.evidence_kind)) {
      status = "unknown";
      notes.push(cid + " pass requires evidence_kind " + allowed.join(" or "));
    }
    if (status === "fail") {
      if (typeof item.safe_fix !== "string" || item.safe_fix.trim().length === 0) return rejected(cid + " fail requires safe_fix");
      if (item.safe_fix.length > 400) return rejected("safe_fix must stay a short correction, not a procedure");
    }
    put(cid, status, typeof evidence === "string" ? evidence : null, null);
  }
  const notAssessed = REQUIRED.filter(cid => !rows[cid]);
  const failed = Object.keys(rows).filter(cid => rows[cid].status === "fail");
  const unknowns = Object.keys(rows).filter(cid => rows[cid].status === "unknown");
  let cleaned = [];
  if (failed.length) {
    const parsed = whys(record);
    if (parsed.error) return rejected(parsed.error);
    cleaned = parsed.cleaned;
  }
  const status = failed.length ? "fail" : (notAssessed.length || unknowns.length ? "incomplete" : "pass");
  const ordered = REQUIRED.filter(cid => rows[cid]).map(cid => rows[cid]).concat(Object.keys(rows).filter(cid => !REQUIRED.includes(cid)).map(cid => rows[cid]));
  return {
    policy: POLICY,
    status,
    certification: false,
    reasons: ["coverage of the named ids only; not an OWASP certification"],
    rows: ordered,
    not_assessed: notAssessed,
    unknowns,
    notes,
    five_whys: cleaned,
    authorization_id: authorization.trim()
  };
}

function main(argv) {
  if (argv.length !== 1) {
    process.stderr.write("usage: review-owasp.js <record.json>\n");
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
