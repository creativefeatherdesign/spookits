# Writes the men's national teams of the 55 UEFA member associations (list from the Members table of the
# Wikipedia UEFA article). England and Serbia already exist and are left as they are. For each association:
# the federation (name and abbreviation from the national team article's infobox), the men's team, and the
# kit worn in the 2026-27 season (autumn 2026: the World Cup 2026 kits, or newer ones where already released).
# Kits come from Footy Headlines text (basis press), with shorts, socks and some shades from the Wikipedia kit
# infobox base values; pattern images were not measured. Teams with no article use the infobox only (basis
# wikipedia); where the infobox shows older templates, home-kit / away-kit / season-details gaps are recorded.
import os, sys, json, yaml, re, unicodedata, urllib.parse
ROOT = sys.argv[1]; D = os.path.join(ROOT, 'data/football')
CHECKED = '2026-12-16'
HERE = os.path.dirname(__file__)
W = 'https://en.wikipedia.org/wiki/'; FH = 'https://www.footyheadlines.com'
A = json.load(open(os.path.join(HERE, 'uefa-nations-fh-articles.json')))
FED = json.load(open(os.path.join(HERE, 'uefa-nations-associations.json')))
def S(c, **k): return {'colour': c, **k}
def kit(shirt, shorts, socks): return {'shirt': shirt, 'shorts': {'colour': shorts}, 'socks': {'colour': socks}}
same = lambda c: kit(S(c), c, c)
P = lambda c, p, k, **x: S(c, pattern=p, patternColour=k, **x)
WIKI, PRESS, OLD = 'wikipedia', 'press', 'old'
UEFA = 'football/confederation/uefa'
NEWC = {  # countries not yet in the data: id, iso, en name, continent
 'BLR': ('blr', 'by', 'Belarus', 'europe'), 'EST': ('est', 'ee', 'Estonia', 'europe'), 'FRO': ('fro', 'fo', 'Faroe Islands', 'europe'),
 'ISL': ('isl', 'is', 'Iceland', 'europe'), 'KOS': ('kos', 'xk', 'Kosovo', 'europe'), 'LIE': ('lie', 'li', 'Liechtenstein', 'europe'),
 'LUX': ('lux', 'lu', 'Luxembourg', 'europe'), 'MLT': ('mlt', 'mt', 'Malta', 'europe'), 'MDA': ('mda', 'md', 'Moldova', 'europe'),
 'MNE': ('mne', 'me', 'Montenegro', 'europe'), 'MKD': ('mkd', 'mk', 'North Macedonia', 'europe'), 'NIR': ('nir', 'gb-nir', 'Northern Ireland', 'europe'),
 'IRL': ('irl', 'ie', 'Ireland', 'europe'), 'RUS': ('rus', 'ru', 'Russia', 'europe'), 'SMR': ('smr', 'sm', 'San Marino', 'europe'),
 'WAL': ('wal', 'gb-wls', 'Wales', 'europe')}
OLDBOX = 'No 2026 kit article found on Footy Headlines; colours from the Wikipedia infobox, which shows {} kits (not confirmed for 2026-27). '
BOX = 'No kit article found on Footy Headlines; colours from the 2026 kits in the Wikipedia infobox only. '
RED, WHITE = '#FF0000', '#FFFFFF'
# FIFA code, our country id, team name, basis, kits, note, extra gaps
T = [
 ('ALB', 'alb', 'Albania', PRESS,
  {'home': kit(S('#E4171E', trim='#000000'), '#000000', '#000000'), 'away': same('#FFFDF5'), 'third': kit(S('#000000', trim='#E4171E'), '#000000', '#000000')},
  'Macron 2026 kits. Home bold red with a dark wavy all-over pattern (not drawn) and black collar, cuffs and logos; away the colour-reversed off-white version with red accents; '
  'third black with a tonal geometric pattern and bright red accents. Shorts and socks from the infobox.', []),
 ('AND', 'and', 'Andorra', WIKI, {'home': same(RED), 'away': same(WHITE)}, BOX + 'home all red, away all white.', []),
 ('ARM', 'arm', 'Armenia', PRESS,
  {'home': kit(S('#B70000', trim='#C9A227'), '#6F0000', '#B70000'), 'away': kit(S(WHITE, trim='#B70000'), WHITE, WHITE)},
  '2026-27 kits. Home deep red with gold collar, sleeve and logo details and an embossed bird-script graphic (not drawn); away white with deep red collar and cuffs and a multi-coloured vertical band (not drawn). '
  'Shades, shorts and socks from the infobox.', []),
 ('AUT', 'aut', 'Austria', PRESS,
  {'home': kit(S(RED, sleeves='#000000'), '#000000', RED), 'away': kit(S(WHITE), '#003A41', WHITE)},
  'Puma 2026 kits. Home red body with black sleeves (cuffs in the flag colours), black shorts and red socks. The away kit is not described: white with dark teal shorts and white socks from the 2026 infobox.', []),
 ('AZE', 'aze', 'Azerbaijan', OLD,
  {'home': kit(S('#007FFF', sleeves='#0048BA'), '#007FFF', '#007FFF'), 'away': same(WHITE)},
  OLDBOX.format('2025') + 'home blue with darker blue sleeves, away all white.', ['home-kit', 'away-kit', 'season-details']),
 ('BLR', 'blr', 'Belarus', PRESS,
  {'home': kit(S('#600020', trim='#BFFF00'), '#600020', '#600020'), 'away': kit(S(WHITE, trim='#BFFF00'), WHITE, WHITE)},
  'Adidas 2026-27 kits. Home deep maroon with a tonal all-over pattern (not drawn) and lime green stripes, logo and numbers; away white with subtle grey diagonal bands (not drawn) and lime accents. '
  'Shade, shorts and socks from the infobox.', []),
 ('BEL', 'bel', 'Belgium', PRESS,
  {'home': kit(S('#EE3137', trim='#F2A900'), '#000000', '#000000'), 'away': kit(S('#8BDDF5'), WHITE, WHITE)},
  'Adidas 2026 kits. Home deep red with gold and black details and an all-over pattern of tulips and flames (not drawn), black shorts and socks; '
  'away "frozen blue" light sky blue with carbon, white and pink accents and white shorts and socks. Shades from the infobox.', []),
 ('BIH', 'bih', 'Bosnia and Herzegovina', PRESS,
  {'home': kit(P('#001970', 'pinstripes', WHITE), '#001970', '#001970'), 'away': kit(S(WHITE, sleeves='#001970', collar='#001970'), WHITE, WHITE)},
  '2026 World Cup kits. Home deep navy with alternating white and yellow pinstripes (drawn white only); away white with blue raglan sleeves, a blue V-neck and thin blue and yellow pinstripes (not drawn). '
  'Shade, shorts and socks from the infobox.', []),
 ('BUL', 'bgr', 'Bulgaria', OLD,
  {'home': kit(S(WHITE), '#008800', RED), 'away': same(RED)},
  OLDBOX.format('2025') + 'home white with green shorts and red socks, away red (shorts and socks not given, drawn red).', ['home-kit', 'away-kit', 'season-details']),
 ('CRO', 'hrv', 'Croatia', PRESS,
  {'home': kit(P(WHITE, 'checks', RED), WHITE, WHITE), 'away': kit(S('#1F3FBF', trim='#FF5A4E'), '#0000BC', '#0000BC')},
  'Adidas 2026-27 kits (Nike until the World Cup). Home the red and white checkerboard (Glagolitic script in the red squares, not drawn) with white collar and cuffs striped red and blue; '
  'away EQT blue with a tonal lace-inspired graphic (not drawn), red-coral details and deep blue shorts and socks (debuted in the Nations League). Home shorts and socks from the 2026-27 infobox.', []),
 ('CYP', 'cyp', 'Cyprus', WIKI, {'home': same('#0000FF'), 'away': same(WHITE)}, BOX + 'home all blue, away all white.', []),
 ('CZE', 'cze', 'Czech Republic', PRESS,
  {'home': kit(S('#F6090F', trim='#001553'), '#001553', '#001553'), 'away': kit(S(WHITE, trim='#001553'), WHITE, '#222F52')},
  'Adidas 2026-27 kits (Puma until the World Cup). Home classic red with navy and white collar and cuffs; away white with navy and red trim. Shades, shorts and socks from the 2026-27 infobox.', []),
 ('DEN', 'dnk', 'Denmark', PRESS,
  {'home': kit(S(RED, trim=WHITE), RED, RED), 'away': kit(S(WHITE, trim=RED), WHITE, WHITE)},
  'Hummel 2026 kits. Home classic red with tonal vertical stripes (not drawn) and a white-lined V-neck and cuffs (red or white shorts); away white with a subtle Danish-flag graphic of crossing pinstripes (not drawn). '
  'Shorts and socks from the infobox. Special lifestyle kits (pink Joe & The Juice, ALIS) not included.', []),
 ('EST', 'est', 'Estonia', OLD,
  {'home': kit(S('#0000FF'), '#000000', WHITE), 'away': same(WHITE)},
  OLDBOX.format('maker-template (no season stated)') + 'home blue with black shorts and white socks, away all white.', ['home-kit', 'away-kit', 'season-details']),
 ('FRO', 'fro', 'Faroe Islands', WIKI,
  {'home': kit(S(WHITE), '#0000E0', WHITE), 'away': kit(S('#000055'), RED, '#0000E0')}, BOX + 'home white with blue shorts, away navy with red shorts and blue socks.', []),
 ('FIN', 'fin', 'Finland', PRESS,
  {'home': kit(S(WHITE, trim='#0044FF'), WHITE, WHITE), 'away': kit(S('#0044FF', collar=WHITE), '#0044FF', '#0044FF')},
  'Nike 2026 kits. Home predominantly white with royal blue blocks on the sleeves recreating the flag cross (drawn as trim); away deep royal blue with a white polo collar and gold accents. Shorts and socks from the infobox.', []),
 ('FRA', 'fra', 'France', PRESS,
  {'home': kit(S('#17367F', trim='#B87333'), WHITE, RED), 'away': kit(S('#BDE4D7', trim='#B87333'), '#BDE4D7', '#BDE4D7')},
  'Nike 2026 World Cup kits. Home "game royal" blue with metallic copper details, a navy pattern (not drawn) and a polo collar; away mint green with copper logos. Shades, shorts and socks from the infobox.', []),
 ('GEO', 'geo', 'Georgia', OLD, {'home': same(WHITE), 'away': same('#000000')},
  OLDBOX.format('2025') + 'home all white, away all black.', ['home-kit', 'away-kit', 'season-details']),
 ('GER', 'deu', 'Germany', PRESS,
  {'home': kit(S(WHITE, trim='#000000'), '#000000', WHITE), 'away': kit(S('#1B2340', trim='#98E2C6'), '#241E76', '#241E76'),
   'third': kit(P('#000000', 'pinstripes', '#C9A227'), '#000000', '#000000')},
  'Adidas 2026 kits, worn until Nike takes over in 2027. Home white with a black, red and gold V-design; away navy with mint details and a zig-zag pattern (not drawn; the infobox base shows pink, '
  'which the article does not support); third black with gold pinstripes (released October 2026). Shorts and socks from the infobox.', []),
 ('GIB', 'gib', 'Gibraltar', WIKI, {'home': same('#EF0000'), 'away': same(WHITE)},
  'No national-team kit article found on Footy Headlines; home all red from the 2026 infobox. The away in the infobox mixes 2022 and 2025 templates: white, not confirmed.', ['away-kit']),
 ('GRE', 'grc', 'Greece', PRESS,
  {'home': kit(S(WHITE, trim='#0D5EAF'), WHITE, WHITE), 'away': kit(S('#032F70', collar=WHITE), '#151F3A', '#151F3A')},
  'Adidas kits (Nike until 2025). Home white with royal blue stripes, sleeve details and V-collar; away deep blue with tonal vertical stripes (not drawn) and a white collar, debuted in 2026-27. '
  'Shades, shorts and socks from the infobox.', []),
 ('HUN', 'hun', 'Hungary', PRESS,
  {'home': kit(S('#EF0000', trim='#006633'), WHITE, '#006633'), 'away': kit(S(WHITE, trim='#CA0F3A'), WHITE, '#CA0F3A')},
  'Adidas 2026 kits. Home red with white and green details; away white with red and green trim and a retro V-neck. Shades, shorts and socks from the infobox.', []),
 ('ISL', 'isl', 'Iceland', PRESS,
  {'home': kit(S('#0044FF', trim='#002A99'), '#0044FF', '#0044FF'), 'away': same('#D9D9D9')},
  'Puma 2026 kits. Home clean blue with a deeper blue collar and side panels. The away kit is not described: light grey from the 2026 infobox. Shorts and socks from the infobox.', []),
 ('ISR', 'isr', 'Israel', OLD, {'home': same(WHITE), 'away': same('#0000FF')},
  OLDBOX.format('2025') + 'home all white, away all blue.', ['home-kit', 'away-kit', 'season-details']),
 ('ITA', 'ita', 'Italy', PRESS,
  {'home': kit(S('#0048BA', trim='#C9A227'), WHITE, '#0048BA'), 'away': kit(S('#EEF4F8', trim='#000055'), '#000055', '#EEF4F8')},
  'Adidas 2026 kits. Home "bold blue" with a laurel-leaf pattern (not drawn) and gold details, white shorts; away "aero blue" (an ice-blue off-white) with navy and gold, navy shorts and aero blue socks. '
  'Shade and home socks from the infobox.', []),
 ('KAZ', 'kaz', 'Kazakhstan', WIKI, {'home': same('#FFEE00'), 'away': same('#0000DD')}, 'No kit article found on Footy Headlines; colours from the 2026-27 kits in the Wikipedia infobox only: home all yellow, away all blue.', []),
 ('KOS', 'kos', 'Kosovo', PRESS,
  {'home': same('#0000DD'), 'away': kit(S(WHITE, trim='#000055'), WHITE, WHITE)},
  'Adidas 2026 away: white with navy logos, navy and gold details and subtle pinstripes (not drawn). The home kit is not described: all blue from the 2026 infobox. Shorts and socks from the infobox.', ['home-kit']),
 ('LVA', 'lva', 'Latvia', PRESS,
  {'home': kit(S('#A90000', collar=WHITE), '#A90000', '#A90000'), 'away': same(WHITE)},
  'Adidas home debuted November 2026: deep carmine red with a white-edged polo collar and a broad white chest hoop (not drawn). Latvia had worn makeshift black and white Adidas teamwear before; '
  'the away is that white teamwear shirt per the infobox. Shorts and socks from the infobox.', ['away-kit']),
 ('LIE', 'lie', 'Liechtenstein', WIKI, {'home': kit(S('#0000E0'), RED, '#0000E0'), 'away': same(WHITE)}, BOX + 'home blue with red shorts, away all white.', []),
 ('LTU', 'ltu', 'Lithuania', OLD, {'home': same('#FFDD00'), 'away': same('#00711A')},
  OLDBOX.format('2024') + 'home all yellow, away all green.', ['home-kit', 'away-kit', 'season-details']),
 ('LUX', 'lux', 'Luxembourg', PRESS,
  {'home': kit(S(RED, collar=WHITE), RED, RED), 'away': same('#3DA7E9')},
  'Jako 2026 kits (Erreà before). Home vibrant red with a white collar, flag-inspired cuffs and a lion graphic (not drawn); away sky blue with an abstract graphic (not drawn). Shades, shorts and socks from the 2026-27 infobox.', []),
 ('MLT', 'mlt', 'Malta', WIKI, {'home': same('#EF0000'), 'away': same(WHITE)}, BOX + 'home all red, away all white.', []),
 ('MDA', 'mda', 'Moldova', OLD, {'home': same('#0000DD'), 'away': kit(S('#FFBB00', sleeves=WHITE), '#FFBB00', '#FFBB00')},
  OLDBOX.format('2022') + 'home all blue, away yellow with white sleeves.', ['home-kit', 'away-kit', 'season-details']),
 ('MNE', 'mne', 'Montenegro', PRESS,
  {'home': kit(S(RED, trim='#FFD700'), RED, RED), 'away': kit(P(WHITE, 'band', RED), WHITE, WHITE)},
  'Legea 2026 kits. Home predominantly red with two yellow vertical stripes down the front (not drawn); away white with a bold central red band edged in yellow. Shorts and socks from the infobox.', []),
 ('NED', 'nld', 'Netherlands', PRESS,
  {'home': kit(S('#FF5533', trim='#000000'), '#000000', '#FF5533'), 'away': kit(S(WHITE, trim='#FF6600'), '#FF6600', WHITE)},
  'Nike 2026 kits. Home bright orange with black cuffs and side panels; away white with an orange-gradient chest band (not drawn). Shades, shorts and socks from the infobox.', []),
 ('MKD', 'mkd', 'North Macedonia', PRESS,
  {'home': kit(S(RED, trim='#FFD300'), RED, RED), 'away': same(WHITE)},
  'Adidas 2026 kits, from a teaser article: home red with yellow brushstroke stripes across the chest (not drawn), away a simple white base. Home shorts and socks from the infobox; away shorts and socks not stated.', ['away-shorts-socks']),
 ('NIR', 'nir', 'Northern Ireland', PRESS,
  {'home': kit(S('#1F504C', trim=WHITE), '#22913C', '#1F504C'), 'away': kit(S(WHITE), WHITE, '#36655B')},
  'Adidas 2026 kits. Home dark green with lighter tonal panels and a green and white V-neck. The away kit is not described: white from the 2026 infobox. Shades, shorts and socks from the infobox.', []),
 ('NOR', 'nor', 'Norway', PRESS,
  {'home': kit(S('#BA0003'), WHITE, '#202747'), 'away': same('#000000'), 'third': same(WHITE)},
  'Nike 2026 World Cup kits. Home red with white shorts and blue socks (the flag colours); away black; third all white with silver logos (the inverse of the away). Away shorts and socks not stated.', ['away-shorts-socks']),
 ('POL', 'pol', 'Poland', PRESS,
  {'home': kit(S(WHITE, sleeves='#D3D3D3', collar=RED), RED, WHITE), 'away': kit(S('#C60000'), '#C60000', '#C60000')},
  'Nike 2026 kits, worn until Adidas takes over in January 2027. Home white with a red V-neck and light grey marbled sleeves; away deep crimson with a marble-vein graphic (not drawn). Shades, shorts and socks from the infobox.', []),
 ('POR', 'prt', 'Portugal', PRESS,
  {'home': kit(S('#A73737', trim='#2D7F7B'), '#A73737', '#2D7F7B'), 'away': same(WHITE)},
  'Puma 2026 kits. Home predominantly red with green collar and cuffs and a wave pattern (not drawn). The away kit is not described in the text read: white from the 2026 infobox. Shades, shorts and socks from the infobox.', []),
 ('IRL', 'irl', 'Republic of Ireland', PRESS,
  {'home': kit(S('#005F31', trim=WHITE), '#005F31', '#005F31'), 'away': kit(S(WHITE, trim='#005F31'), '#001F4E', WHITE)},
  'Castore 2026 kits. Home deep green with white V-neck, cuffs and branding; away white with a geometric pattern in shades of green (not drawn). Shades, shorts and socks from the infobox.', []),
 ('ROU', 'rou', 'Romania', PRESS,
  {'home': kit(S('#FEEE00', trim='#175EAB'), '#FEEE00', '#FEEE00'), 'away': kit(S('#175EAB'), '#175EAB', RED)},
  'Joma 2025-26 kits (no newer kit found): home yellow with blue side panels and shoulder accents and tonal stripes, inspired by 1994; away blue from the infobox. Shorts and socks from the infobox.', ['season-details']),
 ('RUS', 'rus', 'Russia', PRESS,
  {'home': same('#D62718'), 'away': kit(S(WHITE, trim='#15466F'), '#15466F', '#15466F')},
  'Jogel 2026 kits. Home traditional red with a tonal sound-wave pattern (not drawn); away white with subtle grey lines and navy details. Shades, shorts and socks from the infobox. '
  'Russia is a UEFA member but suspended from competitions since 2022.', []),
 ('SMR', 'smr', 'San Marino', WIKI, {'home': same(WHITE), 'away': same('#000055')},
  'Adidas (UEFA kit assistance scheme) 2026-27 kits on a teamwear template with a diagonal brushstroke graphic (Footy Headlines, colours not named). Colours from the 2026 infobox: home all white, away all navy.', []),
 ('SCO', 'sco', 'Scotland', PRESS,
  {'home': kit(S('#000040', trim=WHITE), '#000040', '#000040'), 'away': kit(S('#FA4D4F', trim='#000040'), '#4C2882', '#FA4D4F')},
  'Adidas 2026 kits. Home dark navy with a tonal St Andrew\'s Cross pattern (not drawn) and white trim; away "trace scarlet" light coral with navy details and thin blue pinstripes (not drawn). Shades, shorts and socks from the infobox.', []),
 ('SVK', 'svk', 'Slovakia', PRESS,
  {'home': kit(S('#1F4E9C', trim=RED), '#0B1F4D', '#0B1F4D'), 'away': same(WHITE)},
  'Macron 2026-27 kits. Home in shades of blue with an all-over High Tatras graphic (not drawn), red collar accents and dark blue shorts and socks; away white with a blue falcon graphic (not drawn). Away shorts and socks not stated.', ['away-shorts-socks']),
 ('SVN', 'svn', 'Slovenia', PRESS,
  {'home': kit(S(WHITE, trim='#0044FF'), WHITE, WHITE), 'away': same('#0044FF')},
  'Nike 2026 kits. Home white with royal blue and red and a Mount Triglav graphic (not drawn); away the same design in blue. Shorts and socks from the infobox.', []),
 ('ESP', 'esp', 'Spain', PRESS,
  {'home': kit(P('#C60B1E', 'pinstripes', '#FFC400', sleeves='#0B1F4D'), '#0B1F4D', '#0B1F4D'), 'away': kit(S('#F5F0E6', trim='#6A2335'), '#6A2335', '#6A2335')},
  'Adidas 2026 kits, re-released for 2026-27 with a second star. Home deep red with dark navy sleeves and thin yellow pinstripes, deep blue shorts and socks; away off-white with a manuscript-inspired pattern (not drawn) and burgundy details. '
  'Away shorts and socks from the infobox (whose home kit uses unrelated templates).', []),
 ('SWE', 'swe', 'Sweden', PRESS,
  {'home': kit(S('#FFF200', trim='#000040'), '#000040', '#FFF200'), 'away': kit(S('#1E40AF', collar='#FFF200'), '#FFF200', '#000040')},
  'Adidas 2026 kits. Home yellow with blue and white collar and cuffs and embossed floral graphics (not drawn); away royal blue with vertical stripes (not drawn) and a yellow collar. Shorts and socks from the infobox.', []),
 ('SUI', 'che', 'Switzerland', PRESS,
  {'home': kit(S(RED, trim=WHITE), RED, RED), 'away': kit(S('#D6E6E5', trim='#000055'), '#D6E6E5', '#D6E6E5')},
  'Puma 2026 kits. Home red with white accents and a topographic all-over print (not drawn). Away light blue with navy accents, from an article written before release and the 2026 infobox. Shorts and socks from the infobox.', []),
 ('TUR', 'tur', 'Turkey', PRESS,
  {'home': same('#E30A17'), 'away': kit(S('#F5F3EE', trim='#E30A17'), WHITE, WHITE)},
  'Nike 2026 kits, worn until Adidas takes over in 2027. Home red (the home changed from white to red for 2026); away off-white with a red marbled front panel (not drawn). Shorts and socks from the infobox.', []),
 ('UKR', 'ukr', 'Ukraine', PRESS,
  {'home': kit(S('#F9E733', trim='#085CB9'), '#F9E733', '#F9E733'), 'away': kit(S('#085CB9', trim='#000055'), '#085CB9', '#085CB9')},
  'Adidas 2026 kits. Home yellow with a geometric base pattern (not drawn) and blue collar, cuffs and stripes; away royal blue with a tonal embroidery pattern (not drawn) and navy and gold trim. Shades, shorts and socks from the infobox.', []),
 ('WAL', 'wal', 'Wales', PRESS,
  {'home': kit(S('#EF0000', collar=WHITE), '#EF0000', '#EF0000'), 'away': kit(S('#FFD100', collar='#00563F'), '#08963D', '#F2B129')},
  'Sudu 2026-28 kits (Adidas before). Home red with a tonal Welsh weave pattern (not drawn), white V-neck and cuffs, red shorts and socks; away vibrant yellow with a dark green polo collar. '
  'Away shorts and socks from the infobox.', []),
]
WIKIT = {c: (n.replace(' (country)', '') + ' national football team') for c, n in json.load(open(os.path.join(HERE, 'uefa-nations-members.json')))}
WIKIT['SWE'] = "Sweden men's national football team"
def slug(s): return re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()).strip('-')
def dump(rel, obj):
    p = os.path.join(D, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f: yaml.safe_dump(obj, f, sort_keys=False, allow_unicode=True)
for cid, iso, en, cont in NEWC.values():
    dump(f'countries/{cid}.yaml', {'id': f'football/country/{cid}', 'iso': iso, 'names': {'en': en}, 'continent': cont, 'confederation': UEFA})
for code, cc, name, basis, kits, note, gaps in T:
    fed = FED[code]; short = fed['short']
    aid = f'football/association/{cc}-{slug(short)}'; tid = f'football/team/{cc}/{slug(name)}-men'
    h = kits['home']['shirt']; prim = h['colour']; pat = h.get('pattern')
    if pat in ('stripes', 'hoops', 'halves', 'checks'):
        sec = h['patternColour']
        if prim == WHITE: prim, sec = sec, prim
        badge = {'shape': 'shield-b', 'pattern': pat, 'colours': [prim, sec]}
    else:
        sec = h.get('collar') or h.get('sleeves') or h.get('trim') or kits['home']['shorts']['colour']
        if sec == prim: sec = kits['away']['shirt']['colour']
        if sec == prim: sec = '#000000' if prim == WHITE else WHITE
        if prim == WHITE: prim, sec = sec, prim
        badge = {'shape': 'shield-b', 'pattern': 'solid', 'colours': [prim]}
    badge['initials'] = code
    wurl = W + urllib.parse.quote(WIKIT[code].replace(' ', '_'))
    dump(f'associations/{cc}-{slug(short)}.yaml', {'id': aid, 'country': f'football/country/{cc}', 'short': short, 'names': {'en': fed['name']},
        'colours': {'primary': prim, 'secondary': sec}, 'badge': badge,
        'teams': [{'id': tid, 'category': 'men', 'names': {'en': name}}],
        'source': {'verified': True, 'url': wurl, 'checked': CHECKED, 'basis': 'wikipedia',
                   'note': 'UEFA member (Members table of the Wikipedia UEFA article). Federation name and abbreviation from the national team infobox. '
                           'Colours follow the home kit as sourced; the badge is generic, with the FIFA code as initials.'}})
    arts = [FH + a for a in A.get(code, [])]
    lead = {WIKI: 'Colours from the Wikipedia kit infobox (base hex values; pattern images not measured), so shades are approximate. ',
            PRESS: 'Kits described by Footy Headlines; hex values approximate the named colours. ', OLD: ''}[basis]
    full = lead + note + (' Footy Headlines: ' + ' ; '.join(arts) if arts else '')
    dump(f'associations/kits/{slug(name)}-men-2026-27.yaml', {'team': tid, 'season': '2026-27', 'kits': kits,
        'source': {'verified': True, 'url': arts[0] if basis == PRESS else wurl, 'note': full, 'checked': CHECKED,
                   'basis': 'wikipedia' if basis == OLD else basis, 'gaps': sorted(set(['exact-shades'] + gaps))}})
print('wrote', len(T), 'national teams,', len(NEWC), 'countries')
