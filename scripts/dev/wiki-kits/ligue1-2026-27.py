# Writes Ligue 1 2026-27 data. Colours read from each club's Wikipedia kit infobox
# (base hex + pattern images composited and measured), checked against Footy Headlines text.
import os, sys, json, yaml, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from bl_meta import initials
ROOT = sys.argv[1]; D = os.path.join(ROOT, 'data/football')
CHECKED = '2026-12-15'
W = 'https://en.wikipedia.org/wiki/'; FH = 'https://www.footyheadlines.com'
A = json.load(open(os.path.join(os.path.dirname(__file__), 'ligue1-fh-articles.json')))
def S(c, **k): return {'colour': c, **k}
def kit(shirt, shorts, socks): return {'shirt': shirt, 'shorts': {'colour': shorts}, 'socks': {'colour': socks}}
same = lambda c: kit(S(c), c, c)
P = lambda c, p, k, **x: S(c, pattern=p, patternColour=k, **x)
# slug, Wikipedia title, en name, country, city (season article's table), FH key, kits, note, extra gaps
C = [
 ('angers', 'Angers SCO', 'Angers', 'fra', 'Angers', 'Angers',
  {'home': kit(P('#FFFFFF', 'stripes', '#000000'), '#000000', '#000000'), 'away': same('#FFFFFF')},
  'Home black and white stripes with gold details. Away white with silver details, white shorts and socks. Third (royal blue with a red chevron) left out: the infobox gives no colours.', ['home-shorts-socks']),
 ('auxerre', 'AJ Auxerre', 'Auxerre', 'fra', 'Auxerre', 'Auxerre',
  {'home': same('#FFFFFF'), 'away': same('#000000'), 'third': same('#0000FF')},
  'Home white with blue trim (infobox image). Away black with a blue and white chest band and tonal hoops (not drawn), black shorts and socks. Third blue with a broad central navy stripe (not drawn), blue shorts and socks.', ['home-shorts-socks']),
 ('brest', 'Stade Brestois 29', 'Brest', 'fra', 'Brest', 'Brest',
  {'home': same('#E00000'), 'away': kit(S('#FFFFFF'), '#00003A', '#FFFFFF'), 'third': same('#000055')},
  'Home red in two shades with a white collar. Away white (shorts and socks from the infobox). Third dark navy with yellow accents, dark navy shorts and socks.', ['home-shorts-socks']),
 ('le-havre', 'Le Havre AC', 'Le Havre', 'fra', 'Le Havre', 'Le Havre',
  {'home': kit(S('#8ED6F9', sleeves='#0D2142'), '#0D2142', '#0D2142'), 'away': same('#F0F7EF'), 'third': kit(P('#2E2427', 'pinstripes', '#8ED6F9'), '#2E2427', '#2E2427')},
  'Home sky blue fading to navy (gradient not drawn) with navy sleeves, shorts and socks. Away very light sky blue with navy details. Third deep brown with sky blue pinstripes, brown shorts and socks.', ['home-shorts-socks', 'away-shorts-socks']),
 ('le-mans', 'Le Mans FC', 'Le Mans', 'fra', 'Le Mans', 'Le Mans',
  {'home': kit(P('#FF0000', 'stripes', '#FFFF00'), '#FF0000', '#FF0000'), 'away': same('#FFFF00'), 'third': kit(P('#00534D', 'checks', '#FFFFFF'), '#00514B', '#00514B')},
  'Home red and yellow vertical stripes with a beige centre stripe (drawn red and yellow). Away yellow with a red chest band (not drawn). Third green and white checks.', ['home-shorts-socks', 'away-shorts-socks']),
 ('lens', 'RC Lens', 'Lens', 'fra', 'Lens', 'Lens',
  {'home': kit(S('#FFF000'), '#FF0000', '#FF0000'), 'away': same('#000000'),
   'third': kit(P('#FFFFFF', 'sash', '#FF0000', patternColour2='#FFF000'), '#FFFFFF', '#FFFFFF')},
  'Home yellow with embossed pinstripes (not drawn), red shorts and socks. Away black with a tonal pattern and green details; the infobox lists black shorts and socks. Third white with a red and yellow diagonal sash, white shorts and socks.', []),
 ('lille', 'Lille OSC', 'Lille', 'fra', "Villeneuve-d'Ascq", 'Lille',
  {'home': kit(S('#FF0000'), '#221F64', '#221F64'), 'away': same('#FFFFFF'), 'third': same('#24216A')},
  'Home red with a navy and white chest band (not drawn), navy shorts and socks. Away white with a blue polo collar. Third midnight blue with red fleur-de-lys details (not drawn), navy shorts and socks.', ['away-shorts-socks']),
 ('lorient', 'FC Lorient', 'Lorient', 'fra', 'Lorient', 'Lorient',
  {'home': kit(S('#FF6408'), '#FFFFFF', '#FFFFFF'), 'away': same('#FFFAE4'), 'third': kit(S('#0000CC', sleeves='#000033'), '#000033', '#000033')},
  'Home orange with a triangular pattern (not drawn); white shorts and socks from the infobox. Away cream with a tonal pattern. Third blue with navy sleeves, navy shorts and socks.', ['home-shorts-socks', 'away-shorts-socks']),
 ('lyon', 'Olympique Lyonnais', 'Lyon', 'fra', 'Décines-Charpieu', 'Lyon',
  {'home': kit(S('#FFFFFF', sleeves='#0000FF'), '#0000FF', '#FFFFFF'), 'away': kit(S('#F45764'), '#8C2B4C', '#F35764'), 'third': same('#101010')},
  'Home white with blue raglan sleeves and a central red and blue stripe (not drawn), blue shorts and white socks. Away red with tonal stripes (not drawn). Third black with multicolour wavy shoulder stripes.', ['away-shorts-socks']),
 ('marseille', 'Olympique de Marseille', 'Marseille', 'fra', 'Marseille', 'Marseille',
  {'home': same('#FFFFFF'), 'away': same('#2C2C3E'), 'third': same('#AEBBED')},
  'Home white with navy and gold details. Away deep ocean blue with a sea-map pattern (not drawn; from a leak article, matching the infobox). Third lavender with midnight blue details.', ['home-shorts-socks', 'away-shorts-socks']),
 ('monaco', 'AS Monaco FC', 'Monaco', 'mco', 'Monaco', 'Monaco',
  {'home': kit(S('#FF0000', sleeves='#FFFFFF'), '#FE0000', '#FE0000'), 'away': same('#542D34'), 'third': kit(P('#C2EFE5', 'pinstripes', '#FFFFFF'), '#C2EFE5', '#C2EFE5')},
  'Home red upper half and white lower half split on a diagonal (not drawn yet: shown red with white sleeves), red shorts and socks. Away grape brown with brown shorts and socks. Third mint with wavy white vertical stripes (drawn as pinstripes); third socks not in the infobox, matched to the shirt.', []),
 ('nice', 'OGC Nice', 'Nice', 'fra', 'Nice', 'Nice',
  {'home': kit(P('#000000', 'stripes', '#FF0000'), '#000000', '#000000'), 'away': same('#FFFFFF')},
  'Home red and black stripes. Away white. Third (metallic gold) left out: the infobox gives no colours.', ['home-shorts-socks', 'away-shorts-socks']),
 ('paris-fc', 'Paris FC', 'Paris FC', 'fra', 'Paris', 'Paris FC',
  {'home': same('#000060'), 'away': same('#87CEEB'), 'third': same('#F1DAC8')},
  'Home navy with sky blue details. Away light blue with navy collar and cuffs, sky blue shorts and socks (Footy Headlines; the infobox lists navy socks). Third light cream with dark blue and red accents; third shorts and socks not stated, matched to the shirt.', ['home-shorts-socks']),
 ('paris-saint-germain', 'Paris Saint-Germain FC', 'Paris Saint-Germain', 'fra', 'Paris', 'PSG',
  {'home': same('#0000CC'), 'away': same('#FFFFFF'), 'third': same('#111111')},
  'Home royal blue with a wide red and white central (Hechter) stripe, not drawn yet; blue shorts and socks. Away white with a red-to-navy gradient central band (not drawn). Third black with a multicolour central stripe (not drawn).', ['away-shorts-socks']),
 ('rennes', 'Stade Rennais FC', 'Rennes', 'fra', 'Rennes', 'Rennes',
  {'home': kit(S('#FF0000'), '#000000', '#000000'), 'away': same('#FFFFFF'), 'third': kit(S('#FFA8C8'), '#000000', '#FFA8C8')},
  'Home red with black collar and cuffs. Away white with a large painted black cross (not drawn). Third pastel pink with black shorts and pink socks.', ['home-shorts-socks', 'away-shorts-socks']),
 ('strasbourg', 'RC Strasbourg Alsace', 'Strasbourg', 'fra', 'Strasbourg', 'Strasbourg',
  {'home': kit(S('#0000FF'), '#FFFFFF', '#0000DD'), 'away': same('#FAF7F0'), 'third': kit(P('#000000', 'stripes', '#000088'), '#000000', '#000000')},
  'Home royal blue with a darker blue chest block (not drawn). Away off-white with light and royal blue diamond bands (not drawn). Third navy and black vertical stripes; black socks from the infobox, shorts matched.', ['home-shorts-socks', 'away-shorts-socks']),
 ('toulouse', 'Toulouse FC', 'Toulouse', 'fra', 'Toulouse', 'Toulouse',
  {'home': kit(P('#3C0082', 'pinstripes', '#FFFFFF'), '#3C0082', '#3C0082'), 'away': kit(P('#FFFFFF', 'pinstripes', '#FF848F'), '#FFFFFF', '#FFFFFF')},
  'Home purple with thin vertical stripes (read from the infobox image as pinstripes). Away white with thin pink pinstripes and a pink and purple graphic on the lower torso (not drawn), white shorts and socks. Third not in the infobox and not described: left out.', ['home-shorts-socks']),
 ('troyes', 'ES Troyes AC', 'Troyes', 'fra', 'Troyes', 'Troyes',
  {'home': same('#0000FF'), 'away': same('#FCEDDE'), 'third': kit(S('#01C59D'), '#01C59D', '#006D50')},
  'Home blue with a tonal half-timbered pattern. Away cream ("Cat Alley" sunset tones); away shorts not in the infobox, matched to the shirt. Third water green with a ripple pattern (not drawn), dark green socks; shorts not stated.', ['home-shorts-socks', 'away-shorts-socks']),
]
def dump(rel, obj):
    p = os.path.join(D, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f: yaml.safe_dump(obj, f, sort_keys=False, allow_unicode=True)
dump('countries/fra.yaml', {'id': 'football/country/fra', 'iso': 'fr', 'names': {'en': 'France'}, 'continent': 'europe', 'confederation': 'football/confederation/uefa'})
dump('countries/mco.yaml', {'id': 'football/country/mco', 'iso': 'mc', 'names': {'en': 'Monaco'}, 'continent': 'europe'})
dump('competitions/fra/ligue-1.yaml', {'id': 'football/competition/fra/ligue-1', 'sport': 'football', 'type': 'league', 'tier': 1, 'gender': 'men',
  'country': 'football/country/fra', 'names': {'en': 'Ligue 1', 'fr': 'Ligue 1'}, 'short': 'Ligue 1'})
dump('competitions/fra/ligue-1/2026-27.yaml', {'id': 'football/season/fra-ligue-1-2026-27', 'competition': 'football/competition/fra/ligue-1', 'season': '2026-27',
  'start': '2026-08-21', 'end': '2027-05-29', 'teams': [f'football/team/{c[3]}/{c[0]}' for c in C],
  'source': {'verified': True, 'url': W + urllib.parse.quote('2026–27_Ligue_1'), 'checked': CHECKED, 'basis': 'wikipedia',
             'note': '18 clubs and dates from the 2026-27 Ligue 1 Wikipedia article. ligue1.com loads its club list with JavaScript, so the official list was not checked.'}})
WHITE = ('#FFFFFF',)
for slug, wt, en, cc, city, fhk, kits, note, gaps in C:
    h = kits['home']['shirt']; prim = h['colour']; pat = h.get('pattern')
    if pat == 'stripes':
        sec = h['patternColour']
        if prim in WHITE: prim, sec = sec, prim
        badge = {'shape': 'shield-a', 'pattern': 'stripes', 'colours': [prim, sec]}
    else:
        sec = h.get('sleeves') or h.get('patternColour') or kits['home']['shorts']['colour']
        if sec == prim: sec = kits['away']['shirt']['colour']
        if prim in WHITE: prim, sec = sec, prim
        badge = {'shape': 'shield-a', 'pattern': 'solid', 'colours': [prim]}
    badge['initials'] = initials(en)
    wurl = W + urllib.parse.quote(wt.replace(' ', '_'))
    dump(f'clubs/{cc}/{slug}.yaml', {'id': f'football/club/{cc}/{slug}', 'country': f'football/country/{cc}', 'names': {'en': en}, 'short': en, 'city': city,
        'colours': {'primary': prim, 'secondary': sec}, 'badge': badge,
        'teams': [{'id': f'football/team/{cc}/{slug}', 'category': 'men', 'names': {'en': en}}],
        'source': {'verified': True, 'url': wurl, 'checked': CHECKED, 'basis': 'wikipedia',
                   'note': 'Name and city from the 2026-27 Ligue 1 Wikipedia article; club colours follow the sourced 2026-27 home kit. Badge initials are generic, built from the name.'}})
    arts = [FH + a for a in A.get(fhk, [])]
    full = 'Colours from the Wikipedia kit infobox (base hex and pattern images, measured), so shades are approximate. ' + note + (' Footy Headlines: ' + ' ; '.join(arts) if arts else '')
    dump(f'clubs/{cc}/{slug}/kits/2026-27.yaml', {'team': f'football/team/{cc}/{slug}', 'season': '2026-27', 'kits': kits,
        'source': {'verified': True, 'url': wurl, 'note': full, 'checked': CHECKED, 'basis': 'wikipedia', 'gaps': sorted(set(['exact-shades'] + gaps))}})
print('wrote', len(C), 'clubs')
