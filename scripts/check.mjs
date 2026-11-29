// Pre-commit sanity check (protocol.json → check_command; run at /end Step 0c).
// There is no build step in this extension, so nothing else would catch a
// half-edited file before it ships. Two checks, under a second:
//   1. manifest.json parses, and every file it points at exists
//      (catches a script or icon removed without updating the manifest);
//   2. every .js file the extension ships passes `node --check` (syntax only).
// Exits non-zero on the first class of failure, listing every problem found.

import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { join } from 'node:path';

const problems = [];

let manifest;
try {
  manifest = JSON.parse(readFileSync('manifest.json', 'utf8'));
} catch (e) {
  console.error(`manifest.json does not parse: ${e.message}`);
  process.exit(1);
}

const referenced = new Set();
for (const cs of manifest.content_scripts ?? []) {
  for (const f of [...(cs.js ?? []), ...(cs.css ?? [])]) referenced.add(f);
}
for (const f of Object.values(manifest.icons ?? {})) referenced.add(f);
for (const f of Object.values(manifest.action?.default_icon ?? {})) referenced.add(f);
if (manifest.action?.default_popup) referenced.add(manifest.action.default_popup);

for (const f of referenced) {
  if (!existsSync(f)) problems.push(`manifest.json points at a missing file: ${f}`);
}

const shippedDirs = ['content', 'popup'];
for (const dir of shippedDirs) {
  for (const name of readdirSync(dir)) {
    if (!name.endsWith('.js')) continue;
    const file = join(dir, name);
    try {
      execFileSync(process.execPath, ['--check', file], { stdio: 'pipe' });
    } catch (e) {
      problems.push(`syntax error in ${file}:\n${e.stderr?.toString().trim()}`);
    }
  }
}

if (problems.length) {
  console.error(problems.join('\n'));
  process.exit(1);
}
console.log(`check ok: manifest + ${referenced.size} referenced files, scripts in ${shippedDirs.join('/, ')}/ parse`);
