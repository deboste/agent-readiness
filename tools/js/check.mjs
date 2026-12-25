import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { Linter } from 'eslint';
import globals from 'globals';

const linter = new Linter();
const rules = Object.fromEntries([
  'constructor-super', 'for-direction', 'no-async-promise-executor',
  'no-const-assign', 'no-dupe-args', 'no-dupe-keys', 'no-duplicate-case',
  'no-func-assign', 'no-invalid-regexp', 'no-unexpected-multiline',
  'no-undef', 'no-unreachable', 'no-unsafe-finally', 'valid-typeof',
].map(name => [name, 'error']));
function lint(source) {
  return linter.verify(source, {
    languageOptions: { sourceType: 'script', globals: globals.browser },
    rules,
  });
}

assert.deepEqual(lint('document.title = missingTitle;').map(x => x.ruleId), ['no-undef']);
const path = 'skills/atlas-agent-readiness/assets/report.html';
const html = readFileSync(new URL('../../' + path, import.meta.url), 'utf8');
const scripts = [...html.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script>/gi)];
assert.equal(scripts.length, 2, 'Review changed script boundaries in the reader');
assert.match(scripts[0][1], /^ id="data" type="application\/json"$/);
assert.equal(scripts[1][1], '');
const script = scripts[1];
assert.ok(script[2].trim());
const offset = html.slice(0, script.index).split('\n').length - 1;
const errors = lint(script[2]);
for (const {line, column, message, ruleId} of errors) {
  console.error(path + ':' + (line + offset) + ':' + column, message, ruleId || 'syntax');
}
if (errors.length) process.exitCode = 1;
