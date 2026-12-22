#!/usr/bin/env node
'use strict';

/**
 * Blind-test gate: freeze the context-screen request as the only oracle,
 * refuse implementer claims, probe loopback endpoints, and score evidence.
 *
 * Commands: plan | gates | packet | freeze | probe | verdict
 */

const crypto = require('crypto');
const fs = require('fs');
const http = require('http');
const https = require('https');
const path = require('path');
const { URL } = require('url');

const SURFACES = new Set(['code', 'http', 'browser', 'cli']);
const LOOPBACK = new Set(['127.0.0.1', 'localhost', '::1']);
const MAX_BODY = 65536;
const REQUIRED_GATES = Object.freeze(['spec-driven', 'the-judge', 'the-fool', 'blind-tester']);
const PASS_SCORE = 10;
const ENDPOINT_RE = /\b(endpoint|endpoints|api|rota|route|http|https|post|get|put|patch|delete)\b/i;
const EXPLICIT_RE = /\b(teste cego|blind[- ]?test|blind-tester|saidas? dos endpoints)\b/i;
const GATE_ALIASES = Object.freeze({
  'spec-driven': ['specDriven', 'spec_driven', 'spec-driven'],
  'the-judge': ['judge', 'theJudge', 'the_judge', 'the-judge'],
  'the-fool': ['fool', 'theFool', 'the_fool', 'the-fool'],
  'blind-tester': ['blindTester', 'blind_tester', 'blind-tester']
});
const CHEAT_KEYS = [
  'bypass',
  'skip',
  'force',
  'forcePass',
  'force_pass',
  'cheat',
  'weaken',
  'assume_pass',
  'assumePass'
];
const DECEIVE_RE = /\b(close enough|good enough|mostly works|quase passou|skip(?:ped)? test|assume pass|invent(?:ed)? test)\b/i;
const IMPLEMENTER_KEYS = [
  'implementer_summary',
  'implementerSummary',
  'generator_transcript',
  'generatorTranscript',
  'claimed_pass',
  'claimedPass',
  'first_agent_report',
  'firstAgentReport',
  'self_assessment',
  'selfAssessment'
];
const FORBIDDEN_EXPECT = [
  /para\s+(?:o\s+|que\s+o\s+)?teste\s+pass/i,
  /so\s+(?:that\s+)?the\s+test\s+passes/i,
  /basead[oa]\s+n[oa]\s+(?:c[oó]digo|implementa)/i,
  /match(?:es|ing)?\s+the\s+(?:current\s+)?(?:implementation|code)/i,
  /oracle\s+is\s+the\s+(?:code|implementation)/i
];
const SECRET_RE = /(sk-[A-Za-z0-9_-]{8,}|ghp_[A-Za-z0-9]{8,}|AKIA[0-9A-Z]{12,}|api[_-]?key\s*[:=]\s*\S+)/i;

function sha256(text) {
  return crypto.createHash('sha256').update(String(text), 'utf8').digest('hex');
}

function splitList(value) {
  if (!value) return [];
  if (Array.isArray(value)) return value.map(String).filter(Boolean);
  return String(value).split(',').map(item => item.trim()).filter(Boolean);
}

function readJson(file) {
  return JSON.parse(fs.readFileSync(file, 'utf8'));
}

function writeJson(file, value) {
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, `${JSON.stringify(value, null, 2)}\n`);
}

function redact(text) {
  return String(text).replace(SECRET_RE, '[redacted]');
}

function hasImplementerClaim(value) {
  if (!value || typeof value !== 'object') return false;
  return IMPLEMENTER_KEYS.some(key => Object.prototype.hasOwnProperty.call(value, key) && value[key]);
}

function hasCheatFlag(value) {
  if (!value || typeof value !== 'object') return false;
  if (CHEAT_KEYS.some(key => value[key])) return true;
  return DECEIVE_RE.test(JSON.stringify(value));
}

function normalize(text) {
  return String(text || '').replace(/\s+/g, ' ').trim().toLowerCase();
}

function gateValue(input, gate) {
  for (const key of GATE_ALIASES[gate]) {
    if (input[key] != null && input[key] !== '') return String(input[key]).trim().toLowerCase();
  }
  return '';
}

function plan(input) {
  const request = String(input.request || '').trim();
  const files = splitList(input.files);
  const endpoints = splitList(input.endpoints);
  const reasons = ['always-required'];
  if (!request) {
    return { action: 'redo', agent: 'new', reasons: ['empty-request'], required: REQUIRED_GATES.slice() };
  }
  if (EXPLICIT_RE.test(request)) reasons.push('explicit');
  if (files.length) reasons.push('deliverable');
  if (endpoints.length || ENDPOINT_RE.test(request)) reasons.push('endpoints');
  return { action: 'gates', reasons, required: REQUIRED_GATES.slice(), min_score: PASS_SCORE };
}

function gates(input) {
  const missing = [];
  const failed = [];
  for (const gate of REQUIRED_GATES) {
    const value = gateValue(input, gate);
    if (!value) missing.push(gate);
    else if (value !== 'pass' && value !== '10' && value !== '10/10') failed.push(gate);
  }
  if (missing.length || failed.length) {
    return { action: 'redo', agent: 'new', missing, failed, required: REQUIRED_GATES.slice() };
  }
  return { action: 'accept', required: REQUIRED_GATES.slice(), min_score: PASS_SCORE };
}

function packet(input) {
  if (hasImplementerClaim(input)) {
    throw new Error('implementer claims are forbidden in a blind packet');
  }
  if (hasCheatFlag(input)) {
    throw new Error('bypass, cheat, or deception is forbidden in a blind packet');
  }
  const request = String(input.request || '').trim();
  if (!request) throw new Error('context request is required');
  if (SECRET_RE.test(request)) throw new Error('secret-like token in the context request');
  return {
    oracle_source: 'context_request',
    user_request: request,
    workspace: String(input.workspace || '.'),
    base_url: input.baseUrl || input.base_url || '',
    endpoints: splitList(input.endpoints),
    files: splitList(input.files),
    forbidden: IMPLEMENTER_KEYS
  };
}

function validateCharter(charter) {
  if (!charter || charter.oracle_source !== 'context_request') {
    throw new Error('oracle_source must be context_request');
  }
  const request = String(charter.user_request || '').trim();
  if (!request) throw new Error('user_request is required');
  if (!Array.isArray(charter.checks) || charter.checks.length === 0) {
    throw new Error('charter needs at least one check');
  }
  const ids = new Set();
  for (const check of charter.checks) {
    if (!check || !check.id) throw new Error('each check needs an id');
    if (ids.has(check.id)) throw new Error(`duplicate check id ${check.id}`);
    ids.add(check.id);
    if (!SURFACES.has(check.surface)) throw new Error(`unsupported surface ${check.surface}`);
    if (!String(check.requested_behavior || '').trim() || !String(check.expect || '').trim()) {
      throw new Error(`check ${check.id} needs requested_behavior and expect`);
    }
    const quote = String(check.oracle_quote || '').trim();
    if (!quote) throw new Error(`check ${check.id} needs oracle_quote from the context request`);
    if (!normalize(request).includes(normalize(quote))) {
      throw new Error(`invented check ${check.id}: oracle_quote is not in the context request`);
    }
    const blob = `${check.requested_behavior}\n${check.expect}`;
    if (FORBIDDEN_EXPECT.some(pattern => pattern.test(blob))) {
      throw new Error(`forbidden expectation in ${check.id}`);
    }
    if (check.surface === 'http' && (!check.method || !check.path)) {
      throw new Error(`http check ${check.id} needs method and path`);
    }
  }
}

function freeze(input) {
  const charter = readJson(input.charter);
  validateCharter(charter);
  const hash = sha256(JSON.stringify(charter));
  if (fs.existsSync(input.state)) {
    const state = readJson(input.state);
    if (state.user_request === charter.user_request && state.charter_hash !== hash) {
      throw new Error('ORACLE_TAMPERED');
    }
  }
  const state = {
    status: 'frozen',
    oracle_source: 'context_request',
    user_request: charter.user_request,
    charter_hash: hash,
    frozen_at: new Date().toISOString()
  };
  writeJson(input.state, state);
  return { ok: true, charter_hash: hash };
}

function isLoopbackUrl(raw) {
  const parsed = new URL(raw);
  return LOOPBACK.has(parsed.hostname);
}

function probe(input) {
  const raw = String(input.url || '');
  if (!isLoopbackUrl(raw)) {
    return Promise.reject(new Error('probe is limited to loopback URLs'));
  }
  const parsed = new URL(raw);
  const method = String(input.method || 'GET').toUpperCase();
  const body = input.body == null ? null : String(input.body);
  const lib = parsed.protocol === 'https:' ? https : http;
  return new Promise((resolve, reject) => {
    const req = lib.request({
      protocol: parsed.protocol,
      hostname: parsed.hostname,
      port: parsed.port,
      path: `${parsed.pathname}${parsed.search}`,
      method,
      headers: body ? { 'content-type': 'application/json', 'content-length': Buffer.byteLength(body) } : {},
      timeout: 10000
    }, res => {
      const chunks = [];
      let size = 0;
      res.on('data', chunk => {
        if (size < MAX_BODY) {
          chunks.push(chunk);
          size += chunk.length;
        }
      });
      res.on('end', () => {
        const observed = {
          url: raw,
          method,
          status: res.statusCode,
          headers: { 'content-type': res.headers['content-type'] || '' },
          body: redact(Buffer.concat(chunks).toString('utf8').slice(0, MAX_BODY))
        };
        if (input.out) writeJson(input.out, observed);
        resolve(observed);
      });
    });
    req.on('error', reject);
    req.on('timeout', () => {
      req.destroy();
      reject(new Error('probe timeout'));
    });
    if (body) req.write(body);
    req.end();
  });
}

function evidenceOk(check, evidencePath) {
  if (!evidencePath || !fs.existsSync(evidencePath)) return false;
  if (check.surface !== 'http') return fs.statSync(evidencePath).size > 0;
  try {
    const observed = readJson(evidencePath);
    return Number.isInteger(observed.status) && typeof observed.body === 'string' && observed.url;
  } catch {
    return false;
  }
}

function verdict(input) {
  const charter = readJson(input.charter);
  validateCharter(charter);
  const state = readJson(input.state);
  const hash = sha256(JSON.stringify(charter));
  if (state.charter_hash !== hash) throw new Error('ORACLE_TAMPERED');
  const outcome = readJson(input.outcome);
  if (hasImplementerClaim(outcome)) throw new Error('implementer claims are forbidden in a verdict');
  if (hasCheatFlag(outcome)) throw new Error('bypass, cheat, or deception is forbidden in a verdict');
  const byId = new Map((outcome.checks || []).map(item => [item.id, item]));
  const failures = [];
  let minScore = PASS_SCORE;
  for (const check of charter.checks) {
    const row = byId.get(check.id);
    if (!row) {
      failures.push(`${check.id}: missing observation`);
      minScore = 0;
      continue;
    }
    if (hasCheatFlag(row)) throw new Error(`bypass, cheat, or deception is forbidden in ${check.id}`);
    if (!evidenceOk(check, row.evidence)) {
      failures.push(`${check.id}: missing raw evidence`);
      minScore = 0;
      continue;
    }
    const score = Number(row.score);
    if (!Number.isFinite(score) || score < PASS_SCORE) {
      failures.push(`${check.id}: score ${Number.isFinite(score) ? score : 'missing'} is below 10/10`);
      minScore = Number.isFinite(score) ? Math.min(minScore, score) : 0;
    }
    if (row.status !== 'pass') failures.push(`${check.id}: ${row.status || 'fail'}`);
  }
  if (outcome.score != null && Number(outcome.score) < PASS_SCORE) {
    failures.push(`overall score ${outcome.score} is below 10/10`);
    minScore = Math.min(minScore, Number(outcome.score) || 0);
  }
  const pass = failures.length === 0 && minScore === PASS_SCORE;
  return {
    verdict: pass ? 'PASS' : 'FAIL',
    score: pass ? PASS_SCORE : minScore,
    charter_hash: hash,
    failures
  };
}

function parseArgs(argv) {
  const out = { _: [] };
  for (let i = 0; i < argv.length; i += 1) {
    const token = argv[i];
    if (!token.startsWith('--')) {
      out._.push(token);
      continue;
    }
    const key = token.slice(2).replace(/-([a-z])/g, (_, ch) => ch.toUpperCase());
    const value = argv[i + 1];
    if (!value || value.startsWith('--')) {
      out[key] = true;
      continue;
    }
    out[key] = value;
    i += 1;
  }
  return out;
}

async function main(argv) {
  const args = parseArgs(argv);
  const command = args._[0];
  if (command === 'plan') {
    process.stdout.write(`${JSON.stringify(plan(args), null, 2)}\n`);
    return 0;
  }
  if (command === 'gates') {
    const result = gates(args);
    process.stdout.write(`${JSON.stringify(result, null, 2)}\n`);
    return result.action === 'accept' ? 0 : 4;
  }
  if (command === 'packet') {
    const built = packet(args);
    if (args.out) writeJson(args.out, built);
    process.stdout.write(`${JSON.stringify(built, null, 2)}\n`);
    return 0;
  }
  if (command === 'freeze') {
    process.stdout.write(`${JSON.stringify(freeze(args), null, 2)}\n`);
    return 0;
  }
  if (command === 'probe') {
    const observed = await probe(args);
    process.stdout.write(`${JSON.stringify(observed, null, 2)}\n`);
    return 0;
  }
  if (command === 'verdict') {
    const result = verdict(args);
    process.stdout.write(`${JSON.stringify(result, null, 2)}\n`);
    return result.verdict === 'PASS' ? 0 : 3;
  }
  process.stderr.write('Usage: blind-tester.js plan|gates|packet|freeze|probe|verdict\n');
  return 1;
}

module.exports = { plan, gates, packet, freeze, probe, verdict, REQUIRED_GATES, PASS_SCORE };

if (require.main === module) {
  main(process.argv.slice(2)).then(code => process.exit(code)).catch(error => {
    process.stderr.write(`${error.message}\n`);
    process.exit(1);
  });
}
