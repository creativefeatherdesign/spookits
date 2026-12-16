# Writes the UEFA Europa League 2026-27 league phase: 36 teams, plus the 23 clubs and 9 countries not
# already in the data. Kits come from Footy Headlines text (basis press), with shorts, socks and some shades
# from the 2026-27 Wikipedia kit infobox base values; pattern images were not measured (upload.wikimedia.org
# answered 429). Hex values only approximate the named colours. City from each club article's lead.
import os, sys, json, yaml, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from bl_meta import initials
ROOT = sys.argv[1]; D = os.path.join(ROOT, 'data/football')
CHECKED = '2026-12-16'
W = 'https://en.wikipedia.org/wiki/'; FH = 'https://www.footyheadlines.com'
A = json.load(open(os.path.join(os.path.dirname(__file__), 'europa-league-fh-articles.json')))
def S(c, **k): return {'colour': c, **k}
def kit(shirt, shorts, socks): return {'shirt': shirt, 'shorts': {'colour': shorts}, 'socks': {'colour': socks}}
same = lambda c: kit(S(c), c, c)
P = lambda c, p, k, **x: S(c, pattern=p, patternColour=k, **x)
WIKI, PRESS, OLD = 'wikipedia', 'press', 'old'
UEFA = 'football/confederation/uefa'
COMP = {'id': 'football/competition/uefa/europa-league', 'sport': 'football', 'type': 'continental', 'gender': 'men', 'confederation': UEFA,
        'names': {'en': 'UEFA Europa League'}, 'short': 'UEL'}
COUNTRIES = [  # id, iso2, en name, continent
 ('arm', 'am', 'Armenia', 'asia'), ('bgr', 'bg', 'Bulgaria', 'europe'), ('hrv', 'hr', 'Croatia', 'europe'), ('cyp', 'cy', 'Cyprus', 'asia'),
 ('hun', 'hu', 'Hungary', 'europe'), ('isr', 'il', 'Israel', 'asia'), ('pol', 'pl', 'Poland', 'europe'), ('sco', 'gb-sct', 'Scotland', 'europe'),
 ('svn', 'si', 'Slovenia', 'europe')]
NOKIT = 'No 2026-27 kit article found on Footy Headlines; '
# cc, slug, Wikipedia title, en name, city, FH key, basis, kits, note, extra gaps
C = [
 ('aut', 'red-bull-salzburg', 'FC Red Bull Salzburg', 'Red Bull Salzburg', 'Wals-Siezenheim', 'Red Bull Salzburg', PRESS,
  {'home': kit(S('#FFFFFF', trim='#D0021B'), '#FFFFFF', '#FFFFFF'), 'away': same('#900018')},
  'Home white with red collar, cuffs and logos and a tonal wavy pattern (not drawn). The away article gives no colours: away from the 2026-27 infobox only. '
  'A navy European kit with a marbled graphic also exists (not included). Shorts and socks from the infobox.', []),
 ('aut', 'sturm-graz', 'SK Sturm Graz', 'Sturm Graz', 'Graz', 'Sturm Graz', PRESS,
  {'home': kit(P('#000000', 'quartered', '#3A3A3A'), '#000000', '#000000'), 'away': kit(P('#FFFFFF', 'pinstripes', '#000000'), '#FFFFFF', '#FFFFFF'), 'third': same('#004300')},
  'Home black and anthracite quarters with white details; away white with black pinstripes. Third ("Steiermark") colour not described: dark green from the 2026-27 infobox. Shorts and socks from the infobox.', []),
 ('bel', 'union-saint-gilloise', 'Royale Union Saint-Gilloise', 'Union Saint-Gilloise', 'Brussels', 'Union SG', PRESS,
  {'home': kit(S('#FFE000', trim='#000055'), '#000055', '#000055'), 'away': kit(S('#B9E9FF'), '#00A8E0', '#00A8E0'), 'third': kit(P('#37654B', 'pinstripes', '#000055'), '#000055', '#37654B')},
  'Home in the traditional yellow and blue; away light sky blue; third dark green with thin navy pinstripes. Shades, shorts and socks from the 2026-27 infobox.', []),
 ('bel', 'anderlecht', 'RSC Anderlecht', 'Anderlecht', 'Anderlecht', 'Anderlecht', PRESS,
  {'home': kit(S('#5C2195', collar='#FFFFFF'), '#5C2195', '#5C2195'), 'away': kit(S('#F9F9EF', trim='#5C2195'), '#F9F9EF', '#F9F9EF'), 'third': kit(S('#000000', trim='#5C2195'), '#000000', '#000000')},
  'Home purple with shiny pinstripes (not drawn) and a white polo collar; away off-white with purple collar and cuffs and off-white shorts and socks (the infobox lists purple shorts); '
  'third black with silver and purple details, black shorts and socks. Purple shade from the infobox.', []),
 ('bgr', 'levski-sofia', 'PFC Levski Sofia', 'Levski Sofia', 'Sofia', 'Levski Sofia', PRESS,
  {'home': same('#0000DD'), 'away': kit(P('#EFD478', 'pinstripes', '#000055'), '#EFD478', '#EFD478')},
  'Home blue with a tonal blue and navy chevron pattern (not drawn) and white trim; away pale gold and navy pinstripes. Shades, shorts and socks from the 2026-27 infobox. Third: infobox has no colour value.', []),
 ('hrv', 'dinamo-zagreb', 'GNK Dinamo Zagreb', 'Dinamo Zagreb', 'Zagreb', 'Dinamo Zagreb', PRESS,
  {'home': same('#0000FE'), 'away': kit(S('#FFFFFF', trim='#0000FE'), '#FFFFFF', '#FFFFFF'), 'third': same('#000000')},
  'Home blue with a geometric pattern of dark blue lines (not drawn); away white with blue accents; third black with gold and red. Shades, shorts and socks from the 2026-27 infobox.', []),
 ('cyp', 'omonia', 'AC Omonia', 'Omonia', 'Nicosia', None, WIKI,
  {'home': kit(S('#FFFFFF'), '#FFFFFF', '#007711'), 'away': kit(S('#000000'), '#000000', '#AAFF55')},
  NOKIT + 'home white with green socks and away black, from the 2026-27 infobox only. Third left out: generic template.', []),
 ('cze', 'viktoria-plzen', 'FC Viktoria Plzeň', 'Viktoria Plzeň', 'Plzeň', 'Viktoria Plzen', PRESS,
  {'home': kit(S('#0000FF'), '#0000FF', '#FF0000'), 'away': kit(S('#8C6D1F', trim='#000000'), '#3C2324', '#3C2324')},
  'Home in the traditional red and blue (layout not described; drawn from the 2026-27 infobox base: blue shirt and shorts, red socks). '
  'Away dark gold with brown shades and black collar and cuffs; brown shorts and socks from the infobox.', []),
 ('cze', 'sparta-prague', 'AC Sparta Prague', 'Sparta Prague', 'Prague', 'Sparta Prague', PRESS,
  {'home': kit(S('#8A1014'), '#FFFFFF', '#000000'), 'away': kit(S('#FFFFFF'), '#FFFFFF', '#8A1014')},
  'Home red with a gradient from dark stripes (not drawn); away predominantly white. Shade, shorts and socks from the 2026-27 infobox.', []),
 ('grc', 'olympiacos', 'Olympiacos F.C.', 'Olympiacos', 'Piraeus', 'Olympiacos', PRESS,
  {'home': kit(P('#FFFFFF', 'stripes', '#E30613', sleeves='#E30613', collar='#FFFFFF'), '#FF0000', '#FF0000'), 'away': same('#FFFBE9'), 'third': same('#000055')},
  'Home red and white vertical stripes with solid red raglan sleeves and a white collar; away off-white with red and gold accents; third deep navy with a tonal checkerboard (not drawn). '
  'Shorts and socks from the 2026-27 infobox.', []),
 ('grc', 'ofi-crete', 'OFI Crete F.C.', 'OFI', 'Heraklion', 'OFI', PRESS,
  {'home': kit(P('#000000', 'chevron', '#FFFFFF'), '#000000', '#000000'), 'away': kit(S('#FFFFFF', trim='#000000'), '#FFFFFF', '#FFFFFF'), 'third': kit(S('#FF7F00'), '#000000', '#000000')},
  'Home black with a white chevron across the upper chest, black shorts and socks; away white with black accents; third bright orange torso. Away and third shorts and socks from the infobox.', ['away-shorts-socks']),
 ('hun', 'ferencvaros', 'Ferencvárosi TC', 'Ferencváros', 'Budapest', 'Ferencvaros', PRESS,
  {'home': same('#00843D'), 'away': same('#000000'), 'third': same('#F8F6EE')},
  'Home not described for 2026-27 and the infobox still shows 2025-26: shown in the club colours (green and white, per the club article), shirt green. '
  'Away dark with gold details; third off-white with gold accents (Footy Headlines). Away shade from the 2026-27 infobox.', ['home-kit', 'home-shorts-socks', 'away-shorts-socks']),
 ('isr', 'hapoel-beer-sheva', "Hapoel Be'er Sheva F.C.", "Hapoel Be'er Sheva", "Be'er Sheva", None, WIKI,
  {'home': kit(S('#FF0000'), '#FFFFFF', '#FFFFFF'), 'away': same('#FFFFFF'), 'third': same('#000000')},
  NOKIT + 'red home, white away and black third from the 2026-27 infobox only (the club article states red and white home colours).', []),
 ('nld', 'az', 'AZ Alkmaar', 'AZ', 'Alkmaar', 'AZ Alkmaar', PRESS,
  {'home': kit(S('#FF0000'), '#FFFFFF', '#FFFFFF'), 'away': kit(S('#0032FC', sleeves='#FFFFFF'), '#0032FC', '#0032FC'), 'third': kit(S('#000000', trim='#FF0000'), '#000000', '#000000')},
  'Home predominantly red with a subtle stadium graphic; away blue body with white sleeves; third black with red collar, cuffs and side stripes. '
  'Home and away shorts and socks from the 2026-27 infobox; third shorts and socks not stated, matched to the shirt.', []),
 ('nld', 'nec', 'NEC Nijmegen', 'NEC', 'Nijmegen', 'NEC', PRESS,
  {'home': kit(S('#FF0000'), '#000000', '#000000'), 'away': kit(S('#000000', trim='#FF0000'), '#FFFFFF', '#FFFFFF'), 'third': same('#1A3E3D')},
  'Home an artistic take on red, green and black (graffiti and tifo details not drawn); away predominantly black with red and green trims. '
  'Shirt shades, shorts and socks, and the third colour (not described), from the 2026-27 infobox.', []),
 ('nor', 'lillestrom', 'Lillestrøm SK', 'Lillestrøm', 'Lillestrøm', 'Lillestrom', PRESS,
  {'home': kit(S('#FFFF00', trim='#000000'), '#000000', '#FFDD00')},
  'The European home shirt: yellow with a black band across the chest (not drawn) and black sleeve accents. Shorts and socks from the infobox, which shows the 2025 kit. '
  'Norway plays a calendar-year season. Away not described: left out.', ['home-shorts-socks', 'away-kit', 'season-details']),
 ('pol', 'lech-poznan', 'Lech Poznań', 'Lech Poznań', 'Poznań', 'Lech Poznan', PRESS,
  {'home': kit(P('#0000FF', 'stripes', '#FFFFFF'), '#FFFFFF', '#FFFFFF'), 'away': kit(S('#FFFFFF', trim='#0000FF'), '#0000FF', '#0000FF'), 'third': same('#C0C0C0')},
  'Home blue and white stripes; away white with blue and gold details; third metallic silver with matching silver shorts and socks. Home and away shorts and socks from the 2026-27 infobox.', []),
 ('pol', 'jagiellonia', 'Jagiellonia Białystok', 'Jagiellonia Białystok', 'Białystok', 'Jagiellonia', PRESS,
  {'home': kit(S('#FFCC00'), '#FF0000', '#FFCC00'), 'away': kit(S('#FEFCE7', trim='#791823'), '#FEFCE7', '#FEFCE7'), 'third': same('#791823')},
  'Home not described by Footy Headlines: yellow with red shorts from the 2026-27 infobox. Away off-white with deep burgundy trim; third red and maroon mosaic (not drawn). Shorts and socks from the infobox.', []),
 ('prt', 'torreense', 'S.C.U. Torreense', 'Torreense', 'Torres Vedras', 'Torreense', PRESS,
  {'home': kit(S('#AA0000'), '#003B6F', '#AA0000'), 'away': same('#FFFFFF'), 'third': kit(S('#ADD8E6', trim='#800000'), '#ADD8E6', '#ADD8E6')},
  'Home and away not described by Footy Headlines: from the 2026-27 infobox. Third light blue with maroon polo collar, cuffs and side panels; shorts and socks not stated, matched to the shirt.', ['away-shorts-socks']),
 ('sco', 'celtic', 'Celtic F.C.', 'Celtic', 'Glasgow', 'Celtic', PRESS,
  {'home': kit(P('#FFFFFF', 'hoops', '#018749'), '#FFFFFF', '#FFFFFF'), 'away': kit(P('#8FA89B', 'stripes', '#000000'), '#000000', '#000000'), 'third': kit(S('#F4EEDC', trim='#000000'), '#183F1F', '#183F1F')},
  'Home green and white hoops with gold logos; away pale steel green and black stripes with zig-zag detailing; third off-white with black details and a tonal pattern (not drawn). '
  'Shorts and socks from the 2026-27 infobox.', []),
 ('svn', 'celje', 'NK Celje', 'Celje', 'Celje', 'NK Celje', PRESS,
  {'home': kit(S('#000055', sleeves='#4169E1'), '#000055', '#000055')},
  'Home dark navy with royal blue raglan sleeves and yellow details. Shorts from the infobox; socks not stated, matched. Away left out: the infobox shows a generic template of no stated season.', ['home-shorts-socks', 'away-kit']),
 ('tur', 'besiktas', 'Beşiktaş J.K.', 'Beşiktaş', 'Istanbul', 'Besiktas', PRESS,
  {'home': kit(S('#FFFFFF', collar='#000000'), '#000000', '#FFFFFF'), 'away': kit(P('#000000', 'stripes', '#FFFFFF'), '#000000', '#000000'), 'third': kit(S('#000000'), '#FFFFFF', '#000000')},
  'Nike kits (the striped Adidas home seen in one article was an unreleased prototype). Home white with black collar and cuffs; away black and white stripes; third black with a square pattern (not drawn). '
  'Shorts and socks from the 2026-27 infobox; away shorts not stated, drawn black.', ['away-shorts-socks']),
 ('arm', 'ararat-armenia', 'FC Ararat-Armenia', 'Ararat-Armenia', 'Yerevan', None, OLD,
  {'home': same('#FFFFFF')},
  'No 2026-27 colour description found: no Footy Headlines article, and the infobox shows generic templates of no stated season (white home, black away). Home shown white.',
  ['home-kit', 'away-kit', 'season-details']),
]
LIST = json.load(open(os.path.join(os.path.dirname(__file__), 'europa-league-teams.json')))  # [cc, wiki title, team id]
def dump(rel, obj):
    p = os.path.join(D, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f: yaml.safe_dump(obj, f, sort_keys=False, allow_unicode=True)
for cid, iso, en, cont in COUNTRIES:
    dump(f'countries/{cid}.yaml', {'id': f'football/country/{cid}', 'iso': iso, 'names': {'en': en}, 'continent': cont, 'confederation': UEFA})
dump('competitions/uefa/europa-league.yaml', COMP)
dump('competitions/uefa/europa-league/2026-27.yaml', {'id': 'football/season/uefa-europa-league-2026-27', 'competition': 'football/competition/uefa/europa-league',
  'season': '2026-27', 'start': '2026-09-16', 'end': '2027-01-28', 'teams': [t[2] for t in LIST],
  'source': {'verified': True, 'url': W + urllib.parse.quote('2026–27_UEFA_Europa_League_league_phase'), 'checked': CHECKED, 'basis': 'wikipedia',
             'note': 'The 36 league-phase teams and its dates (16 September 2026 to 28 January 2027) from the Wikipedia league-phase article; knockout rounds not included.'}})
WHITE = ('#FFFFFF',)
for cc, slug, wt, en, city, fhk, basis, kits, note, gaps in C:
    h = kits['home']['shirt']; prim = h['colour']; pat = h.get('pattern')
    if pat in ('stripes', 'hoops', 'halves'):
        sec = h['patternColour']
        if prim in WHITE: prim, sec = sec, prim
        badge = {'shape': 'shield-a', 'pattern': pat, 'colours': [prim, sec]}
    else:
        sec = h.get('sleeves') or h.get('collar') or h.get('trim') or kits['home']['shorts']['colour']
        if sec == prim and 'away' in kits: sec = kits['away']['shirt']['colour']
        if sec == prim: sec = '#000000' if prim == '#FFFFFF' else '#FFFFFF'
        if prim in WHITE: prim, sec = sec, prim
        badge = {'shape': 'shield-a', 'pattern': 'solid', 'colours': [prim]}
    badge['initials'] = initials(en)
    wurl = W + urllib.parse.quote(wt.replace(' ', '_'))
    arts = [FH + a for a in A.get(fhk, [])] if fhk else []
    dump(f'clubs/{cc}/{slug}.yaml', {'id': f'football/club/{cc}/{slug}', 'country': f'football/country/{cc}', 'names': {'en': en}, 'short': en, 'city': city,
        'colours': {'primary': prim, 'secondary': sec}, 'badge': badge,
        'teams': [{'id': f'football/team/{cc}/{slug}', 'category': 'men', 'names': {'en': en}}],
        'source': {'verified': True, 'url': wurl, 'checked': CHECKED, 'basis': 'wikipedia',
                   'note': 'Name from the 2026-27 Europa League league-phase article, city from the club article. Club colours follow the home kit as sourced. Badge initials are generic, built from the name.'}})
    lead = {WIKI: 'Colours from the Wikipedia kit infobox (base hex values; pattern images not measured), so shades are approximate. ',
            PRESS: 'Kit described by Footy Headlines; hex values approximate the named colours. ', OLD: ''}[basis]
    full = lead + note + (' Footy Headlines: ' + ' ; '.join(arts) if arts else '')
    url = arts[0] if basis == PRESS else wurl
    dump(f'clubs/{cc}/{slug}/kits/2026-27.yaml', {'team': f'football/team/{cc}/{slug}', 'season': '2026-27', 'kits': kits,
        'source': {'verified': True, 'url': url, 'note': full, 'checked': CHECKED, 'basis': 'wikipedia' if basis == OLD else basis, 'gaps': sorted(set(['exact-shades'] + gaps))}})
print('wrote', len(C), 'clubs,', len(COUNTRIES), 'countries,', len(LIST), 'teams in the season')
