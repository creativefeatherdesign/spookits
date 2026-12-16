# Writes Belgian Pro League 2026-27 data. Team list from the 2026-27 Belgian Pro League Wikipedia article
# (18 clubs). Anderlecht, Club Brugge, Gent, Sint-Truiden and Union SG already exist (European league
# phases) and keep their files; this adds the other 13. Kits from Footy Headlines text (basis press) or the Wikipedia infobox where it
# shows 2026-27 pattern files (basis wikipedia, base hex values; pattern images not measured).
# Where neither describes the 2026-27 home kit, the club colours from an older infobox are shown
# with home-kit and season-details gaps.
import os, sys, json, yaml, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from bl_meta import initials
ROOT = sys.argv[1]; D = os.path.join(ROOT, 'data/football')
CHECKED = '2026-12-16'
W = 'https://en.wikipedia.org/wiki/'; FH = 'https://www.footyheadlines.com'
A = json.load(open(os.path.join(os.path.dirname(__file__), 'belgian-pro-league-fh-articles.json')))
def S(c, **k): return {'colour': c, **k}
def kit(shirt, shorts, socks): return {'shirt': shirt, 'shorts': {'colour': shorts}, 'socks': {'colour': socks}}
same = lambda c: kit(S(c), c, c)
P = lambda c, p, k, **x: S(c, pattern=p, patternColour=k, **x)
WIKI, PRESS = 'wikipedia', 'press'
# slug, Wikipedia title, en name, city, FH key, basis, kits, note, extra gaps[, {'badge': [primary, secondary]}]
C = [
 ('antwerp', 'Royal Antwerp FC', 'Antwerp', 'Antwerp', 'Royal Antwerp', PRESS,
  {'home': kit(S('#E30613', collar='#FFFFFF'), '#FFFFFF', '#E30613'),
   'away': kit(S('#F2EEE3', collar='#7A1F2B'), '#F2EEE3', '#F2EEE3'),
   'third': kit(S('#14275A', collar='#C9A227'), '#14275A', '#14275A')},
  'Home traditional red with a tonal jacquard, white side panels and piping (not drawn) and a white collar, white shorts and red socks. Away off-white with maroon and gold details; shorts and socks not stated, matched to the shirt. Third deep blue with gold accents, matching deep blue shorts and socks.', ['away-shorts-socks']),
 ('beveren', 'SK Beveren', 'Beveren', 'Beveren', None, WIKI,
  {'home': kit(S('#FFE500'), '#0033A0', '#FFE500')},
  'No 2026-27 kit description could be read (no Footy Headlines article; the infobox has no kit). Home shown in the club colours named in the Wikipedia article, yellow and blue; the layout (yellow shirt and socks, blue shorts) is not confirmed. Away left out.', ['home-kit', 'season-details', 'away-kit']),
 ('cercle-brugge', 'Cercle Brugge KSV', 'Cercle Brugge', 'Bruges', 'Cercle Brugge', PRESS,
  {'home': kit(P('#00852D', 'stripes', '#000000'), '#000000', '#000000'),
   'away': same('#FFFFFF')},
  'Home green and black stripes, the black stripes with a stepped gradient (not drawn); black shorts and socks from the 2025-26 infobox. Away white with asymmetric green and black double pinstripes (not drawn), white shorts and socks.', ['home-shorts-socks']),
 ('charleroi', 'Royal Charleroi SC', 'Charleroi', 'Charleroi', 'Charleroi', PRESS,
  {'home': same('#FFFFFF'), 'third': same('#000000')},
  'The 2026-27 home shirt is described only as a gradient stripes design, with no colours. Home shown in the base colour of the 2024-25 infobox (white, its stripe pattern not drawn). Third black with a regional landmarks graphic (not drawn) and black and white collar and cuffs; shorts and socks not stated. Away not found.', ['home-kit', 'season-details', 'away-kit']),
 ('genk', 'KRC Genk', 'Genk', 'Genk', 'Genk', PRESS,
  {'home': kit(S('#007AFF'), '#FFFFFF', '#0000FF'), 'away': kit(S('#FFFFFF'), '#0000FF', '#FFFFFF'),
   'third': same('#9CC9EA')},
  'Footy Headlines says only that the 2026-27 home and away shirts keep the traditional blue and white; they are shown as in the 2025-26 infobox (blue home with white shorts, white away with blue shorts). Third light blue with a darker diagonal graphic (not drawn), light blue shorts and socks.', ['home-kit', 'away-kit']),
 ('kortrijk', 'KV Kortrijk', 'Kortrijk', 'Kortrijk', 'KV Kortrijk', PRESS,
  {'home': same('#E30613'), 'away': same('#F3EBD8'),
   'third': kit(S('#141B2D', collar='#F0E6CC'), '#141B2D', '#141B2D')},
  'The third-kit article mentions the red home shirt and ivory away kit (no separate articles); shorts and socks not stated, matched to the shirt. Third dark navy and black with a cream polo collar and cuffs; shorts and socks not stated.', ['home-shorts-socks', 'away-shorts-socks']),
 ('la-louviere', 'RAAL La Louvière', 'La Louvière', 'La Louvière', None, WIKI,
  {'home': same('#009150'), 'away': same('#000060')},
  'No 2026-27 kit description found (no Footy Headlines article). Shown as in the 2025-26 infobox: green home, navy away, patterns not drawn.', ['home-kit', 'away-kit', 'season-details']),
 ('lommel', 'Lommel SK', 'Lommel', 'Lommel', 'Lommel SK', PRESS,
  {'home': kit(P('#009150', 'pinstripes', '#FFFFFF', collar='#FFFFFF'), '#FFFFFF', '#009150'),
   'away': same('#D8C7A1'), 'third': same('#000000')},
  'Home green with thin white pinstripes and white collar and cuffs, white shorts and green socks. Away sand-beige with subtle pinstripes (not drawn); shorts and socks not stated, matched to the shirt. Third black with matching black shorts and socks. Shades for green from the 2025-26 infobox.', ['away-shorts-socks']),
 ('mechelen', 'KV Mechelen', 'Mechelen', 'Mechelen', 'KV Mechelen', PRESS,
  {'home': kit(P('#E30613', 'band', '#FFD700', collar='#FFD700'), '#000000', '#000000'),
   'third': same('#1F5FBF')},
  'Home a wide central yellow panel framed by red side panels and red sleeves, yellow collar and cuffs, black shorts and matching socks. Third a blue gradient (drawn plain); shorts and socks not stated. No away article found.', ['away-kit']),
 ('oh-leuven', 'Oud-Heverlee Leuven', 'OH Leuven', 'Leuven', 'Leuven', PRESS,
  {'home': same('#FFFFFF') | {'shirt': S('#FFFFFF', collar='#1A1A1A')},
   'away': same('#000000') | {'shirt': P('#000000', 'stripes', '#0B4D2C', collar='#0B4D2C')}},
  'Home white with a tonal pattern, red-black-green gradient side panels (not drawn) and dark trim. Away black with deep green vertical stripes and orange pinstripes (pinstripes not drawn), dark green collar and cuffs. Shorts and socks not stated, matched to the shirts.', ['home-shorts-socks', 'away-shorts-socks']),
 ('standard-liege', 'Standard Liège', 'Standard Liège', 'Liège', 'Standard Liege', WIKI,
  {'home': same('#DD0000'),
   'away': kit(P('#000000', 'pinstripes', '#C8102E'), '#000000', '#000000'),
   'third': kit(S('#6EC6E8', collar='#000000'), '#6EC6E8', '#6EC6E8')},
  'Home deep red with tonal stripes (not drawn) and red shorts and socks, from the 2026-27 infobox and Footy Headlines. Away black with thin red and gold pinstripes (drawn red), black shorts and socks per the infobox. Third sky blue with a black collar (Footy Headlines; the infobox base is turquoise).', []),
 ('westerlo', 'KVC Westerlo', 'Westerlo', 'Westerlo', 'KVC Westerlo', PRESS,
  {'home': kit(S('#FFFF00'), '#0000FF', '#FFFF00'), 'away': same('#FFFFFF')},
  'Footy Headlines says only that the 2026-27 home shirt keeps the traditional yellow and blue; shown as in the 2025-26 infobox (yellow shirt and socks, blue shorts). Away white with tonal shadow stripes and red and orange collar accents (not drawn), white shorts and socks.', ['home-kit']),
 ('zulte-waregem', 'SV Zulte Waregem', 'Zulte Waregem', 'Waregem', 'SV Zulte Waregem', PRESS,
  {'home': kit(P('#E4002B', 'stripes', '#00703C', collar='#FFFFFF'), '#E4002B', '#E4002B'),
   'third': kit(P('#000000', 'pinstripes', '#C0C0C0', collar='#C0C0C0'), '#000000', '#000000')},
  'Home bold red panels separated by thinner green stripes with white piping (drawn as even stripes), white V-neck collar; red shorts and socks from the older infobox. Third black with silver pinstripes and silver collar; shorts and socks not stated. The only away article is for the women\'s team: left out.', ['home-shorts-socks', 'away-kit']),
]
def dump(rel, obj):
    p = os.path.join(D, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f: yaml.safe_dump(obj, f, sort_keys=False, allow_unicode=True)
EXISTING = ['anderlecht', 'club-brugge', 'gent', 'sint-truiden', 'union-saint-gilloise']
for e in EXISTING: assert os.path.exists(os.path.join(D, f'clubs/bel/{e}.yaml')), e
dump('competitions/bel/pro-league.yaml', {'id': 'football/competition/bel/pro-league', 'sport': 'football', 'type': 'league', 'tier': 1, 'gender': 'men',
  'country': 'football/country/bel', 'names': {'en': 'Belgian Pro League', 'nl': 'Jupiler Pro League', 'fr': 'Jupiler Pro League'}, 'short': 'Pro League'})
dump('competitions/bel/pro-league/2026-27.yaml', {'id': 'football/season/bel-pro-league-2026-27', 'competition': 'football/competition/bel/pro-league', 'season': '2026-27',
  'start': '2026-08-07', 'end': '2027-05-23', 'teams': sorted([f'football/team/bel/{s}' for s in EXISTING] + [f'football/team/bel/{c[0]}' for c in C]),
  'source': {'verified': True, 'url': W + urllib.parse.quote('2026–27_Belgian_Pro_League'), 'checked': CHECKED, 'basis': 'wikipedia',
             'note': '18 clubs and dates from the 2026-27 Belgian Pro League Wikipedia article (stadiums table). The official proleague.be list was not checked.'}})
WHITE = ('#FFFFFF',)
for row in C:
    slug, wt, en, city, fhk, basis, kits, note, gaps = row[:9]
    h = kits['home']['shirt']; prim = h['colour']; pat = h.get('pattern')
    if pat == 'stripes':
        sec = h['patternColour']
        if prim in WHITE: prim, sec = sec, prim
        badge = {'shape': 'shield-a', 'pattern': 'stripes', 'colours': [prim, sec]}
    elif pat == 'band':  # shirt colour with a broad centre band; the band colour leads
        sec = prim; prim = h['patternColour']
        badge = {'shape': 'shield-a', 'pattern': 'band', 'colours': [sec, prim]}
    else:
        sec = h.get('sleeves') or kits['home']['shorts']['colour']
        if sec == prim and 'away' in kits: sec = kits['away']['shirt']['colour']
        if sec == prim: sec = '#000000' if prim == '#FFFFFF' else '#FFFFFF'
        if prim in WHITE: prim, sec = sec, prim
        badge = {'shape': 'shield-a', 'pattern': 'solid', 'colours': [prim]}
    ov = row[9] if len(row) > 9 else {}
    if 'badge' in ov:  # all-white kits: use the named trim colour  instead of black
        prim, sec = ov['badge']; badge = {'shape': 'shield-a', 'pattern': 'solid', 'colours': [prim]}
    badge['initials'] = initials(en)
    wurl = W + urllib.parse.quote(wt.replace(' ', '_'))
    arts = [FH + a for a in A.get(fhk, [])] if fhk else []
    dump(f'clubs/bel/{slug}.yaml', {'id': f'football/club/bel/{slug}', 'country': 'football/country/bel', 'names': {'en': en}, 'short': en, 'city': city,
        'colours': {'primary': prim, 'secondary': sec}, 'badge': badge,
        'teams': [{'id': f'football/team/bel/{slug}', 'category': 'men', 'names': {'en': en}}],
        'source': {'verified': True, 'url': wurl, 'checked': CHECKED, 'basis': 'wikipedia',
                   'note': 'Name and city from the 2026-27 Belgian Pro League Wikipedia article; club colours follow the home kit as sourced. Badge initials are generic, built from the name.'}})
    lead = ('Colours from the 2026-27 Wikipedia kit infobox base values (pattern images not measured), so shades are approximate. ' if basis == WIKI
            else 'Kit described by Footy Headlines; hex values approximate the named colours. ')
    full = lead + note + (' Footy Headlines: ' + ' ; '.join(arts) if arts else '')
    url = wurl if basis == WIKI else arts[0]
    dump(f'clubs/bel/{slug}/kits/2026-27.yaml', {'team': f'football/team/bel/{slug}', 'season': '2026-27', 'kits': kits,
        'source': {'verified': True, 'url': url, 'note': full, 'checked': CHECKED, 'basis': basis, 'gaps': sorted(set(['exact-shades'] + gaps))}})
print('wrote', len(C), 'clubs')
