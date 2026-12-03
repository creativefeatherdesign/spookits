// Loads every YAML file under data/ and sorts it by entity type (from its folder).
import fs from 'node:fs';
import path from 'node:path';
import * as yaml from 'js-yaml';

export const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const DATA = path.join(ROOT, 'data');

function walk(dir) {
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap((e) => {
    const p = path.join(dir, e.name);
    return e.isDirectory() ? walk(p) : e.name.endsWith('.yaml') ? [p] : [];
  });
}

/** Decide the entity type from the file's place in the tree. */
export function typeOf(rel) {
  const parts = rel.split(path.sep); // e.g. football/clubs/srb/crvena-zvezda.yaml
  if (parts.length === 2 && parts[1] === 'sport.yaml') return 'sport';
  if (parts.includes('kits')) return 'kits';
  const folder = parts[1];
  if (folder === 'competitions') return parts.length === 4 ? 'competition' : 'season';
  return { confederations: 'confederation', countries: 'country', associations: 'association', clubs: 'club' }[folder];
}

export function loadAll() {
  const out = { sport: [], confederation: [], country: [], association: [], competition: [], season: [], club: [], kits: [] };
  for (const file of walk(DATA)) {
    const rel = path.relative(DATA, file);
    const type = typeOf(rel);
    if (!type) throw new Error(`Don't know what ${rel} is — check the folder layout`);
    // JSON_SCHEMA keeps dates and 2026-27 style seasons as plain strings
    const doc = yaml.load(fs.readFileSync(file, 'utf8'), { schema: yaml.JSON_SCHEMA });
    out[type].push({ file: rel, doc });
  }
  return out;
}
