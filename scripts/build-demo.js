// Builds apps/demo/index.html: one self-contained page with the data, renderer, overlay, Elegant template and flags inlined.
// Run `npm run build` first (it writes dist/football.json).
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { ROOT } from './load.js';

const require = createRequire(import.meta.url);
const read = (p) => fs.readFileSync(path.join(ROOT, p), 'utf8');
const safe = (s) => s.replace(/<\/(script)/gi, '<\\/$1');

const data = JSON.parse(read('dist/football.json'));
const renderer = read('packages/render/index.js').replace(/^export /gm, '');
const overlay = read('library/garments/shirt-3d-overlay.svg');
const elegant = read('library/garments/shirt-elegant.svg');
const flagDir = path.join(path.dirname(require.resolve('flag-icons/package.json')), 'flags', '4x3');
const flags = Object.fromEntries(data.countries.map((c) => [c.iso,
  'data:image/svg+xml;base64,' + Buffer.from(fs.readFileSync(path.join(flagDir, `${c.iso}.svg`))).toString('base64')]));

const html = read('apps/demo/template.html')
  .replace('/*__RENDER__*/', () => safe(renderer))
  .replace('/*__DATA__*/null', () => safe(JSON.stringify(data)))
  .replace('/*__FLAGS__*/{}', () => JSON.stringify(flags))
  .replace("/*__OVERLAY__*/''", () => safe(JSON.stringify(overlay)))
  .replace("/*__ELEGANT__*/''", () => safe(JSON.stringify(elegant)));
fs.writeFileSync(path.join(ROOT, 'apps/demo/index.html'), html);
console.log(`apps/demo/index.html · ${(html.length / 1024).toFixed(0)} KB`);
