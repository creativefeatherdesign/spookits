# Writes the UEFA Champions League 2026-27 league phase: 36 teams, plus the 13 clubs and 10 countries not
# already in the data. Kits come from Footy Headlines text (basis press), with shorts, socks and some shades
# from the 2026-27 Wikipedia kit infobox base values; pattern images were not measured (upload.wikimedia.org
# answered 429). Hex values only approximate the named colours. City from each club article's lead.
import os, sys, json, yaml, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from bl_meta import initials
ROOT = sys.argv[1]; D = os.path.join(ROOT, 'data/football')
CHECKED = '2026-12-16'
W = 'https://en.wikipedia.org/wiki/'; FH = 'https://www.footyheadlines.com'
A = json.load(open(os.path.join(os.path.dirname(__file__), 'champions-league-fh-articles.json')))
def S(c, **k): return {'colour': c, **k}
def kit(shirt, shorts, socks): return {'shirt': shirt, 'shorts': {'colour': shorts}, 'socks': {'colour': socks}}
same = lambda c: kit(S(c), c, c)
P = lambda c, p, k, **x: S(c, pattern=p, patternColour=k, **x)
WIKI, PRESS = 'wikipedia', 'press'
UEFA = 'football/confederation/uefa'
COUNTRIES = [  # id, iso2, en name, continent
 ('aut', 'at', 'Austria', 'europe'), ('aze', 'az', 'Azerbaijan', 'asia'), ('bel', 'be', 'Belgium', 'europe'),
 ('cze', 'cz', 'Czech Republic', 'europe'), ('grc', 'gr', 'Greece', 'europe'), ('nld', 'nl', 'Netherlands', 'europe'),
 ('nor', 'no', 'Norway', 'europe'), ('svk', 'sk', 'Slovakia', 'europe'), ('tur', 'tr', 'Turkey', 'asia'), ('ukr', 'ua', 'Ukraine', 'europe')]
# cc, slug, Wikipedia title, en name, city, FH key, basis, kits, note, extra gaps
C = [
 ('bel', 'club-brugge', 'Club Brugge KV', 'Club Brugge', 'Bruges', 'Club Brugge', PRESS,
  {'home': kit(P('#0057B8', 'stripes', '#000000', collar='#FFFFFF'), '#000000', '#000000'), 'away': kit(S('#F3EEDC', trim='#001F5B'), '#FFFFFF', '#FFFFFF')},
  'Home bold blue and black vertical stripes with white collar and cuffs; away off-white (cream) with deep navy collar, cuffs and shoulder inserts. '
  'Shorts and socks from the 2026-27 infobox. Third left out: the infobox has a pattern image only, no colour value.', []),
 ('nld', 'psv', 'PSV Eindhoven', 'PSV Eindhoven', 'Eindhoven', 'PSV', PRESS,
  {'home': kit(P('#E30613', 'stripes', '#FFFFFF', collar='#000000'), '#FFFFFF', '#FFFFFF'), 'away': kit(S('#FFFFFF', collar='#FF7F00'), '#FFFFFF', '#FFFFFF'),
   'third': same('#00245A')},
  'Home red and white vertical stripes with black collar and cuffs; away white with a purple, pink and orange sunrise graphic (not drawn), orange collar, white shorts and white socks with orange hoops; '
  'third navy with turquoise logos. Home shorts and socks and third shade from the 2026-27 infobox base values.', ['home-shorts-socks']),
 ('nld', 'feyenoord', 'Feyenoord', 'Feyenoord', 'Rotterdam', 'Feyenoord', PRESS,
  {'home': kit(P('#FFFFFF', 'halves', '#E30613'), '#000000', '#000000'), 'away': same('#87CEEB'), 'third': same('#3D3F56')},
  'Home split half and half: red right side, white left side, alternating sleeves (not drawn) and black shoulder panels; black shorts and socks from the 2026-27 infobox. '
  'Away sky blue with red, white and black details (the article is headed "away" but its text says third). Third dark navy with a camouflage pattern (not drawn); shade from the infobox.',
  ['away-shorts-socks']),
 ('nor', 'bodo-glimt', 'FK Bodø/Glimt', 'Bodø/Glimt', 'Bodø', 'Bodo', WIKI,
  {'home': kit(S('#FFDD00', collar='#000000'), '#FFDD00', '#FFDD00'), 'away': kit(S('#00093B'), '#EDE8D0', '#EDE8D0')},
  'Norway plays a calendar-year season: these are the 2026 kits from the infobox, worn in the autumn 2026 league phase. '
  'Home yellow with tonal pinstripes (not drawn) and a polo collar with black trim (Footy Headlines). Away navy with cream shorts and socks (infobox only).', ['season-details']),
 ('tur', 'fenerbahce', 'Fenerbahçe S.K. (football)', 'Fenerbahçe', 'Istanbul', 'Fenerbahce', PRESS,
  {'home': kit(P('#FFED00', 'stripes', '#002A5C'), '#FFED00', '#FFED00'), 'away': kit(P('#F8F6EE', 'stripes', '#F3E9A8'), '#F8F6EE', '#F8F6EE'), 'third': same('#0A1A3A')},
  'Home thick, straight yellow and navy stripes with a white sponsor panel (not drawn), per the article on the rejected prototype. Away broken white and pale yellow stripes; third dark navy with cup graphics (not drawn). '
  'Shorts and socks not stated, matched to the shirt. The infobox shows 2026-27 pattern images without colour values.', ['home-shorts-socks', 'away-shorts-socks']),
 ('ukr', 'shakhtar-donetsk', 'FC Shakhtar Donetsk', 'Shakhtar Donetsk', 'Donetsk', 'Shakhtar Donetsk', PRESS,
  {'home': kit(P('#FD7D28', 'stripes', '#000000', sleeves='#000000'), '#FD7D28', '#FD7D28'), 'away': kit(S('#CDEBEF', trim='#6B1F3A'), '#FFFFFF', '#FFFFFF'),
   'third': kit(S('#000000', trim='#FD7D28'), '#000000', '#000000')},
  'Home bright orange with black vertical stripes and solid black sleeves (90th anniversary); away sky blue with burgundy-purple accents; third black with orange trim. '
  'Shades, home and away shorts and socks from the 2026-27 infobox; third shorts and socks not stated, matched to the shirt.', ['home-shorts-socks']),
 ('tur', 'galatasaray', 'Galatasaray S.K. (football)', 'Galatasaray', 'Istanbul', 'Galatasaray', PRESS,
  {'home': kit(P('#F7A823', 'halves', '#8B0E2C'), '#8B0E2C', '#8B0E2C'), 'away': same('#FFFFFF'), 'third': kit(S('#2C2C2C', trim='#5B2A86'), '#2C2C2C', '#2C2C2C')},
  'Home the split red-and-yellow "parçalı" in "Summer Sunset" and "Dark Cherry" tones (which half is which not stated); away white with the same accents; third dark grey with purple collar and cuffs. '
  'Dark cherry and grey shades from the 2026-27 infobox; home shorts not stated, drawn dark cherry like the infobox socks.', ['home-shorts-socks', 'away-shorts-socks']),
 ('cze', 'slavia-prague', 'SK Slavia Prague', 'Slavia Prague', 'Prague', 'Slavia Praha', PRESS,
  {'home': kit(P('#FFFFFF', 'halves', '#E30613'), '#FFFFFF', '#FFFFFF'), 'away': kit(S('#000000', trim='#C9A227'), '#000000', '#000000'), 'third': same('#FFFEDB')},
  'Home classic red and white halves (which half is which not stated); away black with gold and red elements (Footy Headlines). Shorts and socks, and the cream third, from the 2026-27 infobox only.',
  ['home-shorts-socks']),
 ('svk', 'slovan-bratislava', 'ŠK Slovan Bratislava', 'Slovan Bratislava', 'Bratislava', 'Slovan Bratislava', PRESS,
  {'home': same('#4169E1')},
  'The one 2026-27 kit announced, "Heart of Bratislava", is royal blue with gold details; taken as home because the infobox home is the only 2026-27 kit and has blue socks. '
  'Shorts and socks not stated. Away and third left out: the infobox still shows 2025-26.', ['home-shorts-socks', 'away-kit', 'season-details']),
 ('grc', 'aek-athens', 'AEK Athens F.C.', 'AEK Athens', 'Nea Filadelfeia', 'AEK Athens', PRESS,
  {'home': kit(P('#FFE200', 'stripes', '#000000', collar='#000000'), '#000000', '#FFE200'), 'away': same('#000000'), 'third': kit(S('#1E5BC6', collar='#000000'), '#77BBFF', '#77BBFF')},
  'Home black and yellow vertical stripes with a black collar; away black with charcoal pinstripes (not drawn), black shorts and socks; third blue with black collar and cuffs. '
  'Home shorts and socks and third shorts and socks from the 2026-27 infobox.', []),
 ('aut', 'lask', 'LASK', 'LASK', 'Linz', 'LASK', PRESS,
  {'home': kit(P('#FFFFFF', 'stripes', '#000000', sleeves='#FFDD00'), '#FFFFFF', '#FFFFFF'), 'away': same('#000000'), 'third': kit(P('#EF0000', 'pinstripes', '#000000'), '#EF0000', '#EF0000')},
  'Home white with four black stripes edged in red and yellow sponsor sleeves; domestic away black with a red print (a red European away edition also exists); third red with thin black and white pinstripes. '
  'Shorts, socks and shades from the 2026-27 infobox.', []),
 ('nor', 'viking', 'Viking FK', 'Viking', 'Stavanger', None, WIKI,
  {'home': kit(S('#061528'), '#FFFFFF', '#061528'), 'away': kit(S('#FFFFFF'), '#061528', '#FFFFFF')},
  'Home dark navy with white shorts; away white with navy shorts. Infobox only (its kit patterns are now named for this season, rechecked 2026-12-17): no kit article found. Norway plays a calendar-year season.', []),
 ('aze', 'sabah', 'Sabah FK (Azerbaijan)', 'Sabah', 'Mardakan', 'Sabah', PRESS,
  {'home': kit(S('#000000', trim='#FF69B4'), '#000000', '#000000'), 'away': same('#FFFFFF')},
  'Home black with pink accents, worn for a fourth season; away white, worn for a third season (Footy Headlines). Shorts and socks from the infobox. Third left out: infobox only, generic template.', []),
]
LIST = json.load(open(os.path.join(os.path.dirname(__file__), 'champions-league-teams.json')))  # [cc, wiki title, team id]
def dump(rel, obj):
    p = os.path.join(D, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f: yaml.safe_dump(obj, f, sort_keys=False, allow_unicode=True)
for cid, iso, en, cont in COUNTRIES:
    dump(f'countries/{cid}.yaml', {'id': f'football/country/{cid}', 'iso': iso, 'names': {'en': en}, 'continent': cont, 'confederation': UEFA})
dump('competitions/uefa/champions-league/2026-27.yaml', {'id': 'football/season/uefa-champions-league-2026-27', 'competition': 'football/competition/uefa/champions-league',
  'season': '2026-27', 'start': '2026-09-08', 'end': '2027-01-27', 'teams': [t[2] for t in LIST],
  'source': {'verified': True, 'url': W + urllib.parse.quote('2026–27_UEFA_Champions_League_league_phase'), 'checked': CHECKED, 'basis': 'wikipedia',
             'note': 'The 36 league-phase teams and its dates (8 September 2026 to 27 January 2027) from the Wikipedia league-phase article; knockout rounds not included.'}})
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
                   'note': 'Name from the 2026-27 Champions League league-phase article, city from the club article. Club colours follow the home kit as sourced. Badge initials are generic, built from the name.'}})
    lead = ('Colours from the Wikipedia kit infobox (base hex values; pattern images not measured), so shades are approximate. ' if basis == WIKI
            else 'Kit described by Footy Headlines; hex values approximate the named colours. ')
    full = lead + note + (' Footy Headlines: ' + ' ; '.join(arts) if arts else '')
    url = arts[0] if basis == PRESS else wurl
    dump(f'clubs/{cc}/{slug}/kits/2026-27.yaml', {'team': f'football/team/{cc}/{slug}', 'season': '2026-27', 'kits': kits,
        'source': {'verified': True, 'url': url, 'note': full, 'checked': CHECKED, 'basis': basis, 'gaps': sorted(set(['exact-shades'] + gaps))}})
print('wrote', len(C), 'clubs,', len(COUNTRIES), 'countries,', len(LIST), 'teams in the season')
