# Writes Danish Superliga 2026-27 data. Team list from the 2026-27 Danish Superliga Wikipedia article (12 clubs).
# AGF, Copenhagen, Midtjylland and Nordsjælland already exist (European league phases) and keep their files; this
# adds the other 8. Colours come from Footy Headlines text where it names them, else from the 2026-27 club or
# season-article infoboxes (base colours only where the pattern images were not checked).
import os, sys, json, yaml, urllib.parse, re
def initials(name):  # any Unicode letter counts
    w = re.findall(r'[^\W\d_]+', name)
    return ''.join(x[0] for x in w).upper()[:3] if len(w) > 1 else name[:3].upper()
ROOT = sys.argv[1]; D = os.path.join(ROOT, 'data/football')
CHECKED = '2026-12-23'
W = 'https://en.wikipedia.org/wiki/'; FH = 'https://www.footyheadlines.com'
A = json.load(open(os.path.join(os.path.dirname(__file__), 'danish-superliga-fh-articles.json')))
def S(c, **k): return {'colour': c, **k}
def kit(shirt, shorts, socks): return {'shirt': shirt, 'shorts': {'colour': shorts}, 'socks': {'colour': socks}}
same = lambda c: kit(S(c), c, c)
P = lambda c, p, k, **x: S(c, pattern=p, patternColour=k, **x)
WIKI, PRESS = 'wikipedia', 'press'
OLD = ['home-kit', 'away-kit', 'season-details']
NP = " Shirt pattern images not checked (Wikimedia rate limit), so any graphic is not drawn."
SB = 'https://en.wikipedia.org/wiki/' + urllib.parse.quote('2026–27_Brøndby_IF_season')
SV = 'https://en.wikipedia.org/wiki/' + urllib.parse.quote('2026–27_Viborg_FF_season')
# slug, Wikipedia title, en name, city, FH key, basis, kits, note, extra gaps[, {'badge': [primary, secondary], 'url': ...}]
C = [
 ('brondby', 'Brøndby IF', 'Brøndby', 'Brøndby', 'Brøndby', PRESS,
  {'home': kit(S('#FFCE00'), '#23387E', '#23387E'),
   'away': kit(S('#1B2A5C', collar='#FFCE00'), '#1B2A5C', '#1B2A5C')},
  'Home classic yellow with Hummel chevrons (not drawn); away navy with a yellow horizontal band across the chest (not drawn: no chest band in our pattern set), striped yellow and navy V-neck and cuffs, navy shorts and socks (Footy Headlines). Home navy shorts and socks from the 2026-27 Brøndby IF season article infobox: ' + SB + '. The retro and pre-match shirts are not match kits: left out.', []),
 ('ac-horsens', 'AC Horsens', 'AC Horsens', 'Horsens', 'AC Horsens', PRESS,
  {'home': kit(P('#FFEF00', 'stripes', '#000000'), '#FFEF00', '#FFEF00')},
  'Home vertical black and yellow stripes with thin white separators (white not drawn), a new take on the 2015-16 shirt (Footy Headlines). Shorts and socks not given, drawn yellow as in the older infobox. No 2026-27 away kit found.', ['home-shorts-socks', 'away-kit']),
 ('lyngby', 'Lyngby Boldklub', 'Lyngby', 'Kongens Lyngby', 'Lyngby Boldklub', PRESS,
  {'home': kit(S('#0000FF'), '#FFFFFF', '#0000FF'), 'third': same('#1B2A5C')},
  'Home in blue and white; third navy (Footy Headlines, no further detail). Home drawn blue with white shorts and blue socks as in the older infobox; the shirt image was not checked, so any pattern is not drawn. No 2026-27 away kit found.', ['home-shorts-socks', 'away-kit']),
 ('ob', 'Odense Boldklub', 'OB', 'Odense', 'Odense BK', PRESS,
  {'home': kit(P('#0057B8', 'stripes', '#FFFFFF', collar='#000000'), '#0057B8', '#FFFFFF')},
  'Home traditional blue and white vertical stripes, a tonal pattern in the blue stripes (not drawn), black collar and cuffs (Footy Headlines). Shorts and socks not given, drawn blue and white. No 2026-27 away kit found.', ['home-shorts-socks', 'away-kit'], {'badge': ['#0057B8', '#FFFFFF']}),
 ('randers', 'Randers FC', 'Randers', 'Randers', 'Randers', WIKI,
  {'home': same('#80BFFF'), 'away': same('#000060'), 'third': kit(S('#000060', sleeves='#FF6600'), '#000060', '#FF6600')},
  'Base colours from the 2026-27 infobox: all sky blue home, all navy away, navy third with orange sleeves and socks. Footy Headlines confirms the home kit (no colours named) and an orange and navy third.' + NP, []),
 ('silkeborg', 'Silkeborg IF', 'Silkeborg', 'Silkeborg', 'Silkeborg', WIKI,
  {'home': kit(S('#EF0000'), '#FFFFFF', '#EF0000'), 'away': kit(S('#FFFFFF'), '#0000DD', '#87CEEB')},
  'Base colours from the 2026-27 infobox: red with white shorts and red socks; white away with blue shorts and sky blue socks. Footy Headlines confirms both kits on the Adidas Tiro 26 template.' + NP, []),
 ('sonderjyske', 'Sønderjyske Fodbold', 'Sønderjyske', 'Haderslev', 'SønderjyskE', WIKI,
  {'home': kit(S('#A3D9F8'), '#FFFFFF', '#A3D9F8'), 'away': same('#000000'), 'third': same('#000000')},
  'No 2026-27 home or away description found. Shown as in the infobox, whose patterns are from 2020-21: sky blue with white shorts and sky blue socks; all black away. The 2026-27 third "Sort Sol" is all black with black shorts and a tonal starling graphic (not drawn) (Footy Headlines); its socks are not given, drawn black.', OLD),
 ('viborg', 'Viborg FF', 'Viborg', 'Viborg', 'Viborg FF', PRESS,
  {'home': kit(S('#006450'), '#FFFFFF', '#006450'),
   'away': kit(P('#FFFFFF', 'pinstripes', '#006450', collar='#006450'), '#006450', '#FFFFFF')},
  'Away white with thin green vertical pinstripes, a tonal geometric emboss (not drawn), green polo collar and cuffs (Footy Headlines). Home green with thin white side panels (not drawn), white shorts and green socks, and the away shorts and socks, from the 2026-27 Viborg FF season article infobox: ' + SV + '.', [], {'url': None}),
]
def dump(rel, obj):
    p = os.path.join(D, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f: yaml.safe_dump(obj, f, sort_keys=False, allow_unicode=True)
EXISTING = ['agf', 'copenhagen', 'midtjylland', 'nordsjaelland']
for e in EXISTING: assert os.path.exists(os.path.join(D, f'clubs/dnk/{e}.yaml')), e
dump('competitions/dnk/superliga.yaml', {'id': 'football/competition/dnk/superliga', 'sport': 'football', 'type': 'league', 'tier': 1, 'gender': 'men',
  'country': 'football/country/dnk', 'names': {'en': 'Danish Superliga'}, 'short': 'Superliga'})
dump('competitions/dnk/superliga/2026-27.yaml', {'id': 'football/season/dnk-superliga-2026-27', 'competition': 'football/competition/dnk/superliga', 'season': '2026-27',
  'start': '2026-07-24', 'end': '2027-05-30', 'teams': sorted([f'football/team/dnk/{s}' for s in EXISTING] + [f'football/team/dnk/{c[0]}' for c in C]),
  'source': {'verified': True, 'url': W + urllib.parse.quote('2026–27_Danish_Superliga'), 'checked': CHECKED, 'basis': 'wikipedia',
             'note': '12 clubs and dates from the 2026-27 Danish Superliga Wikipedia article (stadiums table). The official superliga.dk list was not checked.'}})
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
    dump(f'clubs/dnk/{slug}.yaml', {'id': f'football/club/dnk/{slug}', 'country': 'football/country/dnk', 'names': {'en': en}, 'short': en, 'city': city,
        'colours': {'primary': prim, 'secondary': sec}, 'badge': badge,
        'teams': [{'id': f'football/team/dnk/{slug}', 'category': 'men', 'names': {'en': en}}],
        'source': {'verified': True, 'url': wurl, 'checked': CHECKED, 'basis': 'wikipedia',
                   'note': 'Name and city from the 2026-27 Danish Superliga Wikipedia article; club colours follow the kits as sourced. Badge initials are generic, built from the name.'}})
    lead = ('Colours from the Wikipedia kit infobox, so shades are approximate. ' if basis == WIKI
            else 'Kit described by Footy Headlines; hex values approximate the named colours. ')
    full = lead + note + (' Footy Headlines: ' + ' ; '.join(arts) if arts else '')
    url = ov.get('url') or (wurl if basis == WIKI else arts[0])
    dump(f'clubs/dnk/{slug}/kits/2026-27.yaml', {'team': f'football/team/dnk/{slug}', 'season': '2026-27', 'kits': kits,
        'source': {'verified': True, 'url': url, 'note': full, 'checked': CHECKED, 'basis': basis, 'gaps': sorted(set(['exact-shades'] + gaps + (['main-pattern'] if 'not checked' in note or 'could not be checked' in note else [])))}})
print('wrote', len(C), 'clubs')
