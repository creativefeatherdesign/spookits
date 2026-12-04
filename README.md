# Sportikit

Open, structured team visual identity — colours, generic badges, kits and flags — for every sport, starting with football.

> **Unofficial.** Badges and kits are generic drawings made from team colours. No real crests, sponsor or kit-maker logos. Not affiliated with or endorsed by any club, league or federation.

## Status: prototype 0.3

- Football, season 2026-27: Serbian SuperLiga (14 clubs), Premier League (20 clubs), Serbia and England national teams, all 6 confederations, UEFA Champions League.
- Every kit file links its source. Premier League shirts are checked against 2026-27 kit reports (shorts and socks are usual colours where the source is silent). Serbian clubs use the current Wikipedia kit infobox, plus official 2026-27 news for Crvena zvezda, Partizan and Železničar.
- Season team lists are verified (sources in each season file).

## Plans

Defined in `config/tiers.yaml`; `npm run build` writes both.

| | Free (`dist/free/`, public) | Pro (`dist/pro/`, API key only) |
| --- | --- | --- |
| Shirts, current season, home + away | 2D | 2D + 3D |
| Badges | 2D | 2D + 3D |
| Shorts and socks, full kit | — | ✓ |
| Third and goalkeeper kits | — | ✓ |
| Women's teams' kits | — | ✓ |
| Older seasons | — | ✓ |
| Large PNG export, bulk download, higher API limits | — | ✓ (API) |

Never publish `dist/pro/`, `dist/football.json` or the paid data.

## Quick start

```bash
npm install
npm run validate   # schema, unique IDs, references, kits per season
npm run build      # validate + dist/football.json + every SVG
npm run demo       # apps/demo/index.html (self-contained browse page)
node scripts/report.js   # VERIFICATION.md: what each source confirmed and what it did not
```

## Layout

```
schemas/                 JSON Schema per entity (common, sport, confederation, country,
                         association, competition, season, club, kits)
data/football/
  sport.yaml
  confederations/*.yaml
  countries/*.yaml               ISO code doubles as the flag code (rs, gb-eng)
  associations/*.yaml            national associations and their teams
  associations/kits/*.yaml       national team kits per season
  competitions/{cc}/{comp}.yaml
  competitions/{cc}/{comp}/{season}.yaml   which teams play that season
  clubs/{cc}/{club}.yaml         club, colours, badge spec, teams
  clubs/{cc}/{club}/kits/{season}.yaml
config/tiers.yaml              what Free and Pro include
library/garments/shirt-3d-overlay.svg      3D shading layer (designed in Figma)
packages/render/index.js        spec → SVG (isomorphic, no dependencies)
scripts/                        load, validate, build, build-demo; dev/sheet.mjs = preview sheet
apps/demo/template.html         browse page; build-demo inlines data + renderer
```

## IDs

Permanent, readable: `football/club/srb/crvena-zvezda`, `football/team/srb/crvena-zvezda`, `football/season/srb-superliga-2026-27`. A renamed club keeps its ID and gets an alias.

## Rendering options

| Option | Values | Default |
| --- | --- | --- |
| `parts` | `shirt`, `shirt-shorts`, `kit`, or a list such as `['shorts','socks']` | `shirt` |
| `style` | `flat`, `3d` (shading overlay on top; same colours underneath) | `flat` |
| `size` | height in px; omit for a scalable SVG | — |

```js
import { renderKit, renderBadge, setShirtOverlay } from './packages/render/index.js';
setShirtOverlay(fs.readFileSync('library/garments/shirt-3d-overlay.svg', 'utf8'));
renderKit(kits.home, { parts: 'kit', style: '3d' });
renderBadge(club.badge, { style: '3d' });
```

Built files: `dist/img/football/team/{cc}/{slug}/{season}/{home|away}-{parts}[-3d].svg`, `dist/img/football/{club|association}/{cc}/{slug}/badge[-3d].svg`, `dist/img/flags/{iso}.svg`.

## Changing the look

- **Shirt shading:** replace `library/garments/shirt-3d-overlay.svg` with a new Figma export on the same 400×424 shirt shape (black/white at low opacity only, root `fill="none"`). Every team updates on the next build.
- **Shorts and socks shading** are still drawn in code (`shortsBody`, `socksBody` in the renderer) — next candidates for Figma overlays.
- **Badge shapes:** `BADGE_SHAPES` in the renderer (`shield-a`, `shield-b`, `round`).

## Data rules (enforced by `npm run validate` and CI)

- Every club, association, season and kit file needs `source` with `verified: true`, `url`, `basis` (`official`, `press` or `wikipedia`) and `checked` (date).
- List what the source did **not** confirm in `source.gaps` (e.g. `home-shorts-socks`, `away-kit`, `season-details`).
- Every team in a season needs a kit file for that season.
- Nothing is entered from memory. If it cannot be sourced, it does not go in.

## Contributing a fix

1. Edit the club or kit YAML and fill in `source` as above.
2. `npm run validate` must pass.
3. Open a pull request.

## Next steps (from the plan)

- Verify Serbian and English club colours; add third and goalkeeper kits.
- CI: validation + preview images on each pull request.
- Top 5 European leagues, all FIFA national teams.
- npm package, CDN via jsDelivr, then the hosted API (`/v1/...`) with sport-scoped keys.

## Licences

Code MIT. Data licence to decide (CC BY 4.0 or ODbL). Flags from [flag-icons](https://github.com/lipis/flag-icons) (MIT).
