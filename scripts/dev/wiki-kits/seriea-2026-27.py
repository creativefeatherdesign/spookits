# Writes Serie A 2026-27 data. Colours read from each club's Wikipedia kit infobox
# (base hex + pattern images composited and measured), checked against Footy Headlines text.
import os, sys, re, json, yaml, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from bl_meta import initials
ROOT = sys.argv[1]; D = os.path.join(ROOT, 'data/football')
CHECKED = '2026-12-04'
W = 'https://en.wikipedia.org/wiki/'; FH = 'https://www.footyheadlines.com'
A = json.load(open(os.path.join(os.path.dirname(__file__), 'seriea-fh-articles.json')))
def S(c, **k): return {'colour': c, **k}
def kit(shirt, shorts, socks): return {'shirt': shirt, 'shorts': {'colour': shorts}, 'socks': {'colour': socks}}
same = lambda c: kit(S(c), c, c)
P = lambda c, p, k: S(c, pattern=p, patternColour=k)
# slug, Wikipedia title, en name, city (season article's table), FH key, kits, note, extra gaps
C = [
 ('atalanta', 'Atalanta BC', 'Atalanta', 'Bergamo', 'Atalanta',
  {'home': kit(P('#000000', 'stripes', '#0060F0'), '#000000', '#000000'), 'away': same('#FFFFFF'), 'third': same('#E2CAB0')},
  'Home black and blue stripes. Away white with a geometric chest-and-sleeve band (not drawn), white shorts and socks. Third beige ("Toasted Sesame") read from the infobox image; the infobox lists orange shorts and socks, which Footy Headlines does not mention, so beige is used throughout.', ['home-shorts-socks']),
 ('bologna', 'Bologna FC 1909', 'Bologna', 'Bologna', 'Bologna',
  {'home': kit(P('#04043D', 'stripes', '#D60000'), '#FFFFFF', '#04043D'), 'away': kit(S('#FFFFFF'), '#00003C', '#FFFFFF'), 'third': same('#EDC679')},
  'Home red and blue vertical stripes. Away white with navy and red accents. Third gold with dark blue collar and cuffs.', ['home-shorts-socks', 'away-shorts-socks']),
 ('cagliari', 'Cagliari Calcio', 'Cagliari', 'Cagliari', 'Cagliari',
  {'home': kit(P('#AE0C21', 'halves', '#022249'), '#022249', '#022249'), 'away': same('#FFFFFF')},
  'Home red and blue halves, navy shorts and socks. Away white with red and navy accents. Third (sand with black sleeves) left out: the infobox still shows the 2025-26 third kit.', ['away-shorts-socks']),
 ('como', 'Como 1907', 'Como', 'Como', 'Como',
  {'home': kit(S('#215AAE'), '#FFFFFF', '#215AAE'), 'away': same('#FFFFFF'), 'third': same('#000000')},
  'Home blue with tonal pinstripes (not drawn), white shorts. Away white with dark blue details; the infobox gives no away shorts or socks, so white is assumed. Third black with dark grey wave bands (not drawn), black socks.', ['home-shorts-socks', 'away-shorts-socks']),
 ('fiorentina', 'ACF Fiorentina', 'Fiorentina', 'Florence', 'Fiorentina',
  {'home': same('#552A79'), 'away': same('#FFFFFF'), 'third': same('#0000DF')},
  'Centenary home in deep viola purple. Away white with purple collar, cuffs and side panels. Third royal blue with blue shorts and socks.', ['home-shorts-socks', 'away-shorts-socks']),
 ('frosinone', 'Frosinone Calcio', 'Frosinone', 'Frosinone', 'Frosinone',
  {'home': same('#F0D15F'), 'away': same('#FEFEF3'), 'third': same('#000000')},
  'Home yellow with blue accents. Away off-white with navy and yellow trim. Third black (infobox).', ['home-shorts-socks', 'away-shorts-socks']),
 ('genoa', 'Genoa CFC', 'Genoa', 'Genoa', 'Genoa',
  {'home': kit(P('#AE1919', 'halves', '#00263E'), '#000040', '#000040'), 'away': same('#F2E8DC'),
   'third': kit(P('#00263E', 'hoops', '#AE1919'), '#00263E', '#00263E')},
  'Home red and navy halves. Away all-white (off-white in the infobox image) with a red/navy split collar; away shorts and socks not stated, matched to the shirt. Third red and navy hoops with navy shorts and socks (Footy Headlines; the infobox still shows the 2025-26 third kit, so the red and navy shades are taken from the home kit).', ['away-shorts-socks']),
 ('inter-milan', 'Inter Milan', 'Inter Milan', 'Milan', 'Inter Milan',
  {'home': kit(P('#000000', 'stripes', '#0030F2'), '#000000', '#000000'), 'away': same('#FFFFFF'), 'third': kit(S('#737B85'), '#000000', '#000000')},
  'Home black and blue stripes (black stripes thicker; drawn evenly). Away white with faint light blue pinstripes (infobox only, not drawn). Third iron grey with a black horizontal band (not drawn), black shorts and socks.', ['home-shorts-socks', 'away-shorts-socks']),
 ('juventus', 'Juventus FC', 'Juventus', 'Turin', 'Juventus',
  {'home': kit(P('#FFFFFF', 'stripes', '#000000'), '#FFFFFF', '#FFFFFF'), 'away': kit(S('#FFA8C6'), '#000000', '#FFA8C6'), 'third': same('#000000')},
  'Home black and white stripes, white shorts and socks. Away pink (infobox). Third black with gold and grey details and a flame design (not drawn), black shorts and socks.', ['away-shorts-socks']),
 ('lazio', 'SS Lazio', 'Lazio', 'Rome', 'Lazio',
  {'home': kit(S('#91C0FF'), '#FFFFFF', '#FFFFFF'), 'away': kit(S('#FFFFFF'), '#242D4E', '#FFFFFF'), 'third': same('#242D4E')},
  'Home sky blue with a polo collar. Away white with diagonal light blue and navy pinstripes (not drawn). Third navy (infobox).', ['home-shorts-socks', 'away-shorts-socks']),
 ('lecce', 'US Lecce', 'Lecce', 'Lecce', 'Lecce',
  {'home': kit(P('#FFFF00', 'stripes', '#FF0000'), '#000055', '#000055'), 'away': same('#FFFFFF'), 'third': same('#000055')},
  'Home red and yellow vertical stripes with navy collar. Away white with a yellow and red chest stripe (not drawn). Third deep navy with a wavy graphic (not drawn).', ['home-shorts-socks', 'away-shorts-socks']),
 ('ac-milan', 'AC Milan', 'AC Milan', 'Milan', 'Milan',
  {'home': kit(P('#FF0000', 'stripes', '#000000'), '#000000', '#000000'), 'away': same('#FFFFFF'), 'third': same('#3B3A3F')},
  'Home thick red and black stripes with black shorts and socks (Footy Headlines; the infobox lists white shorts). Away white with white shorts and socks. Third charcoal grey with charcoal shorts and socks.', []),
 ('monza', 'AC Monza', 'Monza', 'Monza', 'Monza',
  {'home': kit(S('#FF0000', collar='#FFFFFF'), '#FF0000', '#FF0000'), 'away': kit(S('#F1F1F1', collar='#FF0000'), '#F1F1F1', '#F1F1F1'), 'third': same('#000000')},
  'First Nike kits. Home plain red with white accents and a distinctive collar (Footy Headlines); no side stripe, unlike the older Lotto kits. Away primarily white with red detailing and a subtle wavy, dotted pattern (not drawn). Collar colours, shorts and socks from the infobox. Third black with a red vertical stripe on one side (not drawn).', ['home-shorts-socks', 'away-shorts-socks']),
 ('napoli', 'SSC Napoli', 'Napoli', 'Naples', 'Napoli',
  {'home': kit(S('#5F8EE6'), '#FFFFFF', '#5F8EE6'), 'away': kit(P('#FFFFFF', 'pinstripes', '#0297DE'), '#FFFFFF', '#FFFFFF')},
  'Centenary home in sky blue with a polo collar. Away white with blue vertical pinstripes. Third left out: the infobox shows a red shirt, while Footy Headlines describes a dark navy European third kit.', ['home-shorts-socks', 'away-shorts-socks']),
 ('parma', 'Parma Calcio 1913', 'Parma', 'Parma', 'Parma',
  {'home': kit(S('#FFFFFF'), '#000000', '#000000'), 'away': kit(P('#FFD900', 'hoops', '#0063B0'), '#FFCF00', '#FFCF00'), 'third': same('#000000')},
  'Home warm white with the black cross (not drawn; no cross pattern yet). Away yellow with thick blue horizontal stripes, yellow shorts and socks. Third black with pink details.', ['home-shorts-socks']),
 ('roma', 'AS Roma', 'Roma', 'Rome', 'Roma',
  {'home': kit(S('#980729', sleeves='#681F30'), '#681F30', '#980729'), 'away': same('#ECE3DA'), 'third': kit(S('#45464A'), '#000000', '#000000')},
  'Home two tones of red (deeper on the shoulders) with burgundy shorts and socks. Away ecru with a red and yellow chest band (not drawn), off-white shorts and socks. Third predominantly black (dark grey in the infobox) with black shorts and socks.', []),
 ('sassuolo', 'US Sassuolo Calcio', 'Sassuolo', 'Reggio Emilia', 'Sassuolo',
  {'home': kit(P('#00963E', 'stripes', '#000000'), '#000000', '#000000'), 'away': same('#FFFFFF'), 'third': kit(P('#0044FF', 'pinstripes', '#FFFFFF'), '#0044FF', '#0044FF')},
  'Home black and green stripes. Away white with a light grey floral pattern (not drawn); no away colours in the infobox, so white shorts and socks are assumed. Third electro royal blue with thin white pinstripes. City is the stadium location in the season article.', ['home-shorts-socks', 'away-shorts-socks']),
 ('torino', 'Torino FC', 'Torino', 'Turin', 'Torino',
  {'home': kit(S('#6A222A'), '#FFFFFF', '#000000'), 'away': kit(P('#FFFFFF', 'sash', '#971721'), '#65001B', '#FFFFFF'), 'third': same('#323D4E')},
  'Home maroon with white shorts and black socks. Away white with a maroon-red diagonal sash, read from the infobox image (the sash runs the other way on the real shirt); away socks not in the infobox. Third dark blue (Footy Headlines) shown in the infobox shade.', ['away-shorts-socks']),
 ('udinese', 'Udinese Calcio', 'Udinese', 'Udine', 'Udinese',
  {'home': kit(P('#FFFFFF', 'stripes', '#000000'), '#000000', '#000000'), 'away': same('#000066'), 'third': same('#E5E7DA')},
  'Home white and black stripes with golden trim. Away navy with a geometric pattern (not drawn). Third off-white cream with black curved side panels (not drawn).', ['home-shorts-socks', 'away-shorts-socks']),
 ('venezia', 'Venezia FC', 'Venezia', 'Venice', 'Venezia',
  {'home': same('#000000'), 'away': same('#ECE3DA')},
  'Home black with a split green and orange chest band (not drawn). Away off-white and cream with orange and green sleeve gradients (not drawn). Third left out: Footy Headlines describes deep red with red shorts and socks, but the infobox shows plain black.', ['home-shorts-socks', 'away-shorts-socks']),
]
def dump(rel, obj):
    p = os.path.join(D, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f: yaml.safe_dump(obj, f, sort_keys=False, allow_unicode=True)
dump('countries/ita.yaml', {'id': 'football/country/ita', 'iso': 'it', 'names': {'en': 'Italy'}, 'continent': 'europe', 'confederation': 'football/confederation/uefa'})
dump('competitions/ita/serie-a.yaml', {'id': 'football/competition/ita/serie-a', 'sport': 'football', 'type': 'league', 'tier': 1, 'gender': 'men',
  'country': 'football/country/ita', 'names': {'en': 'Serie A', 'it': 'Serie A'}, 'short': 'Serie A'})
dump('competitions/ita/serie-a/2026-27.yaml', {'id': 'football/season/ita-serie-a-2026-27', 'competition': 'football/competition/ita/serie-a', 'season': '2026-27',
  'start': '2026-08-22', 'end': '2027-05-30', 'teams': [f'football/team/ita/{c[0]}' for c in C],
  'source': {'verified': True, 'url': W + urllib.parse.quote('2026–27_Serie_A'), 'checked': CHECKED, 'basis': 'wikipedia',
             'note': '20 clubs and dates from the 2026-27 Serie A Wikipedia article. legaseriea.it served a bot check, so the official list was not checked.'}})
WHITE = ('#FFFFFF', '#F1F1F1', '#FEFEF3')
for slug, wt, en, city, fhk, kits, note, gaps in C:
    h = kits['home']['shirt']; prim = h['colour']; pat = h.get('pattern')
    if pat in ('stripes', 'halves'):
        sec = h['patternColour']
        if prim in WHITE: prim, sec = sec, prim
        badge = {'shape': 'shield-a', 'pattern': pat, 'colours': [prim, sec]}
    else:
        sec = h.get('sleeves') or h.get('patternColour') or kits['home']['shorts']['colour']
        if sec == prim: sec = kits['away']['shirt']['colour']
        if prim in WHITE: prim, sec = sec, prim
        badge = {'shape': 'shield-a', 'pattern': 'solid', 'colours': [prim]}
    badge['initials'] = initials(en)
    wurl = W + urllib.parse.quote(wt.replace(' ', '_'))
    dump(f'clubs/ita/{slug}.yaml', {'id': f'football/club/ita/{slug}', 'country': 'football/country/ita', 'names': {'en': en}, 'short': en, 'city': city,
        'colours': {'primary': prim, 'secondary': sec}, 'badge': badge,
        'teams': [{'id': f'football/team/ita/{slug}', 'category': 'men', 'names': {'en': en}}],
        'source': {'verified': True, 'url': wurl, 'checked': CHECKED, 'basis': 'wikipedia',
                   'note': 'Name and city from the 2026-27 Serie A Wikipedia article; club colours follow the sourced 2026-27 home kit. Badge initials are generic, built from the name.'}})
    arts = [FH + a for a in A.get(fhk, [])]
    full = 'Colours from the Wikipedia kit infobox (base hex and pattern images, measured), so shades are approximate. ' + note + (' Footy Headlines: ' + ' ; '.join(arts) if arts else '')
    dump(f'clubs/ita/{slug}/kits/2026-27.yaml', {'team': f'football/team/ita/{slug}', 'season': '2026-27', 'kits': kits,
        'source': {'verified': True, 'url': wurl, 'note': full, 'checked': CHECKED, 'basis': 'wikipedia', 'gaps': sorted(set(['exact-shades'] + gaps))}})
print('wrote', len(C), 'clubs')
