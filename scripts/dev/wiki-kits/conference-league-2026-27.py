# Writes the UEFA Conference League 2026-27 league phase: 36 teams, plus the 29 clubs and 13 countries not
# already in the data. Kits come from Footy Headlines text (basis press), with shorts, socks and some shades
# from the 2026-27 Wikipedia kit infobox base values; pattern images were not measured (upload.wikimedia.org
# answers 429). Clubs with no 2026-27 source (mostly calendar-year leagues) use older infobox colours (basis
# wikipedia, with home-kit / away-kit / season-details gaps). Hex values only approximate the named colours.
# City from each club article's lead.
import os, sys, json, yaml, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from bl_meta import initials
ROOT = sys.argv[1]; D = os.path.join(ROOT, 'data/football')
CHECKED = '2026-12-16'
W = 'https://en.wikipedia.org/wiki/'; FH = 'https://www.footyheadlines.com'
HERE = os.path.dirname(__file__)
A = json.load(open(os.path.join(HERE, 'conference-league-fh-articles.json')))
def S(c, **k): return {'colour': c, **k}
def kit(shirt, shorts, socks): return {'shirt': shirt, 'shorts': {'colour': shorts}, 'socks': {'colour': socks}}
same = lambda c: kit(S(c), c, c)
P = lambda c, p, k, **x: S(c, pattern=p, patternColour=k, **x)
WIKI, PRESS, OLD = 'wikipedia', 'press', 'old'
UEFA = 'football/confederation/uefa'
COMP = {'id': 'football/competition/uefa/conference-league', 'sport': 'football', 'type': 'continental', 'gender': 'men', 'confederation': UEFA,
        'names': {'en': 'UEFA Conference League'}, 'short': 'UECL'}
COUNTRIES = [  # id, iso2, en name, continent
 ('alb', 'al', 'Albania', 'europe'), ('and', 'ad', 'Andorra', 'europe'), ('bih', 'ba', 'Bosnia and Herzegovina', 'europe'),
 ('dnk', 'dk', 'Denmark', 'europe'), ('fin', 'fi', 'Finland', 'europe'), ('geo', 'ge', 'Georgia', 'asia'), ('gib', 'gi', 'Gibraltar', 'europe'),
 ('kaz', 'kz', 'Kazakhstan', 'asia'), ('lva', 'lv', 'Latvia', 'europe'), ('ltu', 'lt', 'Lithuania', 'europe'), ('rou', 'ro', 'Romania', 'europe'),
 ('che', 'ch', 'Switzerland', 'europe'), ('swe', 'se', 'Sweden', 'europe')]
NOKIT = 'No 2026-27 kit article found on Footy Headlines; '
CAL = 'The league plays a calendar-year season, so there is no 2026-27 kit as such. '
OLDBOX = 'colours from the Wikipedia infobox, which shows {} templates (not this season): '
# cc, slug, Wikipedia title, en name, city, FH key, basis, kits, note, extra gaps[, extra club fields]
C = [
 ('nld', 'ajax', 'AFC Ajax', 'Ajax', 'Amsterdam', 'Ajax', PRESS,
  {'home': kit(P('#FFFFFF', 'band', '#E2001A'), '#FFFFFF', '#FFFFFF'), 'away': kit(S('#000000', trim='#E8A25E'), '#000000', '#000000'),
   'third': kit(S('#CBDEEF', trim='#000055'), '#CBDEEF', '#CBDEEF')},
  'Home white with a thick red vertical band down the centre, white sleeves, white shorts and socks. Away black with "hazy orange" details and black shorts and socks '
  '(from a pre-release article; the 2026-27 infobox also shows black). Third sky blue with navy details and sky blue shorts and socks; shade from the infobox.', []),
 ('dnk', 'copenhagen', 'F.C. Copenhagen', 'Copenhagen', 'Copenhagen', 'Copenhagen', PRESS,
  {'home': kit(S('#FFFFFF', trim='#0033A0'), '#FFFFFF', '#FFFFFF'), 'away': kit(S('#0033A0', trim='#FFFFFF'), '#0033A0', '#0000AA'),
   'third': kit(S('#C8102E', trim='#FFFFFF'), '#8B0000', '#8B0000')},
  'Home predominantly white with blue details (tonal city design not drawn); white shorts and socks from the 2026-27 infobox. Away deep royal blue with white logos; '
  'socks from the infobox, shorts not stated (drawn blue). Third red with a multi-shaded red geometric pattern (not drawn) and deep red shorts and socks.', ['away-shorts-socks']),
 ('dnk', 'midtjylland', 'FC Midtjylland', 'Midtjylland', 'Herning', 'Midtjylland', PRESS,
  {'home': kit(S('#000000', trim='#E2001A'), '#000000', '#000000'), 'away': kit(P('#FFFFFF', 'pinstripes', '#B0B0B0', trim='#E2001A'), '#FFFFFF', '#FFFFFF'),
   'third': kit(S('#8B638F', collar='#8B0000'), '#8B638F', '#8B638F')},
  'Home black with red lines forming three tracks (not drawn); away white with thin grey stripes and red and black collar and sleeve details; '
  'third purple with a deep red V-neck and cuffs and a white chest band (band not drawn). Shorts, socks and the purple shade from the 2026-27 infobox.', []),
 ('bel', 'gent', 'KAA Gent', 'Gent', 'Ghent', 'Gent', PRESS,
  {'home': same('#0023DD'), 'away': same('#F5F3EA')},
  'The home and third kit articles give no colours, and the infobox still shows 2024-25 kits: home blue from that older infobox (the club colours), all blue. '
  'Away off-white, per the European kit article (the European kit is the same design in pale blue; not included). Away shorts and socks not stated, drawn off-white.',
  ['home-kit', 'home-shorts-socks', 'away-shorts-socks']),
 ('grc', 'panathinaikos', 'Panathinaikos F.C.', 'Panathinaikos', 'Athens', 'Panathinaikos', PRESS,
  {'home': kit(S('#1B6A64', trim='#FFFFFF'), '#1B6A64', '#1B6A64'), 'away': same('#FFFFFF'), 'third': kit(S('#000000', trim='#6A2C91'), '#000000', '#000000')},
  'Home traditional green with embossed pinstripes (not drawn) and white details; the infobox base shows white sleeves, which the article does not mention, so sleeves are drawn green. '
  'Away white with a purple and green chest stripe (not drawn); third black with purple and green applications. Shade, shorts and socks from the 2026-27 infobox.', []),
 ('cyp', 'pafos', 'Pafos FC', 'Pafos', 'Paphos', 'Pafos', PRESS,
  {'home': kit(S('#0042FF'), '#FFFFFF', '#0042FF'), 'away': same('#1E50A0'), 'third': same('#FFFFFF')},
  'The 2026-27 home kit is not described: home drawn from the infobox, which shows 2024 Puma templates (blue shirt, white shorts, blue socks; the club colours are blue, white and gold). '
  'Away blue with an ocean-inspired pattern and third white with a subtle diagonal design (Footy Headlines); shade, shorts and socks not stated. A black and pink special kit also exists (not included).',
  ['home-kit', 'home-shorts-socks', 'away-shorts-socks']),
 ('che', 'lugano', 'FC Lugano', 'Lugano', 'Lugano', 'Lugano', PRESS,
  {'home': kit(P('#000000', 'chevron', '#FFFFFF'), '#000000', '#000000'), 'away': kit(S('#FFFFFF', trim='#000000'), '#FFFFFF', '#FFFFFF'),
   'third': same('#D9C7A7')},
  'Home black with a white "V" across the chest; away all white with black piping, collar and cuffs and white shorts and socks; third beige-brown with a city map graphic (not drawn). '
  'Home and third shorts and socks from the 2026-27 infobox.', []),
 ('fin', 'kups', 'Kuopion Palloseura', 'KuPS', 'Kuopio', None, OLD,
  {'home': kit(S('#FFDD00'), '#000000', '#FFDD00'), 'away': same('#FFFFFF')},
  CAL + NOKIT + OLDBOX.format('2025 Puma') + 'home yellow with black shorts, away white.', ['home-kit', 'away-kit', 'season-details'], {'initials': 'KPS'}),
 ('nld', 'twente', 'FC Twente', 'Twente', 'Enschede', 'Twente', PRESS,
  {'home': same('#FF0000'), 'away': kit(S('#000000', trim='#FF0000'), '#000000', '#000000'), 'third': kit(P('#FFFFFF', 'band', '#D0021B'), '#FFFFFF', '#FFFFFF')},
  'Home classic red with a subtle thin vertical line pattern (not drawn); away black and red (layout not described, drawn black with red trim); '
  'third white with a two-tone red centre stripe. Shorts and socks from the 2026-27 infobox. A navy tartan fourth kit also exists (not included).', []),
 ('gib', 'lincoln-red-imps', 'Lincoln Red Imps F.C.', 'Lincoln Red Imps', 'Gibraltar', 'Lincoln', PRESS,
  {'home': kit(S('#FF0000', sleeves='#000000'), '#FFFFFF', '#FF0000'), 'away': kit(S('#FFFFFF'), '#000000', '#FFFFFF')},
  'Home in the traditional red and black (layout not described): red body from the 2026-27 infobox, black sleeves, shorts and socks from the infobox, whose sleeve and shorts templates date from 2022-23. '
  'Away not described: white with black shorts from the infobox.', ['home-shorts-socks', 'away-kit']),
 ('bih', 'borac-banja-luka', 'FK Borac Banja Luka', 'Borac Banja Luka', 'Banja Luka', None, OLD,
  {'home': kit(P('#FF0000', 'halves', '#0000AA'), '#0000AA', '#FF0000')},
  NOKIT + 'the 2026-27 infobox gives only red socks. The club article says the home shirt has always been red and blue (layout not stated; drawn as halves). '
  'Shorts not stated, drawn blue; the article says the traditional socks are white. Away (traditionally all blue or all red) left out.',
  ['home-kit', 'home-shorts-socks', 'away-kit', 'season-details']),
 ('bel', 'sint-truiden', 'Sint-Truidense VV', 'Sint-Truiden', 'Sint-Truiden', 'STVV', PRESS,
  {'home': kit(P('#FFE500', 'pinstripes', '#0033A0'), '#0033A0', '#FFE500'), 'away': kit(P('#FFFFFF', 'pinstripes', '#000000', sleeves='#000000'), '#000000', '#000000'),
   'third': kit(P('#800020', 'pinstripes', '#000000'), '#800020', '#800020')},
  'Home yellow with thin blue pinstripes, blue shorts and yellow socks. Away white with thin black pinstripes and black raglan sleeves; shorts and socks not stated, drawn black. '
  'Third: the European away shirt, burgundy with black pinstripes; shorts and socks not stated. A teal special kit also exists (not included).', ['away-shorts-socks'], {'initials': 'STV'}),
 ('nor', 'brann', 'SK Brann', 'Brann', 'Bergen', 'Brann', OLD,
  {'home': same('#FF0000'), 'away': same('#000000'), 'third': kit(S('#FFFFFF', trim='#FF0000'), '#FFFFFF', '#FFFFFF')},
  CAL + 'The 2026 home and away kits are not described: ' + OLDBOX.format('2025') + 'home red, away black. '
  'The 2026 third kit is white with red vertical striping on the right chest (Footy Headlines; striping not drawn, shorts and socks not stated).',
  ['home-kit', 'away-kit', 'season-details']),
 ('sco', 'hearts', 'Heart of Midlothian F.C.', 'Heart of Midlothian', 'Edinburgh', 'Hearts', PRESS,
  {'home': kit(S('#601F2E', collar='#FFFFFF'), '#FFFFFF', '#601F2E'), 'away': kit(S('#E8E8E8', trim='#601F2E'), '#601F2E', '#601F2E'),
   'third': kit(S('#003497', sleeves='#000000'), '#000000', '#003497')},
  'Home deep maroon with a white polo collar; away very light grey with maroon collar and cuffs and maroon shorts; third a dark, stealthy colourway with tonal logos '
  '(colours not named: drawn from the 2026-27 infobox base, dark blue with black sleeves). Shade, shorts and socks from the infobox.', [], {'short': 'Hearts', 'initials': 'HEA'}),
 ('kaz', 'kairat', 'FC Kairat', 'Kairat', 'Almaty', None, OLD,
  {'home': kit(S('#FFDD00'), '#000000', '#000000'), 'away': same('#FFFFFF')},
  CAL + NOKIT + OLDBOX.format('2025') + 'home yellow with black shorts and socks, away white.', ['home-kit', 'away-kit', 'season-details']),
 ('tur', 'trabzonspor', 'Trabzonspor', 'Trabzonspor', 'Trabzon', 'Trabzonspor', PRESS,
  {'home': kit(P('#5A1129', 'stripes', '#74B7E6'), '#5A1129', '#5A1129'), 'away': same('#74B7E6'), 'third': same('#6B0F1A')},
  'Home claret and blue in thick stripes; away solid blue; third maroon (a black fourth kit also exists; the infobox shows it as the third). '
  'Shades, home and away shorts and socks from the 2026-27 infobox; third shorts and socks not stated.', []),
 ('rou', 'universitatea-craiova', 'CS Universitatea Craiova', 'Universitatea Craiova', 'Craiova', 'Craiova', PRESS,
  {'home': kit(P('#FFFFFF', 'stripes', '#0044FF'), '#FFFFFF', '#FFFFFF'), 'away': same('#0044FF'), 'third': kit(S('#000000'), '#000000', '#0044FF')},
  'Home white and blue stripes. Away and third are not described: blue away and black third from the 2026-27 infobox. Shorts and socks from the infobox.', [], {'initials': 'UC'}),
 ('lva', 'riga', 'Riga FC', 'Riga', 'Riga', None, OLD,
  {'home': kit(S('#FFFFFF'), '#FFFFFF', '#87CEEB'), 'away': same('#353935')},
  CAL + NOKIT + OLDBOX.format('2024-25') + 'home white (with a light blue stripe template, not drawn) and sky blue socks, away dark grey.', ['home-kit', 'away-kit', 'season-details']),
 ('hrv', 'hajduk-split', 'HNK Hajduk Split', 'Hajduk Split', 'Split', 'Hajduk', PRESS,
  {'home': kit(S('#FFFFFF', trim='#0000DD'), '#0000DD', '#FFFFFF'), 'away': kit(P('#FF0000', 'hoops', '#000080'), '#000080', '#000080')},
  'Home traditional white with red detailing on the left shoulder and blue on the right (not drawn); blue shorts and white socks from the 2026-27 infobox. '
  'Away broad red and navy hoops with off-white details, navy shorts and socks. Third left out: the infobox shows 2025-26.', []),
 ('cze', 'jablonec', 'FK Jablonec', 'Jablonec', 'Jablonec nad Nisou', 'Jablonec', PRESS,
  {'home': kit(S('#0B6121', collar='#FFFFFF'), '#FFFFFF', '#FFFFFF'), 'away': kit(P('#FFFFFF', 'pinstripes', '#0B6121'), '#FFFFFF', '#FFFFFF'), 'third': same('#FF7F00')},
  'Home deep bottle green with white collar and cuffs; away white with subtle green pinstripes; third bright orange. Shorts and socks not stated: home white from the infobox, which shows 2024-25; '
  'away and third matched to the shirt.', ['home-shorts-socks', 'away-shorts-socks']),
 ('dnk', 'nordsjaelland', 'FC Nordsjælland', 'Nordsjælland', 'Farum', 'Nordsjaelland', PRESS,
  {'home': kit(S('#FF0000', trim='#FFDD00'), '#FF0000', '#FF0000'), 'away': kit(S('#000000', trim='#FFDD00'), '#000000', '#000000')},
  'Home red with yellow accents; away black with yellow graphic lines (not drawn) and black shorts and socks. Home shorts and socks from the infobox, which shows 2025-26.', ['home-shorts-socks']),
 ('dnk', 'agf', 'Aarhus Gymnastikforening', 'AGF', 'Aarhus', 'AGF', WIKI,
  {'home': kit(S('#FFFFFF'), '#191C51', '#191C51'), 'away': kit(S('#191C51'), '#FFFFFF', '#191C51'), 'third': kit(P('#E3D5B8', 'pinstripes', '#D6C6A5', collar='#191C51'), '#F3EBD9', '#191C51')},
  'Home white with navy shorts and socks and away navy with white shorts, from the 2026-27 infobox only (no home or away article found). '
  'Third (the European kit, Footy Headlines): sand and cream with tonal pinstripes, a navy polo collar, cream shorts and navy socks.', []),
 ('and', 'inter-escaldes', "Inter Club d'Escaldes", "Inter Club d'Escaldes", 'Escaldes-Engordany', None, OLD,
  {'home': kit(S('#0033FF'), '#000000', '#000000'), 'away': kit(S('#FD6A00'), '#FFFFFF', '#FFFFFF')},
  NOKIT + 'colours from the Wikipedia infobox, which shows maker templates of no stated season: home blue with black shorts and socks, away orange with white shorts and socks.',
  ['home-kit', 'away-kit', 'season-details'], {'short': "Inter d'Escaldes", 'initials': 'IE'}),
 ('che', 'thun', 'FC Thun', 'Thun', 'Thun', 'Thun', PRESS,
  {'home': kit(P('#FF0000', 'halves', '#B0001E'), '#FF0000', '#FF0000'), 'away': kit(P('#000000', 'halves', '#3A3A3A'), '#000000', '#000000')},
  'The European kits worn in this competition: home vibrant red and darker crimson halves with white details; away the same layout in black and charcoal. '
  'Shorts and socks not stated (home red from the infobox, away drawn black). The domestic kits are not described.', ['home-shorts-socks', 'away-shorts-socks']),
 ('bgr', 'cska-sofia', 'PFC CSKA Sofia', 'CSKA Sofia', 'Sofia', 'CSKA Sofia', PRESS,
  {'home': kit(S('#DD0000', trim='#C9A227'), '#DD0000', '#FF0000')},
  'Home predominantly red with gold-edged cuffs (the infobox base shows white sleeves, which the article does not mention; drawn red). Shade, shorts and socks from the 2026-27 infobox. '
  'Away and third articles give no shirt colour: left out.', ['away-kit'], {'initials': 'CSK'}),
 ('ltu', 'kauno-zalgiris', 'FK Kauno Žalgiris', 'Kauno Žalgiris', 'Kaunas', None, OLD,
  {'home': kit(S('#00924F'), '#FFFFFF', '#00924F'), 'away': kit(S('#FFFFFF'), '#00924F', '#FFFFFF')},
  CAL + NOKIT + OLDBOX.format('2025 Puma') + 'home green with white shorts, away white with green shorts.', ['home-kit', 'away-kit', 'season-details'], {'initials': 'KZ'}),
 ('swe', 'mjallby', 'Mjällby AIF', 'Mjällby AIF', 'Hällevik', 'Mjallby', PRESS,
  {'home': kit(S('#FFEE00'), '#000000', '#FFEE00'), 'away': same('#000000')},
  CAL + 'The European kits worn in this competition: traditional yellow first kit and black alternate (Footy Headlines). Shorts and socks not stated: '
  'home from the infobox (2024 kit), away drawn black. The club article gives yellow and black as the club colours.', ['home-shorts-socks', 'away-shorts-socks'], {'short': 'Mjällby', 'initials': 'MAI'}),
 ('geo', 'iberia-1999', 'FC Iberia 1999', 'Iberia 1999', 'Tbilisi', None, OLD,
  {'home': same('#FFFFFF'), 'away': same('#FF0000')},
  NOKIT + OLDBOX.format('2025 Macron') + 'home all white, away all red.', ['home-kit', 'away-kit', 'season-details']),
 ('alb', 'egnatia', 'KF Egnatia', 'Egnatia', 'Rrogozhinë', None, OLD,
  {'home': kit(S('#00792B'), '#000000', '#000000'), 'away': same('#FFFFFF')},
  NOKIT + 'colours from the Wikipedia infobox, which shows maker templates of no stated season: home green with black shorts and socks, away white.',
  ['home-kit', 'away-kit', 'season-details']),
]
LIST = json.load(open(os.path.join(HERE, 'conference-league-teams.json')))  # [cc, wiki title, team id]
def dump(rel, obj):
    p = os.path.join(D, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f: yaml.safe_dump(obj, f, sort_keys=False, allow_unicode=True)
for cid, iso, en, cont in COUNTRIES:
    dump(f'countries/{cid}.yaml', {'id': f'football/country/{cid}', 'iso': iso, 'names': {'en': en}, 'continent': cont, 'confederation': UEFA})
dump('competitions/uefa/conference-league.yaml', COMP)
dump('competitions/uefa/conference-league/2026-27.yaml', {'id': 'football/season/uefa-conference-league-2026-27', 'competition': 'football/competition/uefa/conference-league',
  'season': '2026-27', 'start': '2026-10-15', 'end': '2026-12-17', 'teams': [t[2] for t in LIST],
  'source': {'verified': True, 'url': W + urllib.parse.quote('2026–27_UEFA_Conference_League_league_phase'), 'checked': CHECKED, 'basis': 'wikipedia',
             'note': 'The 36 league-phase teams and its dates (15 October to 17 December 2026) from the Wikipedia league-phase article; knockout rounds not included.'}})
WHITE = ('#FFFFFF',)
for row in C:
    cc, slug, wt, en, city, fhk, basis, kits, note, gaps = row[:10]
    extra = row[10] if len(row) > 10 else {}
    h = kits['home']['shirt']; prim = h['colour']; pat = h.get('pattern')
    if pat == 'band':  # badge keeps the shirt layout; club colours lead with the band colour
        badge = {'shape': 'shield-a', 'pattern': 'band', 'colours': [prim, h['patternColour']]}
        prim, sec = h['patternColour'], prim
    elif pat in ('stripes', 'hoops', 'halves'):
        sec = h['patternColour']
        if prim in WHITE: prim, sec = sec, prim
        badge = {'shape': 'shield-a', 'pattern': pat, 'colours': [prim, sec]}
    else:
        sec = h.get('patternColour') or h.get('sleeves') or h.get('collar') or h.get('trim') or kits['home']['shorts']['colour']
        if sec == prim and 'away' in kits: sec = kits['away']['shirt']['colour']
        if sec == prim: sec = '#000000' if prim == '#FFFFFF' else '#FFFFFF'
        if prim in WHITE: prim, sec = sec, prim
        badge = {'shape': 'shield-a', 'pattern': 'solid', 'colours': [prim]}
    badge['initials'] = extra.get('initials') or initials(en)
    wurl = W + urllib.parse.quote(wt.replace(' ', '_'))
    arts = [FH + a for a in A.get(fhk, [])] if fhk else []
    dump(f'clubs/{cc}/{slug}.yaml', {'id': f'football/club/{cc}/{slug}', 'country': f'football/country/{cc}', 'names': {'en': en}, 'short': extra.get('short', en), 'city': city,
        'colours': {'primary': prim, 'secondary': sec}, 'badge': badge,
        'teams': [{'id': f'football/team/{cc}/{slug}', 'category': 'men', 'names': {'en': en}}],
        'source': {'verified': True, 'url': wurl, 'checked': CHECKED, 'basis': 'wikipedia',
                   'note': 'Name from the 2026-27 Conference League league-phase article, city from the club article. Club colours follow the home kit as sourced. Badge initials are generic, built from the name.'}})
    lead = {WIKI: 'Colours from the Wikipedia kit infobox (base hex values; pattern images not measured), so shades are approximate. ',
            PRESS: 'Kit described by Footy Headlines; hex values approximate the named colours. ', OLD: ''}[basis]
    full = lead + note + (' Footy Headlines: ' + ' ; '.join(arts) if arts else '')
    url = arts[0] if basis == PRESS else wurl
    dump(f'clubs/{cc}/{slug}/kits/2026-27.yaml', {'team': f'football/team/{cc}/{slug}', 'season': '2026-27', 'kits': kits,
        'source': {'verified': True, 'url': url, 'note': full, 'checked': CHECKED, 'basis': 'wikipedia' if basis == OLD else basis, 'gaps': sorted(set(['exact-shades'] + gaps))}})
print('wrote', len(C), 'clubs,', len(COUNTRIES), 'countries,', len(LIST), 'teams in the season')
