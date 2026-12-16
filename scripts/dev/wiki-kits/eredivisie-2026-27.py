# Writes Eredivisie 2026-27 data. Team list from the 2026-27 Eredivisie Wikipedia article (18 clubs).
# Ajax, AZ, Feyenoord, NEC, PSV and Twente already exist (European league phases) and keep their files;
# this adds the other 12. Kits from Footy Headlines text (basis press) or the Wikipedia infobox where it
# shows 2026-27 pattern files (basis wikipedia, base hex values; pattern images not measured).
# Where neither describes the 2026-27 home kit, the club colours from an older infobox are shown
# with home-kit and season-details gaps.
import os, sys, json, yaml, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from bl_meta import initials
ROOT = sys.argv[1]; D = os.path.join(ROOT, 'data/football')
CHECKED = '2026-12-16'
W = 'https://en.wikipedia.org/wiki/'; FH = 'https://www.footyheadlines.com'
A = json.load(open(os.path.join(os.path.dirname(__file__), 'eredivisie-fh-articles.json')))
def S(c, **k): return {'colour': c, **k}
def kit(shirt, shorts, socks): return {'shirt': shirt, 'shorts': {'colour': shorts}, 'socks': {'colour': socks}}
same = lambda c: kit(S(c), c, c)
P = lambda c, p, k, **x: S(c, pattern=p, patternColour=k, **x)
WIKI, PRESS = 'wikipedia', 'press'
# slug, Wikipedia title, en name, city, FH key, basis, kits, note, extra gaps[, {'badge': [primary, secondary]}]
C = [
 ('ado-den-haag', 'ADO Den Haag', 'ADO Den Haag', 'The Hague', 'ADO Den Haag', WIKI,
  {'home': kit(S('#FFFF00'), '#FFDD00', '#FFDD00'),
   'away': kit(P('#000000', 'pinstripes', '#C9A227', collar='#C9A227'), '#000000', '#000000')},
  'Home in the traditional yellow and green with matching shorts and socks (Footy Headlines); base colours from the 2026-27 infobox, green details not drawn. Away black with fine gold pinstripes, gold collar and cuffs with red and green trim, black shorts and socks (Footy Headlines). Third left out: the infobox still shows 2025-26.', []),
 ('cambuur', 'SC Cambuur', 'Cambuur', 'Leeuwarden', 'Cambuur', WIKI,
  {'home': kit(S('#FFEE00', sleeves='#0000FF'), '#0000FF', '#FFEE00'),
   'away': kit(S('#888888', sleeves='#000000'), '#000000', '#888888')},
  'Home yellow body with royal blue sleeves (Footy Headlines); blue shorts and yellow socks from the 2026-27 infobox. Away street-art graffiti design in anthracite, black and yellow (graffiti not drawn); grey body, black sleeves and shorts from the 2026-27 infobox.', []),
 ('excelsior', 'Excelsior Rotterdam', 'Excelsior', 'Rotterdam', 'Excelsior Rotterdam', PRESS,
  {'home': kit(S('#000000'), '#FF0000', '#FF0000'),
   'away': same('#E8DCB5') | {'shirt': S('#E8DCB5', collar='#000000')}},
  'Home in the traditional black and red (Footy Headlines gives no layout); drawn from the 2023-24 infobox: black shirt, red shorts and socks. Away champagne with a subtle star pattern (not drawn) and black and red collar and cuffs; shorts and socks not stated, matched to the shirt.', ['home-kit', 'away-shorts-socks']),
 ('fortuna-sittard', 'Fortuna Sittard', 'Fortuna Sittard', 'Sittard', 'Fortuna Sittard', PRESS,
  {'home': kit(S('#FFFF00'), '#008000', '#FFFF00'),
   'away': kit(S('#7A1F2B', collar='#FFFFFF'), '#7A1F2B', '#7A1F2B')},
  'No 2026-27 home description found (no Footy Headlines article; the English infobox is empty). Home shown in club colours from the German Wikipedia infobox (yellow shirt and socks, green shorts; season not stated: https://de.wikipedia.org/wiki/Fortuna_Sittard). Away maroon with a subtle pattern and white collar and cuffs (Footy Headlines); shorts and socks not stated, matched to the shirt. Cup and Oktoberfest specials left out.', ['home-kit', 'season-details', 'away-shorts-socks']),
 ('go-ahead-eagles', 'Go Ahead Eagles', 'Go Ahead Eagles', 'Deventer', 'Go Ahead Eagles', PRESS,
  {'home': kit(S('#FF0000'), '#FFFFFF', '#000000'),
   'third': kit(P('#F4F1E6', 'pinstripes', '#1F4D2B'), '#F4F1E6', '#F4F1E6')},
  'The 2026-27 home and away article gives no colours, and the infobox still shows 2025-26. Home shown in the base colours of that older infobox (red shirt, white shorts, black socks; its pattern not drawn). Away left out. Third off-white with fine forest green pinstripes and a cog ship illustration (not drawn), off-white shorts (Footy Headlines; socks drawn off-white).', ['home-kit', 'season-details', 'away-kit']),
 ('groningen', 'FC Groningen', 'Groningen', 'Groningen', 'Groningen', PRESS,
  {'home': kit(P('#FFFFFF', 'stripes', '#00843D'), '#FFFFFF', '#FFFFFF'),
   'away': kit(S('#5B2A86', collar='#00843D'), '#5B2A86', '#5B2A86'),
   'third': kit(S('#1E4D2B', collar='#C9A227'), '#1E4D2B', '#1E4D2B')},
  'Home green and white with long green stripes (Footy Headlines); shorts and socks not stated, drawn white. Away purple with green and white trim; shorts and socks not stated, matched to the shirt. Third deep forest green with gold trim, matching dark green shorts and socks.', ['home-shorts-socks', 'away-shorts-socks']),
 ('heerenveen', 'SC Heerenveen', 'Heerenveen', 'Heerenveen', 'Heerenveen', WIKI,
  {'home': kit(P('#FFFFFF', 'stripes', '#0055A4'), '#FFFFFF', '#FFFFFF'),
   'away': kit(S('#8B1527'), '#FAE8C6', '#FAE8C6')},
  'Home blue and white vertical stripes with red Frisian water-lily leaves (not drawn) on the white stripes (Footy Headlines); white shorts from the 2026-27 infobox, socks not confirmed (drawn white). Away from the 2026-27 infobox: burgundy shirt, cream shorts and socks; Footy Headlines gives no colours.', ['home-shorts-socks']),
 ('pec-zwolle', 'PEC Zwolle', 'PEC Zwolle', 'Zwolle', 'Zwolle', WIKI,
  {'home': kit(S('#0000FF', sleeves='#FFFFFF'), '#FFFFFF', '#FFFFFF'),
   'away': kit(S('#104040'), '#FFFFFF', '#104040')},
  'The 2026-27 home article gives no colours and the infobox still shows 2025-26; home shown in that older kit (blue body, white sleeves, white shorts and socks; its pattern not drawn). Away dark green with crown motifs and white logos (Footy Headlines), white shorts and green socks from the 2026-27 infobox.', ['home-kit', 'season-details']),
 ('sparta-rotterdam', 'Sparta Rotterdam', 'Sparta Rotterdam', 'Rotterdam', 'Sparta Rotterdam', PRESS,
  {'home': kit(P('#FFFFFF', 'stripes', '#E30613'), '#000000', '#FFFFFF'),
   'away': same('#0F2A1E'), 'third': same('#D8C8A8')},
  'Home traditional red and white stripes; away very dark green with a black pattern and off-white and red details; third beige with black and red details (Footy Headlines). Home shorts and socks from the 2020-21 infobox; away and third shorts and socks not stated, matched to the shirt. Special editions left out.', ['home-shorts-socks', 'away-shorts-socks']),
 ('telstar', 'SC Telstar', 'Telstar', 'Velsen', 'Telstar', PRESS,
  {'home': kit(P('#FFFFFF', 'pinstripes', '#D0D0D0'), '#FFFFFF', '#FFFFFF')},
  'Home white with vertical pinstripes, navy logos and grey details, white shorts and socks (Footy Headlines; pinstripes drawn light grey). Away (water theme) left out: no colours stated. The burgundy 63rd-anniversary special left out.', ['away-kit'], {'badge': ['#1B2A4A', '#FFFFFF']}),
 ('utrecht', 'FC Utrecht', 'Utrecht', 'Utrecht', 'FC Utrecht', WIKI,
  {'home': same('#ED1A2F'), 'away': same('#313C2C'),
   'third': kit(S('#FFFFFF', collar='#0047AB'), '#FFFFFF', '#FFFFFF')},
  'Home red and away dark olive with subtle tiger stripes (not drawn), shorts and socks matching, from the 2026-27 infobox (Footy Headlines gives no colours for either). Third white with royal blue and orange accents, white shorts and socks (Footy Headlines; the infobox base is blue, the text was followed).', []),
 ('willem-ii', 'Willem II (football club)', 'Willem II', 'Tilburg', 'Willem II', PRESS,
  {'home': kit(P('#FFFFFF', 'stripes', '#E30613', patternColour2='#003DA5'), '#FFFFFF', '#FFFFFF'),
   'away': same('#C8102E') | {'shirt': S('#C8102E', collar='#C9A227')},
   'third': kit(S('#4A5058'), '#4A5058', '#4A5058')},
  'Home the classic red, white and blue vertical stripes without a front sponsor (Footy Headlines); stripe order not confirmed; white shorts and socks from the 2026-27 infobox. Away red with gold accents and a jacquard crest pattern (not drawn). Third dark steel with a red, white and blue collar and cuffs. Away and third shorts and socks not stated, matched to the shirt.', ['away-shorts-socks']),
]
def dump(rel, obj):
    p = os.path.join(D, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f: yaml.safe_dump(obj, f, sort_keys=False, allow_unicode=True)
EXISTING = ['ajax', 'az', 'feyenoord', 'nec', 'psv', 'twente']
for e in EXISTING: assert os.path.exists(os.path.join(D, f'clubs/nld/{e}.yaml')), e
dump('competitions/nld/eredivisie.yaml', {'id': 'football/competition/nld/eredivisie', 'sport': 'football', 'type': 'league', 'tier': 1, 'gender': 'men',
  'country': 'football/country/nld', 'names': {'en': 'Eredivisie', 'nl': 'Eredivisie'}, 'short': 'Eredivisie'})
dump('competitions/nld/eredivisie/2026-27.yaml', {'id': 'football/season/nld-eredivisie-2026-27', 'competition': 'football/competition/nld/eredivisie', 'season': '2026-27',
  'start': '2026-08-07', 'end': '2027-05-23', 'teams': sorted([f'football/team/nld/{s}' for s in EXISTING] + [f'football/team/nld/{c[0]}' for c in C]),
  'source': {'verified': True, 'url': W + urllib.parse.quote('2026–27_Eredivisie'), 'checked': CHECKED, 'basis': 'wikipedia',
             'note': '18 clubs and dates from the 2026-27 Eredivisie Wikipedia article (stadiums table). The official eredivisie.nl list was not checked.'}})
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
    if 'badge' in ov:  # all-white kits: use the named trim colour (Telstar's navy logos) instead of black
        prim, sec = ov['badge']; badge = {'shape': 'shield-a', 'pattern': 'solid', 'colours': [prim]}
    badge['initials'] = initials(en)
    wurl = W + urllib.parse.quote(wt.replace(' ', '_'))
    arts = [FH + a for a in A.get(fhk, [])]
    dump(f'clubs/nld/{slug}.yaml', {'id': f'football/club/nld/{slug}', 'country': 'football/country/nld', 'names': {'en': en}, 'short': en, 'city': city,
        'colours': {'primary': prim, 'secondary': sec}, 'badge': badge,
        'teams': [{'id': f'football/team/nld/{slug}', 'category': 'men', 'names': {'en': en}}],
        'source': {'verified': True, 'url': wurl, 'checked': CHECKED, 'basis': 'wikipedia',
                   'note': 'Name and city from the 2026-27 Eredivisie Wikipedia article; club colours follow the home kit as sourced. Badge initials are generic, built from the name.'}})
    lead = ('Colours from the 2026-27 Wikipedia kit infobox base values (pattern images not measured), so shades are approximate. ' if basis == WIKI
            else 'Kit described by Footy Headlines; hex values approximate the named colours. ')
    full = lead + note + (' Footy Headlines: ' + ' ; '.join(arts) if arts else '')
    url = wurl if basis == WIKI else arts[0]
    dump(f'clubs/nld/{slug}/kits/2026-27.yaml', {'team': f'football/team/nld/{slug}', 'season': '2026-27', 'kits': kits,
        'source': {'verified': True, 'url': url, 'note': full, 'checked': CHECKED, 'basis': basis, 'gaps': sorted(set(['exact-shades'] + gaps))}})
print('wrote', len(C), 'clubs')
