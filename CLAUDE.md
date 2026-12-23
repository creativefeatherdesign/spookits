# CLAUDE.md — spookits

Open, structured team visual identity (colours, generic badges, kits, flags) for every sport, starting with football. Unofficial: no real crests, sponsor or kit-maker logos — ever.

## Commands

```bash
npm install
npm run validate          # schema, IDs, references, sources — must pass
npm run build             # validate + dist/free (public subset) + dist/pro (everything)
npm run demo              # apps/demo/index.html (self-contained browse page)
node scripts/report.js    # regenerate VERIFICATION.md
node scripts/dev/sheet.mjs srb/partizan nat/fra-fff   # preview sheet (clubs cc/slug, national teams nat/<association>) → check visually
```

Run `npm run build` and `node scripts/report.js` before every commit. CI (`.github/workflows/validate.yml`) runs the same on every push and pull request.

## Data rules — the most important part of this repo

1. **Never enter real-world facts from memory.** Team lists, colours, kits, names, cities: look them up and link the source. If it cannot be sourced, it does not go in.
2. Every club, association, season and kit file needs `source` with `verified: true`, `url`, `basis` (`official` | `press` | `wikipedia`) and `checked` (YYYY-MM-DD). Validation fails otherwise.
3. Record what the source did **not** confirm in `source.gaps` (`home-kit`, `home-shorts-socks`, `away-shorts-socks`, `away-kit`, `season-details`, `main-pattern`, `exact-shades`). Never claim more than the source says. Use `main-pattern` when only base colours were seen (pattern image not checked).
4. Prefer sources in this order: club / league / kit maker → kit news (Footy Headlines, club press releases) → Wikipedia kit infobox (read it via `https://en.wikipedia.org/w/api.php?action=parse&page=TITLE&prop=wikitext&section=0&format=json`).
5. Do not get around bot checks or paywalls on kit sites. Record the gap instead.
6. Tell the user up front — not at the end — anything that could not be verified.
7. When adding a league, do it one league at a time; after it, regenerate `VERIFICATION.md` and summarise what was and was not confirmed.
8. **Fidelity: recognisable, not exact.** A kit is an icon: get the main colour, second colour, the main pattern from our set (stripes, hoops, halves, sash, band, chevron, quartered, pinstripes, checks), and sleeves or collar right. Do not draw unique graphics (illustrations, maps, mascots, tonal or bespoke prints): describe them in the note as "not drawn". This keeps icons generic, which is also the safer side legally. What matters is the right season, right main colours and the right main pattern; `VERIFICATION.md` reports this as "Icon level".

## Plans (Free vs Pro)

Free: current-season home/away shirts in 2D, 2D badges, flags, men's teams. Pro: 3D, shorts and socks, third and goalkeeper kits, women's kits, older seasons, large PNG, bulk download, higher API limits. The split lives in `config/tiers.yaml` and `scripts/build.js`; keep them in step. Never publish `dist/pro/` or the paid data.

## Layout

- `schemas/` — JSON Schema per entity; `common.schema.json` holds shared defs (ids, hex, names, source, badge, patterns).
- `data/football/` — YAML, one file per entity: `confederations/`, `countries/` (ISO code = flag code), `associations/` (+ `kits/`), `competitions/{cc}/{comp}.yaml` and `/{season}.yaml` (team membership per season), `clubs/{cc}/{slug}.yaml` and `clubs/{cc}/{slug}/kits/{season}.yaml`.
- `packages/render/index.js` — spec → SVG, isomorphic, no dependencies. `renderKit(kit, { parts, style, size })`, `renderBadge(badge, { style })`, `renderChip()`.
- `library/garments/shirt-3d-overlay.svg` — the 3D shading layer, designed by Vlad in Figma (400×424 shirt shape, black/white at low opacity, root `fill="none"`). Replace the file to change the 3D look; do not hand-edit it.
- `library/garments/shirt-elegant.svg` — the Elegant tee (shirts only), generated from the designer's Illustrator export by `python3 scripts/dev/elegant-template.py tee.svg`. Panels are tagged `{body}`, `{sleeve}`, `{collar}`, `{cuff}` and filled from the kit; patterns go in at `<!--PATTERN-->`. When the designer sends a new export, rerun the script (and fix its ROLE list if the panels changed); do not hand-edit the output.
- `scripts/` — `load.js`, `validate.js`, `build.js`, `build-demo.js`, `report.js`.
- `apps/demo/template.html` — browse page; `build-demo.js` inlines data and renderer.

## Conventions

- IDs are permanent slugs: `football/club/srb/crvena-zvezda`, `football/team/srb/crvena-zvezda`, `football/season/srb-superliga-2026-27`. A renamed club keeps its ID and gets an alias.
- Names: `en` required; Serbian clubs also `sr-Latn` and `sr-Cyrl`.
- Kit options: `parts` = `shirt` | `shirt-shorts` | `kit` | list; `style` = `flat` | `3d` | `elegant` (Elegant draws the shirt only and ignores `parts`; Pro).
- Badges are generic: our own shapes (`shield-a`, `shield-b`, `round`) + team colours + optional initials in a neutral font. Never draw or describe a real crest's symbols or silhouette.
- Flags come from the MIT `flag-icons` package; don't redraw them.

## Open work

- Figma overlays for shorts and socks (currently drawn in code in `shortsBody` / `socksBody`).
- Close gaps listed in `VERIFICATION.md` (shorts/socks, Serbian 2026-27 shirt details, Železničar away, Liverpool home).
- Third and goalkeeper kits (schema, renderer and build handle them; no data yet); women's kits.
- Required set (2026-27): Premier League, La Liga, Bundesliga, Serie A, Ligue 1, Liga Portugal, Saudi Pro League, Champions League, Europa League and Conference League league phases (all done).
  European entries add only the clubs that play in them, not their whole domestic leagues. Team lists come from the Wikipedia league-phase articles.
- All 55 UEFA men's national teams (done; England and Serbia predate the batch and still use their older infobox-only kits).
- Other leagues by UEFA country ranking, one at a time: Eredivisie, Belgian Pro League, Süper Lig, Super League Greece, Czech First League, Ekstraklasa and Danish Superliga 2026-27 done; next Norway and Sweden (they run by calendar year, so 2027).
- Name: Sportikit (repo still `spookits`). Domain not yet registered or checked.
- Undecided: licence for the free data (CC BY 4.0 vs ODbL); legal review before charging.
