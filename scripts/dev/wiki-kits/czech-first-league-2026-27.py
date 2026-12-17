# Writes Czech First League 2026-27 data. Team list from the 2026-27 Czech First League Wikipedia
# article (16 clubs, after Karviná's withdrawal and Artis Brno's admission). Jablonec, Slavia Prague,
# Sparta Prague and Viktoria Plzeň already exist (European league phases) and keep their files; this adds
# the other 12. Liberec and Baník Ostrava have Footy Headlines articles; the rest use the infobox values.
import os, sys, json, yaml, urllib.parse, re
def initials(name):  # any Unicode letter counts
    w = re.findall(r'[^\W\d_]+', name)
    return ''.join(x[0] for x in w).upper()[:3] if len(w) > 1 else name[:3].upper()
ROOT = sys.argv[1]; D = os.path.join(ROOT, 'data/football')
CHECKED = '2026-12-16'
W = 'https://en.wikipedia.org/wiki/'; FH = 'https://www.footyheadlines.com'
A = json.load(open(os.path.join(os.path.dirname(__file__), 'czech-first-league-fh-articles.json')))
def S(c, **k): return {'colour': c, **k}
def kit(shirt, shorts, socks): return {'shirt': shirt, 'shorts': {'colour': shorts}, 'socks': {'colour': socks}}
same = lambda c: kit(S(c), c, c)
P = lambda c, p, k, **x: S(c, pattern=p, patternColour=k, **x)
WIKI, PRESS = 'wikipedia', 'press'
OLD = ['home-kit', 'away-kit', 'season-details']
# slug, Wikipedia title, en name, city, FH key, basis, kits, note, extra gaps[, {'badge': [primary, secondary], 'url': ...}]
C = [
 ('artis-brno', 'SK Artis Brno', 'Artis Brno', 'Brno', None, WIKI,
  {'home': kit(S('#FFFFFF', collar='#D4AF37'), '#FFFFFF', '#FFFFFF'), 'away': kit(S('#0000CD'), '#FFFFFF', '#0000CD')},
  'No 2026-27 kit description found (first top-flight season). Shown as in the infobox, which uses generic templates and names no season: white with a gold collar, white shorts and socks; blue away with white shorts (dark red trim not drawn).', OLD, {'badge': ['#0000CD', '#FFFFFF']}),
 ('bohemians-1905', 'Bohemians 1905', 'Bohemians 1905', 'Prague', None, WIKI,
  {'home': kit(S('#009150', sleeves='#FFFFFF'), '#FFFFFF', '#009150'), 'away': same('#5F04B4')},
  'No 2026-27 kit description found. Shown as in the infobox: 2024-25 home (green body, white sleeves and shorts, green socks; pattern not drawn) and 2025-26 purple away.', OLD),
 ('hradec-kralove', 'FC Hradec Králové', 'Hradec Králové', 'Hradec Králové', 'Hradec Kralove', PRESS,
  {'home': kit(P('#000000', 'stripes', '#FFFFFF'), '#000000', '#000000'), 'away': kit(S('#FFD200'), '#000000', '#FFD200')},
  'Home black and white stripes with subtle abstract graphics in each stripe and a horizontal black sponsor band (not drawn); away plain yellow with a similar graphic and black accents (Footy Headlines). Shorts and socks not stated: drawn black for home, black shorts and yellow socks for away.', ['home-shorts-socks', 'away-shorts-socks']),
 ('slovan-liberec', 'FC Slovan Liberec', 'Slovan Liberec', 'Liberec', 'Slovan Liberec', PRESS,
  {'home': kit(S('#000000', collar='#FFFFFF'), '#000000', '#000000'),
   'away': kit(S('#FFFFFF'), '#FFFFFF', '#77BBFF'),
   'third': kit(P('#DBAF2D', 'band', '#77BBFF'), '#FFFFFF', '#77BBFF')},
  'Home black and blue, away white with blue details (Footy Headlines). The home kit\'s light blue asymmetric bands on the right half and the away kit\'s off-centre light blue stripe are not drawn. Shorts and socks, and the gold third with a light blue centre band edged in white (edging not drawn), from the 2026-27 infobox and its pattern images.', []),
 ('mlada-boleslav', 'FK Mladá Boleslav', 'Mladá Boleslav', 'Mladá Boleslav', None, WIKI,
  {'home': same('#0042FF'), 'away': same('#FFDD00')},
  'No 2026-27 kit description found. Shown as in the 2025-26 infobox: all blue home and all yellow away, patterns not drawn.', OLD),
 ('sigma-olomouc', 'SK Sigma Olomouc', 'Sigma Olomouc', 'Olomouc', None, WIKI,
  {'home': same('#000066'), 'away': kit(S('#FFFFFF'), '#000066', '#FFFFFF')},
  'Base colours from the 2026-27 infobox: navy home with navy shorts and socks (the home kit image shows plain navy, checked 2026-12-17); white away with navy shorts and white socks. The away shirt image was not checked (Wikimedia rate limit), so any away graphic is not drawn.', []),
 ('banik-ostrava', 'FC Baník Ostrava', 'Baník Ostrava', 'Ostrava', 'Banik Ostrava', PRESS,
  {'home': same('#FFFFFF'), 'third': same('#C8A2C8')},
  'Home predominantly white with Braille text woven into the fabric (not drawn); third lilac and purple, drawn lilac (purple parts not drawn) (Footy Headlines). Shorts and socks not stated: drawn to match. Away not covered by any 2026-27 source.', ['home-shorts-socks', 'away-kit'], {'badge': ['#0000FF', '#FFFFFF']}),
 ('pardubice', 'FK Pardubice', 'Pardubice', 'Pardubice', None, WIKI,
  {'home': kit(S('#FF0000'), '#FFFFFF', '#FFFFFF'), 'away': kit(S('#FFFFFF'), '#FF0000', '#FF0000'), 'third': same('#000000')},
  'No 2026-27 kit description found. Shown as in the 2024-25 infobox: red with white shorts and socks; white away with red shorts and socks; black third. Patterns not drawn.', OLD),
 ('slovacko', '1. FC Slovácko', 'Slovácko', 'Uherské Hradiště', None, WIKI,
  {'home': same('#FFFFFF'), 'away': same('#000060'), 'third': kit(S('#F3DDD5'), '#521900', '#F3DDD5')},
  'Base colours from the 2026-27 infobox: all white home; navy away on a plain Puma template; cream third with brown shorts. The shirt pattern images could not be checked (Wikimedia rate limit), so any graphic is not drawn.', [], {'badge': ['#000060', '#FFFFFF']}),
 ('teplice', 'FK Teplice', 'Teplice', 'Teplice', None, WIKI,
  {'home': kit(S('#FFDD00'), '#0033FF', '#FFFFFF'), 'away': same('#000000')},
  'No 2026-27 kit description found. Shown as in the infobox: 2023-24 home (yellow, blue shorts, white socks) and an all black away on a Macron template.', OLD),
 ('zbrojovka-brno', 'FC Zbrojovka Brno', 'Zbrojovka Brno', 'Brno', None, WIKI,
  {'home': kit(S('#FF0000'), '#0044FF', '#FF0000'), 'away': same('#FFFFFF'), 'third': same('#0044FF')},
  'Away (all white) and third (all blue) from the 2026-27 infobox; home still shows the 2025-26 kit: red with blue shorts and red socks. The shirt pattern images could not be checked (Wikimedia rate limit), so any graphic is not drawn.', ['home-kit']),
 ('zlin', 'FC Zlín', 'Zlín', 'Zlín', None, WIKI,
  {'home': kit(S('#FFFF00'), '#0000FF', '#FFFF00'), 'away': same('#000066')},
  'Base colours from the 2026-27 infobox: yellow with blue shorts and yellow socks; navy away. The shirt pattern images could not be checked (Wikimedia rate limit), so any graphic is not drawn.', []),
]
def dump(rel, obj):
    p = os.path.join(D, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f: yaml.safe_dump(obj, f, sort_keys=False, allow_unicode=True)
EXISTING = ['jablonec', 'slavia-prague', 'sparta-prague', 'viktoria-plzen']
for e in EXISTING: assert os.path.exists(os.path.join(D, f'clubs/cze/{e}.yaml')), e
dump('competitions/cze/first-league.yaml', {'id': 'football/competition/cze/first-league', 'sport': 'football', 'type': 'league', 'tier': 1, 'gender': 'men',
  'country': 'football/country/cze', 'names': {'en': 'Czech First League'}, 'short': 'Chance Liga'})
dump('competitions/cze/first-league/2026-27.yaml', {'id': 'football/season/cze-first-league-2026-27', 'competition': 'football/competition/cze/first-league', 'season': '2026-27',
  'start': '2026-07-25', 'end': '2027-05-29', 'teams': sorted([f'football/team/cze/{s}' for s in EXISTING] + [f'football/team/cze/{c[0]}' for c in C]),
  'source': {'verified': True, 'url': W + urllib.parse.quote('2026–27_Czech_First_League'), 'checked': CHECKED, 'basis': 'wikipedia',
             'note': '16 clubs and dates from the 2026-27 Czech First League Wikipedia article (stadiums table; Artis Brno replaced Karviná, which withdrew). The official chanceliga.cz list was not checked.'}})
WHITE = ('#FFFFFF',)
for row in C:
    slug, wt, en, city, fhk, basis, kits, note, gaps = row[:9]
    h = kits['home']['shirt']; prim = h['colour']; pat = h.get('pattern')
    if pat == 'stripes':
        sec = h['patternColour']
        if prim in WHITE: prim, sec = sec, prim
        badge = {'shape': 'shield-a', 'pattern': 'stripes', 'colours': [prim, sec]}
    else:
        sec = h.get('sleeves') or kits['home']['shorts']['colour']
        if sec == prim and 'away' in kits: sec = kits['away']['shirt']['colour']
        if sec == prim: sec = '#000000' if prim == '#FFFFFF' else '#FFFFFF'
        if prim in WHITE: prim, sec = sec, prim
        badge = {'shape': 'shield-a', 'pattern': 'solid', 'colours': [prim]}
    ov = row[9] if len(row) > 9 else {}
    if 'badge' in ov:  # white home kits: badge from the club's other sourced colours
        prim, sec = ov['badge']; badge = {'shape': 'shield-a', 'pattern': 'solid', 'colours': [prim]}
    badge['initials'] = initials(en)
    wurl = W + urllib.parse.quote(wt.replace(' ', '_'))
    arts = [FH + a for a in A.get(fhk, [])] if fhk else []
    dump(f'clubs/cze/{slug}.yaml', {'id': f'football/club/cze/{slug}', 'country': 'football/country/cze', 'names': {'en': en}, 'short': en, 'city': city,
        'colours': {'primary': prim, 'secondary': sec}, 'badge': badge,
        'teams': [{'id': f'football/team/cze/{slug}', 'category': 'men', 'names': {'en': en}}],
        'source': {'verified': True, 'url': wurl, 'checked': CHECKED, 'basis': 'wikipedia',
                   'note': 'Name and city from the 2026-27 Czech First League Wikipedia article; club colours follow the kits as sourced. Badge initials are generic, built from the name.'}})
    lead = ('Colours from the Wikipedia kit infobox, so shades are approximate. ' if basis == WIKI
            else 'Kit described by Footy Headlines; hex values approximate the named colours. ')
    full = lead + note + (' Footy Headlines: ' + ' ; '.join(arts) if arts else '')
    url = ov.get('url') or (wurl if basis == WIKI else arts[0])
    dump(f'clubs/cze/{slug}/kits/2026-27.yaml', {'team': f'football/team/cze/{slug}', 'season': '2026-27', 'kits': kits,
        'source': {'verified': True, 'url': url, 'note': full, 'checked': CHECKED, 'basis': basis, 'gaps': sorted(set(['exact-shades'] + gaps + (['main-pattern'] if 'not checked' in note or 'could not be checked' in note else [])))}})
print('wrote', len(C), 'clubs')
