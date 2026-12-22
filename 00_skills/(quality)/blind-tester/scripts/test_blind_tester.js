'use strict';

const assert = require('assert');
const fs = require('fs');
const http = require('http');
const os = require('os');
const path = require('path');
const tester = require('./blind-tester.js');

async function run() {
  const question = tester.plan({ request: 'O que este hook faz?', files: '', endpoints: '' });
  assert.strictEqual(question.action, 'gates');
  assert.deepStrictEqual(question.required, ['spec-driven', 'the-judge', 'the-fool', 'blind-tester']);

  const redo = tester.gates({ specDriven: 'pass', judge: 'pass', fool: 'pass' });
  assert.strictEqual(redo.action, 'redo');
  assert.strictEqual(redo.agent, 'new');

  const accept = tester.gates({
    specDriven: 'pass',
    judge: 'pass',
    fool: 'pass',
    blindTester: 'pass'
  });
  assert.strictEqual(accept.action, 'accept');

  assert.throws(
    () => tester.packet({ request: 'POST /login', implementerSummary: 'passou' }),
    /implementer/
  );

  await assert.rejects(() => tester.probe({ url: 'https://example.com/' }), /loopback/);

  const server = http.createServer((req, res) => {
    res.writeHead(400, { 'content-type': 'application/json' });
    res.end('{"error":"empty password"}');
  });
  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  const { port } = server.address();
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'blind-tester-'));
  const evidence = path.join(dir, 'login.json');
  try {
    const observed = await tester.probe({
      url: `http://127.0.0.1:${port}/login`,
      method: 'POST',
      body: '{"password":""}',
      out: evidence
    });
    assert.strictEqual(observed.status, 400);
  } finally {
    await new Promise(resolve => server.close(resolve));
  }

  const charterPath = path.join(dir, 'charter.json');
  const statePath = path.join(dir, 'state.json');
  fs.writeFileSync(charterPath, JSON.stringify({
    oracle_source: 'context_request',
    user_request: 'POST /login rejeita senha vazia',
    checks: [{
      id: 'invented',
      surface: 'http',
      method: 'POST',
      path: '/login',
      oracle_quote: 'rate limit the login',
      requested_behavior: 'rate limit',
      expect: 'status 429'
    }]
  }));
  assert.throws(() => tester.freeze({ charter: charterPath, state: statePath }), /invented|oracle_quote/);

  process.stdout.write('blind-tester helper checks passed\n');
}

run().catch(error => {
  process.stderr.write(`${error.stack}\n`);
  process.exit(1);
});
