# Writes Super League Greece 2026-27 data. Team list from the 2026-27 Super League Greece Wikipedia
# article (14 clubs). AEK Athens, OFI, Olympiacos and Panathinaikos already exist (European league
# phases) and keep their files; this adds the other 10. Aris and Kalamata home colours were measured
# from their 2026-27 infobox pattern images (body only); the rest use base values or Footy Headlines text.
import os, sys, json, yaml, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
import re
def initials(name):  # like bl_meta.initials, but any Unicode letter counts
    w = re.findall(r'[^\W\d_]+', name)
    return ''.join(x[0] for x in w).upper()[:3] if len(w) > 1 else name[:3].upper()
ROOT = sys.argv[1]; D = os.path.join(ROOT, 'data/football')
CHECKED = '2026-12-16'
W = 'https://en.wikipedia.org/wiki/'; FH = 'https://www.footyheadlines.com'
A = json.load(open(os.path.join(os.path.dirname(__file__), 'super-league-greece-fh-articles.json')))
def S(c, **k): return {'colour': c, **k}
def kit(shirt, shorts, socks): return {'shirt': shirt, 'shorts': {'colour': shorts}, 'socks': {'colour': socks}}
same = lambda c: kit(S(c), c, c)
P = lambda c, p, k, **x: S(c, pattern=p, patternColour=k, **x)
WIKI, PRESS = 'wikipedia', 'press'
# slug, Wikipedia title, en name, city, FH key, basis, kits, note, extra gaps[, {'badge': [primary, secondary]}]
C = [
 ('kifisia', 'A.E. Kifisia F.C.', 'Kifisia', 'Athens', None, WIKI,
  {'home': kit(P('#002147', 'pinstripes', '#FFFFFF'), '#002147', '#002147'), 'away': same('#FFFFFF')},
  'No 2026-27 kit description found. Shown as in the infobox, which uses generic templates and names no season: navy with thin white stripes, navy shorts (socks not given, drawn navy); white away.', ['home-kit', 'away-kit', 'season-details']),
 ('aris', 'Aris Thessaloniki F.C.', 'Aris', 'Thessaloniki', 'Aris Thessaloniki', WIKI,
  {'home': kit(P('#F0E600', 'hoops', '#000000'), '#000000', '#000000')},
  'Home measured from the 2026-27 infobox pattern image: yellow with a jagged black horizontal graphic (drawn as hoops), black shorts and socks. Footy Headlines confirms plain Nike templates but gives no colours. Away left out: its template colours were not confirmed.', ['away-kit']),
 ('asteras-tripolis', 'Asteras Tripolis F.C.', 'Asteras Tripolis', 'Tripoli', 'Asteras Tripolis', WIKI,
  {'home': same('#FFFF00'), 'away': kit(P('#0000FF', 'pinstripes', '#FFFF00'), '#0000FF', '#0000FF')},
  'Home yellow and blue on a Nike template (blue trim not drawn); away navy blue with thin yellow and grey stripes (Footy Headlines). Base colours, shorts and socks from the 2026-27 infobox.', []),
 ('atromitos', 'Atromitos F.C.', 'Atromitos', 'Athens', None, WIKI,
  {'home': same('#FFFFFF'), 'away': kit(S('#000077', sleeves='#92B6DC'), '#92B6DC', '#92B6DC'), 'third': same('#FF5A00')},
  'No 2026-27 kit description found. Shown as in the 2025-26 infobox: white home (pattern not drawn), navy away with light blue sleeves, shorts and socks, orange third.', ['home-kit', 'away-kit', 'season-details'], {'badge': ['#000077', '#FFFFFF']}),
 ('iraklis', 'Iraklis F.C. (Thessaloniki)', 'Iraklis', 'Thessaloniki', None, WIKI,
  {'home': same('#000066'), 'away': same('#FFFFFF')},
  'No 2026-27 kit description found. Shown as in the infobox (generic templates, no season): navy home, white away; the article names blue and white as the club colours.', ['home-kit', 'away-kit', 'season-details']),
 ('kalamata', 'Kalamata F.C.', 'Kalamata', 'Kalamata', None, WIKI,
  {'home': kit(P('#FFFFFF', 'band', '#000000', sleeves='#000000'), '#000000', '#000000')},
  'Home measured from the 2026-27 infobox pattern image: white with a broad black centre band edged in orange (edging not drawn), black sleeves, shorts and socks. Away left out: the infobox shows only a template. No Footy Headlines article.', ['away-kit']),
 ('levadiakos', 'Levadiakos F.C.', 'Levadiakos', 'Livadeia', None, WIKI,
  {'home': same('#005754'), 'away': same('#FFFFFF')},
  'No 2026-27 kit description found. Shown as in the 2025-26 infobox: dark green home and white away, patterns not drawn.', ['home-kit', 'away-kit', 'season-details']),
 ('panetolikos', 'Panetolikos F.C.', 'Panetolikos', 'Agrinio', 'Panetolikos', PRESS,
  {'home': kit(S('#FFEA00', collar='#0033CC'), '#FFEA00', '#FFEA00'),
   'away': kit(S('#0033CC', collar='#FFEA00'), '#0033CC', '#0033CC')},
  'Home traditional yellow with royal blue collar and cuffs; away blue with yellow collar and cuffs; both with a graphic of the hero Titormos (not drawn). Shorts and socks not stated, drawn as in the 2025-26 infobox (matching the shirt).', ['home-shorts-socks', 'away-shorts-socks']),
 ('paok', 'PAOK FC', 'PAOK', 'Thessaloniki', 'PAOK', PRESS,
  {'home': kit(P('#FFFFFF', 'stripes', '#000000', sleeves='#000000'), '#FFFFFF', '#FFFFFF'),
   'away': kit(S('#FFFFFF', collar='#000000'), '#FFFFFF', '#FFFFFF'),
   'third': kit(S('#1262D2', collar='#000000'), '#1262D2', '#1262D2')},
  'Home thin black and white stripes with solid black sleeves (Footy Headlines); white shorts and socks from the 2026-27 infobox. Away white with a jacquard pattern and black collar, cuffs and shoulder piping; shorts and socks not stated. The royal blue kit with matching shorts and socks (Footy Headlines calls it the fourth kit, the infobox lists it third) is shown as third. The black centenary away kit is a limited edition: left out.', ['away-shorts-socks']),
 ('volos', 'Volos F.C.', 'Volos', 'Volos', None, WIKI,
  {'home': same('#FF0000'), 'away': same('#FFFFFF'), 'third': same('#000049')},
  'No 2026-27 kit description found. Shown as in the 2025-26 infobox: red home, white away and navy third, patterns not drawn.', ['home-kit', 'away-kit', 'season-details']),
]
def dump(rel, obj):
    p = os.path.join(D, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f: yaml.safe_dump(obj, f, sort_keys=False, allow_unicode=True)
EXISTING = ['aek-athens', 'ofi-crete', 'olympiacos', 'panathinaikos']
for e in EXISTING: assert os.path.exists(os.path.join(D, f'clubs/grc/{e}.yaml')), e
dump('competitions/grc/super-league.yaml', {'id': 'football/competition/grc/super-league', 'sport': 'football', 'type': 'league', 'tier': 1, 'gender': 'men',
  'country': 'football/country/grc', 'names': {'en': 'Super League Greece', 'el': 'Σούπερ Λίγκα Ελλάδα'}, 'short': 'Super League'})
dump('competitions/grc/super-league/2026-27.yaml', {'id': 'football/season/grc-super-league-2026-27', 'competition': 'football/competition/grc/super-league', 'season': '2026-27',
  'start': '2026-08-22', 'end': '2027-05-23', 'teams': sorted([f'football/team/grc/{s}' for s in EXISTING] + [f'football/team/grc/{c[0]}' for c in C]),
  'source': {'verified': True, 'url': W + urllib.parse.quote('2026–27_Super_League_Greece'), 'checked': CHECKED, 'basis': 'wikipedia',
             'note': '14 clubs and dates from the 2026-27 Super League Greece Wikipedia article (stadiums table). The official slgr.gr list was not checked.'}})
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
    if 'badge' in ov:  # kits without a usable shirt colour: use the club colours the article names
        prim, sec = ov['badge']; badge = {'shape': 'shield-a', 'pattern': 'solid', 'colours': [prim]}
    badge['initials'] = initials(en)
    wurl = W + urllib.parse.quote(wt.replace(' ', '_'))
    arts = [FH + a for a in A.get(fhk, [])] if fhk else []
    dump(f'clubs/grc/{slug}.yaml', {'id': f'football/club/grc/{slug}', 'country': 'football/country/grc', 'names': {'en': en}, 'short': en, 'city': city,
        'colours': {'primary': prim, 'secondary': sec}, 'badge': badge,
        'teams': [{'id': f'football/team/grc/{slug}', 'category': 'men', 'names': {'en': en}}],
        'source': {'verified': True, 'url': wurl, 'checked': CHECKED, 'basis': 'wikipedia',
                   'note': 'Name and city from the 2026-27 Super League Greece Wikipedia article; club colours follow the home kit as sourced. Badge initials are generic, built from the name.'}})
    lead = ('Colours from the Wikipedia kit infobox, so shades are approximate. ' if basis == WIKI
            else 'Kit described by Footy Headlines; hex values approximate the named colours. ')
    full = lead + note + (' Footy Headlines: ' + ' ; '.join(arts) if arts else '')
    url = ov.get('url') or (wurl if basis == WIKI else arts[0])
    dump(f'clubs/grc/{slug}/kits/2026-27.yaml', {'team': f'football/team/grc/{slug}', 'season': '2026-27', 'kits': kits,
        'source': {'verified': True, 'url': url, 'note': full, 'checked': CHECKED, 'basis': basis, 'gaps': sorted(set(['exact-shades'] + gaps))}})
print('wrote', len(C), 'clubs')
