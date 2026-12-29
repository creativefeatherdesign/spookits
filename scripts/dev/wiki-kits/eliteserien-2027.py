# Writes Eliteserien 2027 data (Norway plays a calendar-year season). No 2027 Eliteserien article exists yet, so the
# 16 clubs come from the 2026 Eliteserien article (14 stay up: Aalesund and Start relegated, HamKam won the play-off)
# plus the two promoted clubs in the 2026 Norwegian First Division infobox (Strømsgodset, Haugesund).
# Bodø/Glimt, Brann, Lillestrøm and Viking already exist (European league phases) and keep their files.
# No 2027 kits were released when this was checked, so each club shows its latest known kit, marked as not confirmed.
import os, sys, json, yaml, urllib.parse, re
def initials(name):  # any Unicode letter counts
    w = re.findall(r'[^\W\d_]+', name)
    return ''.join(x[0] for x in w).upper()[:3] if len(w) > 1 else name[:3].upper()
ROOT = sys.argv[1]; D = os.path.join(ROOT, 'data/football')
CHECKED = '2026-12-29'
W = 'https://en.wikipedia.org/wiki/'; FH = 'https://www.footyheadlines.com'
A = json.load(open(os.path.join(os.path.dirname(__file__), 'eliteserien-fh-articles.json')))
def S(c, **k): return {'colour': c, **k}
def kit(shirt, shorts, socks): return {'shirt': shirt, 'shorts': {'colour': shorts}, 'socks': {'colour': socks}}
same = lambda c: kit(S(c), c, c)
P = lambda c, p, k, **x: S(c, pattern=p, patternColour=k, **x)
WIKI, PRESS = 'wikipedia', 'press'
OLD = ['home-kit', 'away-kit', 'season-details']
NP = " Shirt pattern images not checked (Wikimedia rate limit), so any graphic is not drawn."
N27 = 'No 2027 kits released yet (checked 2026-12-29). '
SEASON = '2027'
# slug, Wikipedia title, en name, city, FH key, basis, kits, note, extra gaps[, {'badge': [primary, secondary], 'url': ...}]
C = [
 ('fredrikstad', 'Fredrikstad FK', 'Fredrikstad', 'Fredrikstad', None, WIKI,
  {'home': kit(S('#FFFFFF'), '#FF0000', '#FFFFFF'), 'away': same('#FF0000'), 'third': same('#000000')},
  N27 + 'Shown as in the infobox, whose patterns are from 2024: white with red shorts and white socks; all red away; all black third.' + NP, OLD, {'badge': ['#FF0000', '#FFFFFF']}),
 ('hamkam', 'Hamarkameratene', 'HamKam', 'Hamar', None, WIKI,
  {'home': kit(S('#FFFFFF'), '#00924F', '#FFFFFF'), 'away': kit(S('#009150'), '#FFFFFF', '#009150')},
  N27 + 'Shown as in the 2026 infobox, which uses generic Puma templates: white with green shorts and white socks; green away with white shorts.' + NP, OLD, {'badge': ['#009150', '#FFFFFF']}),
 ('kfum-oslo', 'KFUM-Kameratene Oslo', 'KFUM Oslo', 'Oslo', None, WIKI,
  {'home': kit(S('#FF0000', sleeves='#FFFFFF'), '#0000FF', '#FFFFFF'), 'away': same('#0000FF')},
  N27 + 'Shown as in the infobox, whose patterns are from 2017-19: red with white sleeves, blue shorts and white socks; all blue away.' + NP, OLD),
 ('kristiansund', 'Kristiansund BK', 'Kristiansund', 'Kristiansund', None, WIKI,
  {'home': same('#000060'), 'away': same('#FFFFFF'), 'third': kit(S('#880000', sleeves='#000060'), '#000060', '#880000')},
  N27 + 'Shown as in the infobox (home pattern from 2025): all navy home; all white away; dark red third with navy sleeves and shorts.' + NP, OLD, {'badge': ['#000060', '#FFFFFF']}),
 ('molde', 'Molde FK', 'Molde', 'Molde', None, WIKI,
  {'home': kit(S('#0000DD'), '#FFFFFF', '#FFFFFF'), 'away': kit(S('#FFFFFF'), '#87CEEB', '#87CEEB')},
  N27 + 'Shown as in the 2026 infobox: blue with white shorts and socks; white away with sky blue shorts and socks.' + NP, OLD),
 ('rosenborg', 'Rosenborg BK', 'Rosenborg', 'Trondheim', 'Rosenborg', PRESS,
  {'home': kit(S('#FFFFFF'), '#000000', '#FFFFFF'), 'away': same('#000000'),
   'third': kit(S('#FFB0C0', sleeves='#134A29'), '#134A29', '#134A29')},
  N27 + 'Shown with the 2026 kits (Footy Headlines): home a simple white and black design; away black with green graphic accents (not drawn); third bright pink with dark green sleeves and dark green shorts. Home and away shorts and socks, and third socks, from the 2026 infobox.', OLD, {'badge': ['#000000', '#FFFFFF']}),
 ('sandefjord', 'Sandefjord Fotball', 'Sandefjord', 'Sandefjord', None, WIKI,
  {'home': same('#0000FF'), 'away': same('#FFFFFF'), 'third': same('#000066')},
  N27 + 'Shown as in the infobox, which uses generic Macron templates from 2023-25: all blue home; all white away; all navy third.' + NP, OLD, {'badge': ['#0000FF', '#FFFFFF']}),
 ('sarpsborg-08', 'Sarpsborg 08 FF', 'Sarpsborg 08', 'Sarpsborg', None, WIKI,
  {'home': kit(S('#0000CC'), '#FFFFFF', '#FFFFFF'), 'away': kit(S('#AA0000'), '#AA0000', '#0E1CE1')},
  N27 + 'Shown as in the infobox, whose patterns are from 2023: blue with white shorts and socks; dark red away with dark red shorts and blue socks.' + NP, OLD),
 ('tromso', 'Tromsø IL', 'Tromsø', 'Tromsø', 'Tromsø IL', PRESS,
  {'home': kit(P('#FFFFFF', 'stripes', '#D50000'), '#FFFFFF', '#FFFFFF'), 'away': same('#1B2A5C')},
  N27 + 'Shown with the 26-27 European kits (Footy Headlines): home the classic red and white vertical stripes ("a hundred years in red and white stripes"); away dark navy with a gold map-of-Europe graphic (not drawn). Shorts and socks not given: home drawn white as in the older infobox, away drawn navy.', OLD + ['home-shorts-socks', 'away-shorts-socks'], {'badge': ['#D50000', '#FFFFFF']}),
 ('valerenga', 'Vålerenga Fotball', 'Vålerenga', 'Oslo', 'Valerenga', WIKI,
  {'home': kit(S('#0000DD'), '#FFFFFF', '#FF0000'), 'away': kit(S('#FFFFFF'), '#0000DD', '#0000DD'), 'third': same('#000000')},
  N27 + 'Shown as in the 2026 infobox: blue with white shorts and red socks; white away with blue shorts and socks. The 2026 third is black with royal blue and red accents (Footy Headlines); its shorts and socks are not given, drawn black.' + NP, OLD),
 ('stromsgodset', 'Strømsgodset Toppfotball', 'Strømsgodset', 'Drammen', None, WIKI,
  {'home': kit(S('#000060', sleeves='#FFFFFF'), '#000060', '#FFFFFF'), 'away': same('#FFFFFF')},
  N27 + 'Shown as in the infobox: navy with white sleeves, navy shorts and white socks (2026 pattern); all white away (2025 pattern).' + NP, OLD),
 ('haugesund', 'FK Haugesund', 'Haugesund', 'Haugesund', None, WIKI,
  {'home': same('#FFFFFF'), 'away': kit(S('#0000FF'), '#FFFFFF', '#0000FF')},
  N27 + 'Shown as in the infobox, whose patterns are from 2016-17: white home (shorts not given, drawn white); blue away with white shorts and blue socks.' + NP, OLD + ['home-shorts-socks'], {'badge': ['#0000FF', '#FFFFFF']}),
]
def dump(rel, obj):
    p = os.path.join(D, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f: yaml.safe_dump(obj, f, sort_keys=False, allow_unicode=True)
EXISTING = ['bodo-glimt', 'brann', 'lillestrom', 'viking']
for e in EXISTING: assert os.path.exists(os.path.join(D, f'clubs/nor/{e}.yaml')), e
dump('competitions/nor/eliteserien.yaml', {'id': 'football/competition/nor/eliteserien', 'sport': 'football', 'type': 'league', 'tier': 1, 'gender': 'men',
  'country': 'football/country/nor', 'names': {'en': 'Eliteserien'}, 'short': 'Eliteserien'})
dump('competitions/nor/eliteserien/2027.yaml', {'id': 'football/season/nor-eliteserien-2027', 'competition': 'football/competition/nor/eliteserien', 'season': SEASON,
  'teams': sorted([f'football/team/nor/{s}' for s in EXISTING] + [f'football/team/nor/{c[0]}' for c in C]),
  'source': {'verified': True, 'url': W + urllib.parse.quote('2026_Eliteserien'), 'checked': CHECKED, 'basis': 'wikipedia',
             'note': 'No 2027 Eliteserien article yet. 14 clubs stay up per the 2026 Eliteserien article (Aalesund and Start relegated; HamKam beat Kongsvinger 2-1 in the play-off); Strømsgodset and Haugesund promoted per the 2026 Norwegian First Division infobox: ' + W + '2026_Norwegian_First_Division. Dates not yet published. The official eliteserien.no list was not checked.'}})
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
    dump(f'clubs/nor/{slug}.yaml', {'id': f'football/club/nor/{slug}', 'country': 'football/country/nor', 'names': {'en': en}, 'short': en, 'city': city,
        'colours': {'primary': prim, 'secondary': sec}, 'badge': badge,
        'teams': [{'id': f'football/team/nor/{slug}', 'category': 'men', 'names': {'en': en}}],
        'source': {'verified': True, 'url': wurl, 'checked': CHECKED, 'basis': 'wikipedia',
                   'note': 'Name and city from the 2026 Eliteserien Wikipedia article (or the 2026 First Division article for promoted clubs); club colours follow the kits as sourced. Badge initials are generic, built from the name.'}})
    lead = ('Colours from the Wikipedia kit infobox, so shades are approximate. ' if basis == WIKI
            else 'Kit described by Footy Headlines; hex values approximate the named colours. ')
    full = lead + note + (' Footy Headlines: ' + ' ; '.join(arts) if arts else '')
    url = ov.get('url') or (wurl if basis == WIKI else arts[0])
    dump(f'clubs/nor/{slug}/kits/{SEASON}.yaml', {'team': f'football/team/nor/{slug}', 'season': SEASON, 'kits': kits,
        'source': {'verified': True, 'url': url, 'note': full, 'checked': CHECKED, 'basis': basis, 'gaps': sorted(set(['exact-shades'] + gaps + (['main-pattern'] if 'not checked' in note or 'could not be checked' in note else [])))}})
for e in EXISTING:  # the four European clubs: 2027 file mirrors their 2026-27 kits (worn in calendar 2026) until 2027 kits appear
    k = yaml.safe_load(open(os.path.join(D, f'clubs/nor/{e}/kits/2026-27.yaml')))
    src = k['source']
    dump(f'clubs/nor/{e}/kits/{SEASON}.yaml', {'team': k['team'], 'season': SEASON, 'kits': k['kits'],
        'source': {'verified': True, 'url': src['url'], 'note': N27 + 'Shown with the kits from the 2026-27 file (the 2026 kits). Earlier note: ' + src['note'],
                   'checked': CHECKED, 'basis': src['basis'], 'gaps': sorted(set(src.get('gaps', []) + OLD))}})
print('wrote', len(C), 'clubs')
