import fs from 'fs'; import * as yaml from 'js-yaml';
import { renderKit, renderBadge, setShirtOverlay } from '../../packages/render/index.js';
setShirtOverlay(fs.readFileSync('library/garments/shirt-3d-overlay.svg','utf8'));
const ids = process.argv.slice(2);
let html = '<html><body style="background:#4f4f4f;margin:20px;font-family:sans-serif;color:#ddd">';
for (const p of ids) {
  // clubs as cc/slug; national teams as nat/<association file> (men's team)
  const nat = p.startsWith('nat/');
  const club = yaml.load(fs.readFileSync(nat ? `data/football/associations/${p.slice(4)}.yaml` : `data/football/clubs/${p}.yaml`,'utf8'));
  const team = club.teams.find((t) => t.category === 'men');
  if (nat) club.short = team.names.en;
  const k = yaml.load(fs.readFileSync(nat ? `data/football/associations/kits/${team.id.split('/').pop()}-2026-27.yaml` : (fs.existsSync(`data/football/clubs/${p}/kits/2026-27.yaml`) ? `data/football/clubs/${p}/kits/2026-27.yaml` : `data/football/clubs/${p}/kits/2027.yaml`),'utf8')).kits;
  html += `<div style="display:flex;gap:18px;align-items:flex-end;margin-bottom:14px"><div style="width:120px">${club.short}</div>`
   + renderBadge(club.badge,{size:90}) + renderBadge(club.badge,{size:90,style:'3d'})
   + renderKit(k.home,{parts:'shirt',size:110}) + renderKit(k.home,{parts:'shirt',style:'3d',size:110})
   + renderKit(k.home,{parts:'kit',size:220}) + renderKit(k.home,{parts:'kit',style:'3d',size:220}) + (k.away ? renderKit(k.away,{parts:'shirt-shorts',style:'3d',size:170}) : '') + (k.third ? renderKit(k.third,{parts:'shirt-shorts',style:'3d',size:170}) : '') + '</div>';
}
const out = process.env.SHEET_OUT || 'dist/sheet.html';
fs.mkdirSync(out.replace(/\/[^/]*$/, ''), { recursive: true });
fs.writeFileSync(out, html+'</body></html>');
console.log(out);
