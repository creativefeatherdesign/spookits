// Writes VERIFICATION.md: for every team, what the source confirmed and what it did not.
import fs from 'node:fs';
import path from 'node:path';
import { loadAll, ROOT } from './load.js';

const data = loadAll();
const docs = (t) => data[t].map((x) => x.doc);
const GAP = {
  'home-kit': 'home shirt colours not stated by the source (club tradition assumed)',
  'home-shorts-socks': 'home shorts and socks not stated (usual club colours used)',
  'away-shorts-socks': 'away shorts and socks not stated (matched to the shirt or usual colours)',
  'away-kit': 'away kit not confirmed for this season',
  'season-details': 'Wikipedia infobox colours; details of the newest shirt may differ',
  'main-pattern': 'main shirt pattern not checked (base colours only; stripes or hoops may be missing)',
  'exact-shades': 'hex values approximate the described colours, not official colour codes',
};
const BASIS = { official: 'Official (club, league or maker)', press: 'Kit news / reports', wikipedia: 'Wikipedia infobox' };

const owners = [...docs('club'), ...docs('association')];
const teamName = (id) => {
  for (const o of owners) for (const t of o.teams) if (t.id === id) return t.names.en;
  return id;
};
const league = (id) => {
  const s = docs('season').find((x) => x.teams.includes(id));
  return s ? docs('competition').find((c) => c.id === s.competition).short : 'National team';
};
const shirt = (k) => {
  if (!k) return '—';
  const s = k.shirt;
  let t = s.colour + (s.pattern && s.pattern !== 'solid' ? ` ${s.pattern} ${s.patternColour}${s.patternColour2 ? '/' + s.patternColour2 : ''}` : '');
  if (s.sleeves) t += `, sleeves ${s.sleeves}`;
  return `${t} · shorts ${k.shorts.colour} · socks ${k.socks.colour}`;
};
const host = (u) => new URL(u).hostname.replace('www.', '');

// One kit set per team: its current season (2026-27, or 2027 for calendar-year leagues), 2026-27 first, as in the demo.
const SEASONS = ['2026-27', '2027'];
const current = {};
for (const k of docs('kits')) if (SEASONS.includes(k.season) && (!current[k.team] || SEASONS.indexOf(k.season) < SEASONS.indexOf(current[k.team].season))) current[k.team] = k;
const kits = Object.values(current).sort((a, b) => league(a.team).localeCompare(league(b.team)) || teamName(a.team).localeCompare(teamName(b.team)));
const byBasis = {}, byGap = {};
for (const k of kits) {
  byBasis[k.source.basis] = (byBasis[k.source.basis] || 0) + 1;
  for (const g of k.source.gaps || []) (byGap[g] ||= []).push(teamName(k.team));
}
const noGaps = (k) => !(k.source.gaps || []).some((g) => g !== 'exact-shades');
const clean = kits.filter((k) => noGaps(k) && k.source.basis !== 'wikipedia');
const wikiComplete = kits.filter((k) => noGaps(k) && k.source.basis === 'wikipedia');
const withThird = kits.filter((k) => k.kits.third);
// Icon level (what the free shirts need): main colours and main pattern of the current home and away
// shirts. Shorts, socks, exact shades and fine graphics do not change whether an icon is recognisable.
const has = (k, g) => (k.source.gaps || []).includes(g);
const needsCheck = (k) => ['home-kit', 'season-details', 'main-pattern'].some((g) => has(k, g));
const iconOk = kits.filter((k) => !needsCheck(k) && !has(k, 'away-kit'));
const iconHome = kits.filter((k) => !needsCheck(k) && has(k, 'away-kit'));
const iconCheck = kits.filter(needsCheck);
const names = (list) => list.map((k) => teamName(k.team)).join(', ');

let md = `# Verification report\n\nGenerated from the data on ${new Date().toISOString().slice(0, 10)}. Every entry below has a source link and passed strict validation.\n\n`;
md += `## Summary\n\n- Teams with kits: **${kits.length}** (season 2026-27; calendar-year leagues 2027)\n`;
for (const [b, n] of Object.entries(byBasis)) md += `- ${BASIS[b]}: ${n}\n`;
md += `- Fully confirmed (shirts, shorts and socks, home and away): **${clean.length}**${clean.length ? ` — ${clean.map((k) => teamName(k.team)).join(', ')}` : ''}\n`;
md += `- Complete in the Wikipedia infobox only (shirts, shorts and socks for this season, not confirmed by a club or press source): **${wikiComplete.length}**${wikiComplete.length ? ` — ${wikiComplete.map((k) => teamName(k.team)).join(', ')}` : ''}\n`;
md += `- Third kits: **${withThird.length}** teams\n\n`;
md += `## Icon level\n\nIcons aim to be recognisable, not exact: main colour, second colour, the main pattern from our set, and sleeves or collar. Unique graphics are left out on purpose.\n\n`;
md += `- **Recognisable** (home and away shirts sourced for this season): **${iconOk.length}**\n`;
md += `- **Home recognisable, away not confirmed**: **${iconHome.length}** — ${names(iconHome)}\n`;
md += `- **Needs checking** (old season, assumed colours or pattern not seen): **${iconCheck.length}** — ${names(iconCheck)}\n\n`;
md += `## What could not be checked\n\n`;
for (const [g, teams] of Object.entries(byGap).sort((a, b) => b[1].length - a[1].length)) {
  md += `- **${GAP[g]}** — ${teams.length} team${teams.length > 1 ? 's' : ''}${teams.length === kits.length ? ' (all teams)' : `: ${teams.join(', ')}`}\n`;
}
md += `- **Not in the data at all:** goalkeeper kits; third kits for teams not counted above; kits for the women's national teams; real crests (by design — badges are generic drawings from team colours, not facts to verify).\n`;
md += `- **Rendering is simplified:** fine details (tonal patterns, zig-zags, pinstripe spacing, sponsor and maker logos) are not drawn; the renderer shows base colour, main pattern, sleeves and collar.\n\n`;
md += `## Season team lists\n\n`;
for (const s of docs('season')) md += `- ${docs('competition').find((c) => c.id === s.competition).names.en} ${s.season}: ${s.teams.length} teams — ${BASIS[s.source.basis]}, [${host(s.source.url)}](${s.source.url})\n`;
md += `\n## Every team\n\n| Team | League | Home | Away | Basis | Source | Not confirmed |\n| --- | --- | --- | --- | --- | --- | --- |\n`;
for (const k of kits) {
  md += `| ${teamName(k.team)} | ${league(k.team)} | ${shirt(k.kits.home)} | ${shirt(k.kits.away)} | ${k.source.basis} | [${host(k.source.url)}](${k.source.url}) | ${(k.source.gaps || []).join(', ') || '—'} |\n`;
}
md += `\n## Notes per team\n\n`;
for (const k of kits) if (k.source.note) md += `- **${teamName(k.team)}:** ${k.source.note}\n`;
fs.writeFileSync(path.join(ROOT, 'VERIFICATION.md'), md);
console.log(`VERIFICATION.md · ${kits.length} teams · ${clean.length} fully confirmed · icons: ${iconOk.length} recognisable, ${iconHome.length} home only, ${iconCheck.length} need checking`);
