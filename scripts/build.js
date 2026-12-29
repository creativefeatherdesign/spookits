// Builds dist/ in two tiers (see config/tiers.yaml):
//   dist/free/  public subset: current-season home/away shirts, flat, men's teams; flat badges; flags
//   dist/pro/   everything: all kits, parts, styles, seasons and teams
// dist/football.json is the full data (used by the demo); never publish dist/pro or dist/football.json.
// Image paths (under each tier): img/{sport}/{kind}/{country}/{slug}/badge[-3d].svg
//              img/{sport}/team/{country}/{slug}/{season}/{kit}-{parts}[-3d].svg
//              img/{sport}/team/{country}/{slug}/{season}/{kit}-shirt-elegant.svg   (Elegant style: shirt only)
//              img/flags/{iso}.svg
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { load as yamlLoad } from 'js-yaml';
import { loadAll, ROOT } from './load.js';
import { renderBadge, renderKit, setShirtOverlay, setShirtElegant } from '../packages/render/index.js';

const require = createRequire(import.meta.url);
const DIST = path.join(ROOT, 'dist');
fs.rmSync(DIST, { recursive: true, force: true });
const writeImg = (rel, content, free) => { write('pro/' + rel, content); if (free) write('free/' + rel, content); };
const write = (rel, content) => {
  const p = path.join(DIST, rel);
  fs.mkdirSync(path.dirname(p), { recursive: true });
  fs.writeFileSync(p, content);
};

setShirtOverlay(fs.readFileSync(path.join(ROOT, 'library/garments/shirt-3d-overlay.svg'), 'utf8'));
setShirtElegant(fs.readFileSync(path.join(ROOT, 'library/garments/shirt-elegant.svg'), 'utf8'));
const data = loadAll();
const TIERS = yamlLoad(fs.readFileSync(path.join(ROOT, 'config/tiers.yaml'), 'utf8'));
const FREE = TIERS.free;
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
write('pro/football.json', JSON.stringify({ ...json, tier: 'pro' }, null, 2));

// ---- free subset of the data
const teamById = Object.fromEntries(teams.map((t) => [t.id, t]));
const isFree = { kit: (k) => FREE.kits.includes(k), parts: (p) => FREE.parts.includes(p), style: (s) => FREE.styles.includes(s),
  team: (id) => FREE.categories.includes(teamById[id]?.category || 'men'), season: (s) => FREE.seasons !== 'current' || TIERS.currentSeasons.includes(s) };
const freeKits = {};
for (const [team, bySeason] of Object.entries(kits)) {
  if (!isFree.team(team)) continue;
  for (const [season, { kits: set, source }] of Object.entries(bySeason)) {
    if (!isFree.season(season)) continue;
    const only = Object.fromEntries(Object.entries(set).filter(([k]) => isFree.kit(k)).map(([k, v]) => [k, { shirt: v.shirt }]));
    (freeKits[team] ||= {})[season] = { kits: only, source };
  }
}
write('free/football.json', JSON.stringify({ ...json, tier: 'free', kits: freeKits }, null, 2));

// ---- images
let count = 0;
const owners = Object.fromEntries([...docs('club'), ...docs('association')].map((o) => [o.id, o]));
for (const owner of Object.values(owners)) {
  const [, kind, cc, slug] = owner.id.split('/');
  for (const style of ['flat', '3d']) {
    writeImg(`img/football/${kind}/${cc}/${slug}/badge${style === '3d' ? '-3d' : ''}.svg`, renderBadge(owner.badge, { style, label: owner.names.en, uid: `b${count}` }), isFree.style(style));
    count++;
  }
}
for (const team of teams) {
  const [, , cc, slug] = team.id.split('/');
  for (const [season, { kits: set }] of Object.entries(kits[team.id] || {})) {
    for (const [name, kit] of Object.entries(set)) {
      for (const parts of ['shirt', 'shirt-shorts', 'kit']) {
        for (const style of ['flat', '3d']) {
          writeImg(`img/football/team/${cc}/${slug}/${season}/${name}-${parts}${style === '3d' ? '-3d' : ''}.svg`,
            renderKit(kit, { parts, style, label: `${team.names.en} ${name} kit ${season}`, uid: `k${count}` }),
            isFree.team(team.id) && isFree.season(season) && isFree.kit(name) && isFree.parts(parts) && isFree.style(style));
          count++;
        }
      }
      writeImg(`img/football/team/${cc}/${slug}/${season}/${name}-shirt-elegant.svg`,
        renderKit(kit, { style: 'elegant', label: `${team.names.en} ${name} shirt ${season}`, uid: `k${count}` }),
        isFree.team(team.id) && isFree.season(season) && isFree.kit(name) && isFree.style('elegant'));
      count++;
    }
  }
}
// flags come from the MIT-licensed flag-icons set
const flagDir = path.join(path.dirname(require.resolve('flag-icons/package.json')), 'flags', '4x3');
for (const c of docs('country')) {
  writeImg(`img/flags/${c.iso}.svg`, fs.readFileSync(path.join(flagDir, `${c.iso}.svg`), 'utf8'), true);
  count++;
}
const n = (d) => { let k = 0; const walk = (p) => { for (const e of fs.readdirSync(p, { withFileTypes: true })) e.isDirectory() ? walk(path.join(p, e.name)) : k++; }; walk(path.join(DIST, d)); return k; };
console.log(`dist/football.json · ${teams.length} teams · ${count} images · free ${n('free/img')} · pro ${n('pro/img')}`);
