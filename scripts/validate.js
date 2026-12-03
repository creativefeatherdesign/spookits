// Checks all data: schema, unique IDs, references, colours. Exit code 1 on any error.
import fs from 'node:fs';
import path from 'node:path';
import Ajv2020 from 'ajv/dist/2020.js';
import addFormats from 'ajv-formats';
import { loadAll, ROOT } from './load.js';

const ajv = new Ajv2020({ allErrors: true, strict: false });
addFormats(ajv);
const schemaDir = path.join(ROOT, 'schemas');
for (const f of fs.readdirSync(schemaDir)) ajv.addSchema(JSON.parse(fs.readFileSync(path.join(schemaDir, f), 'utf8')));
const SCHEMA = (t) => ajv.getSchema(`https://sports-identity.dev/schemas/${t}.schema.json`);

const data = loadAll();
const errors = [];
const warnings = [];
const err = (file, msg) => errors.push(`${file}: ${msg}`);

// 1. schema
for (const [type, items] of Object.entries(data)) {
  const check = SCHEMA(type);
  for (const { file, doc } of items) {
    if (!check(doc)) for (const e of check.errors) err(file, `${e.instancePath || '/'} ${e.message}`);
  }
}

// 2. unique IDs (entities and their teams)
const ids = new Map();
const add = (id, file) => (ids.has(id) ? err(file, `duplicate id ${id} (also in ${ids.get(id)})`) : ids.set(id, file));
for (const type of ['confederation', 'country', 'association', 'competition', 'season', 'club']) {
  for (const { file, doc } of data[type]) {
    add(doc.id, file);
    for (const t of doc.teams || []) if (typeof t === 'object') add(t.id, file);
  }
}
const has = (id) => ids.has(id) || id === 'football';

// 3. references resolve
const refFields = { country: ['confederation'], association: ['country'], competition: ['country', 'confederation'], season: ['competition'], club: ['country'], kits: ['team'] };
for (const [type, fields] of Object.entries(refFields)) {
  for (const { file, doc } of data[type]) {
    for (const f of fields) if (doc[f] && !has(doc[f])) err(file, `${f} → ${doc[f]} does not exist`);
    if (type === 'season') for (const t of doc.teams) if (!has(t)) err(file, `team ${t} does not exist`);
  }
}

// 4. every team in a season has kits for that season
const kitKeys = new Set(data.kits.map(({ doc }) => `${doc.team}@${doc.season}`));
for (const { file, doc } of data.season) {
  for (const t of doc.teams) if (!kitKeys.has(`${t}@${doc.season}`)) err(file, `no ${doc.season} kits for ${t} — every team in a season needs a sourced kit file`);
}

// 5. a kit file's folder matches its team
for (const { file, doc } of data.kits) {
  const slug = doc.team.split('/').pop();
  if (!file.includes(slug)) err(file, `kit file is not in ${slug}'s folder`);
}

const unverified = [...data.club, ...data.association, ...data.kits, ...data.season].filter(({ doc }) => !doc.source || doc.source.verified !== true).length;
for (const w of warnings) console.warn('warn ', w);
for (const e of errors) console.error('error', e);
const total = Object.values(data).reduce((n, a) => n + a.length, 0);
console.log(`${total} files checked · ${errors.length} errors · ${warnings.length} warnings · ${unverified} unverified`);
process.exit(errors.length ? 1 : 0);
