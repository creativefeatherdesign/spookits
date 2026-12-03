// Builds dist/: one JSON per sport (entities + relations) and every image the API/CDN serves.
// Image paths: dist/img/{sport}/{kind}/{country}/{slug}/badge[-3d].svg
//              dist/img/{sport}/{kind}/{country}/{slug}/{season}/{kit}-{parts}[-3d].svg
//              dist/img/flags/{iso}.svg
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { loadAll, ROOT } from './load.js';
import { renderBadge, renderKit, setShirtOverlay } from '../packages/render/index.js';

const require = createRequire(import.meta.url);
const DIST = path.join(ROOT, 'dist');
fs.rmSync(DIST, { recursive: true, force: true });
const write = (rel, content) => {
  const p = path.join(DIST, rel);
  fs.mkdirSync(path.dirname(p), { recursive: true });
  fs.writeFileSync(p, content);
};

setShirtOverlay(fs.readFileSync(path.join(ROOT, 'library/garments/shirt-3d-overlay.svg'), 'utf8'));
const data = loadAll();
const docs = (t) => data[t].map((x) => x.doc);

// ---- teams: flatten club and national teams into one list with their owner and badge
const teams = [];
for (const club of docs('club')) for (const t of club.teams) teams.push({ ...t, kind: 'club', owner: club.id, country: club.country });
for (const a of docs('association')) for (const t of a.teams) teams.push({ ...t, kind: 'national', owner: a.id, country: a.country });

// ---- season membership (a team's competitions per season)
const memberships = {};
for (const s of docs('season')) for (const t of s.teams) (memberships[t] ||= []).push({ competition: s.competition, season: s.season });

const kits = {};
for (const k of docs('kits')) (kits[k.team] ||= {})[k.season] = { kits: k.kits, source: k.source };

const json = {
  generated: new Date().toISOString().slice(0, 10),
  notice: 'Unofficial. Generic badges and kits drawn from team colours; not affiliated with or endorsed by any club, league or federation.',
  sport: docs('sport')[0],
  confederations: docs('confederation'),
  countries: docs('country'),
  associations: docs('association'),
  competitions: docs('competition'),
  seasons: docs('season'),
  clubs: docs('club'),
  teams: teams.map((t) => ({ ...t, competitions: memberships[t.id] || [] })),
  kits,
};
write('football.json', JSON.stringify(json, null, 2));

// ---- images
let count = 0;
const owners = Object.fromEntries([...docs('club'), ...docs('association')].map((o) => [o.id, o]));
for (const owner of Object.values(owners)) {
  const [, kind, cc, slug] = owner.id.split('/');
  for (const style of ['flat', '3d']) {
    write(`img/football/${kind}/${cc}/${slug}/badge${style === '3d' ? '-3d' : ''}.svg`, renderBadge(owner.badge, { style, label: owner.names.en, uid: `b${count}` }));
    count++;
  }
}
for (const team of teams) {
  const [, , cc, slug] = team.id.split('/');
  for (const [season, { kits: set }] of Object.entries(kits[team.id] || {})) {
    for (const [name, kit] of Object.entries(set)) {
      for (const parts of ['shirt', 'shirt-shorts', 'kit']) {
        for (const style of ['flat', '3d']) {
          write(`img/football/team/${cc}/${slug}/${season}/${name}-${parts}${style === '3d' ? '-3d' : ''}.svg`,
            renderKit(kit, { parts, style, label: `${team.names.en} ${name} kit ${season}`, uid: `k${count}` }));
          count++;
        }
      }
    }
  }
}
// flags come from the MIT-licensed flag-icons set
const flagDir = path.join(path.dirname(require.resolve('flag-icons/package.json')), 'flags', '4x3');
for (const c of docs('country')) {
  write(`img/flags/${c.iso}.svg`, fs.readFileSync(path.join(flagDir, `${c.iso}.svg`), 'utf8'));
  count++;
}
console.log(`dist/football.json · ${teams.length} teams · ${count} images`);
