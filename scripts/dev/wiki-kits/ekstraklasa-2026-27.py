# Writes Ekstraklasa 2026-27 data. Team list from the 2026-27 Ekstraklasa Wikipedia article (18 clubs).
# Jagiellonia and Lech Poznań already exist (European league phases) and keep their files; this adds the
# other 16. Colours come from Footy Headlines text where it names them, else from the 2026-27 infoboxes
# (base colours only: the pattern images were not checked).
import os, sys, json, yaml, urllib.parse, re
def initials(name):  # any Unicode letter counts
    w = re.findall(r'[^\W\d_]+', name)
    return ''.join(x[0] for x in w).upper()[:3] if len(w) > 1 else name[:3].upper()
ROOT = sys.argv[1]; D = os.path.join(ROOT, 'data/football')
CHECKED = '2026-12-16'
W = 'https://en.wikipedia.org/wiki/'; FH = 'https://www.footyheadlines.com'
A = json.load(open(os.path.join(os.path.dirname(__file__), 'ekstraklasa-fh-articles.json')))
def S(c, **k): return {'colour': c, **k}
def kit(shirt, shorts, socks): return {'shirt': shirt, 'shorts': {'colour': shorts}, 'socks': {'colour': socks}}
same = lambda c: kit(S(c), c, c)
P = lambda c, p, k, **x: S(c, pattern=p, patternColour=k, **x)
WIKI, PRESS = 'wikipedia', 'press'
OLD = ['home-kit', 'away-kit', 'season-details']
# slug, Wikipedia title, en name, city, FH key, basis, kits, note, extra gaps[, {'badge': [primary, secondary], 'url': ...}]
H = " Home shirt checked against the Wikipedia kit image (2026-12-17); the away shirt image was not checked (Wikimedia rate limit), so any away graphic is not drawn."
NP = " Shirt pattern images not checked (Wikimedia rate limit), so any graphic is not drawn."
C = [
 ('cracovia', 'KS Cracovia', 'Cracovia', 'Kraków', 'Cracovia', PRESS,
  {'home': kit(P('#FFFFFF', 'stripes', '#E30613'), '#000000', '#000000'), 'away': same('#000000')},
  'Home in the traditional white and red stripes (Footy Headlines); shorts and socks, and the all black away, from the 2026-27 infobox. The light blue third is a one-match tribute shirt: left out.', ['away-kit']),
 ('gks-katowice', 'GKS Katowice', 'GKS Katowice', 'Katowice', 'Katowice', PRESS,
  {'home': kit(P('#FFEE00', 'pinstripes', '#A89A00', collar='#000000'), '#000000', '#FFEE00'),
   'away': kit(S('#00502B', collar='#FFEE00'), '#000000', '#00502B'),
   'third': kit(S('#7A1F2B'), '#000000', '#7A1F2B')},
  'Away dark green with yellow collar, cuffs and shoulder piping; third burgundy with an embossed rose pattern (not drawn) and yellow accents (Footy Headlines; the infobox shows the third as red). Home yellow with thin darker yellow pinstripes and a black collar (2026-27 infobox and its kit image), and all shorts and socks from the infobox; third socks drawn to match the shirt.' + H, ['home-kit']),
 ('gornik-zabrze', 'Górnik Zabrze', 'Górnik Zabrze', 'Zabrze', 'Górnik Zabrze', WIKI,
  {'home': same('#FFFFFF'), 'away': same('#000000')},
  'Base colours from the 2026-27 infobox: all white home, all black away. Footy Headlines confirms both kits (away black and high-vis red; the red is not drawn) but gives no home colours. The Barbórka shirt is a one-match special: left out. The home kit image shows plain white with small red and blue side trim (not drawn).' + H, [], {'badge': ['#000000', '#FFFFFF']}),
 ('korona-kielce', 'Korona Kielce', 'Korona Kielce', 'Kielce', None, WIKI,
  {'home': kit(S('#FFEE00'), '#FFEE00', '#FF0000'), 'away': same('#000000')},
  'No 2026-27 kit colours found (Footy Headlines covers the away kit but names no colours). Shown as in the 2025-26 infobox: yellow with yellow shorts and red socks; black away.', ['home-kit', 'away-kit', 'season-details']),
 ('legia-warsaw', 'Legia Warsaw', 'Legia Warsaw', 'Warsaw', 'Legia Warsaw', PRESS,
  {'home': kit(P('#FFFFFF', 'pinstripes', '#000000', collar='#000000'), '#000000', '#000000'),
   'away': kit(P('#00842C', 'pinstripes', '#FFFFFF', collar='#FFFFFF'), '#00842C', '#00842C'),
   'third': kit(P('#005430', 'hoops', '#000000', collar='#000000'), '#000000', '#000000')},
  'Home white with fine dark pinstripes and a black polo collar (gold accents not drawn); away green with white pinstripes, white polo collar and cuffs; third dark green and black hoops with dark green long sleeves and a black collar (Footy Headlines). Home and third shorts and socks from the 2026-27 infobox; away socks green, away shorts not given (drawn green).', ['away-shorts-socks'], {'badge': ['#00842C', '#FFFFFF']}),
 ('motor-lublin', 'Motor Lublin', 'Motor Lublin', 'Lublin', 'Motor Lublin', WIKI,
  {'home': kit(S('#F8CB50'), '#FFFFFF', '#FFFFFF'), 'away': same('#FFFFFF')},
  'Footy Headlines confirms a home kit in the club colours (not named) and a primarily white away. Home shown as in the 2025-26 infobox (gold-yellow with white shorts and socks); away shorts and socks not given, drawn white.', ['home-kit', 'away-shorts-socks']),
 ('piast-gliwice', 'Piast Gliwice', 'Piast Gliwice', 'Gliwice', None, WIKI,
  {'home': kit(S('#0000FF'), '#FF0000', '#FF0000'), 'away': same('#000000')},
  'Base colours from the 2026-27 infobox: blue with red shorts and socks; all black away.' + NP, []),
 ('pogon-szczecin', 'Pogoń Szczecin', 'Pogoń Szczecin', 'Szczecin', 'Pogon Szczecin', WIKI,
  {'home': kit(P('#000423', 'band', '#88001B'), '#88001B', '#88001B'), 'away': same('#FFFFFF'), 'third': same('#004F4D')},
  'Base colours from the 2026-27 infobox: navy with a wide burgundy centre panel (kit image), burgundy shorts and socks; all white away ("Royal Baltic"); emerald green third ("Vert Émeraude", confirmed by Footy Headlines).' + H, []),
 ('radomiak-radom', 'Radomiak Radom', 'Radomiak Radom', 'Radom', 'Radomiak Radom', WIKI,
  {'home': same('#008020'), 'third': same('#6E00AA')},
  'Base colours from the 2026-27 infobox: all green home; purple third (confirmed by Footy Headlines). The infobox shows no away kit. The home kit image shows a tonal darker green pinstripe (not drawn).' + H, ['away-kit'], {'badge': ['#008020', '#FFFFFF']}),
 ('rakow-czestochowa', 'Raków Częstochowa', 'Raków Częstochowa', 'Częstochowa', 'Rakow Czestochowa', WIKI,
  {'home': kit(P('#FF0000', 'halves', '#0000FF'), '#0000FF', '#FF0000'), 'away': same('#FFFFFF')},
  'Base colours from the 2026-27 infobox: red and blue halves (kit image) with blue shorts and red socks; all white away. Footy Headlines confirms both kits but names no colours. The infobox third is still 2025-26: left out.' + H, []),
 ('slask-wroclaw', 'Śląsk Wrocław', 'Śląsk Wrocław', 'Wrocław', 'Slask Wroclaw', PRESS,
  {'home': kit(S('#004A34'), '#003423', '#004A34'), 'away': same('#FFFFFF'),
   'third': kit(S('#D8BA92'), '#003423', '#004A34')},
  'Home traditional green with gold accents and a split pattern (not drawn); away white with gold logos and red and green details; third satin gold with dark green cuffs (Footy Headlines). Home and third shorts and socks from the 2026-27 infobox; away shorts and socks not given, drawn white.', ['away-shorts-socks']),
 ('widzew-lodz', 'Widzew Łódź', 'Widzew Łódź', 'Łódź', None, WIKI,
  {'home': same('#FF0000'), 'away': kit(S('#FFFFFF'), '#FF0000', '#FF0000'), 'third': same('#000000')},
  'Base colours from the 2026-27 infobox: all red home; white away with red shorts and socks; all black third. No Footy Headlines article.' + NP, []),
 ('wieczysta-krakow', 'Wieczysta Kraków', 'Wieczysta Kraków', 'Kraków', None, WIKI,
  {'home': same('#FFEF00'), 'away': same('#FFFFFF')},
  'Base colours from the 2026-27 infobox: all yellow home, all white away. No Footy Headlines article.' + NP, []),
 ('wisla-krakow', 'Wisła Kraków', 'Wisła Kraków', 'Kraków', 'Wisla Krakow', PRESS,
  {'home': kit(S('#FF0000'), '#FFFFFF', '#FF0000'), 'away': same('#FFFFFF'), 'third': kit(S('#0047AB', collar='#FFFFFF'), '#0047AB', '#0047AB')},
  'Home red with white details, a subtle diagonal sash of 1906 text (not drawn), white shorts and red socks; away white with a tonal star pattern and gold trim (not drawn); third blue ("Niebieska, Wiślacka") with a white polo collar (Footy Headlines). Away shorts and socks from the 2026-27 infobox; third shorts and socks not given, drawn blue. The 120th anniversary shirt is a special: left out.', []),
 ('wisla-plock', 'Wisła Płock', 'Wisła Płock', 'Płock', None, WIKI,
  {'home': same('#0000FF'), 'away': kit(S('#FFFFFF'), '#FFFFFF', '#87CEEB')},
  'Base colours from the 2026-27 infobox: all blue home; white away with sky blue socks. No Footy Headlines article.' + NP, []),
 ('zaglebie-lubin', 'Zagłębie Lubin', 'Zagłębie Lubin', 'Lubin', None, WIKI,
  {'home': same('#FF6600'), 'away': same('#B0B0B0'), 'third': same('#000000')},
  'Base colours from the infobox, whose patterns are named for 2026-27: all orange home, all grey away, all black third. No Footy Headlines article. The home kit image shows a tonal darker orange crackle print (not drawn).' + H, []),
]
def dump(rel, obj):
    p = os.path.join(D, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f: yaml.safe_dump(obj, f, sort_keys=False, allow_unicode=True)
EXISTING = ['jagiellonia', 'lech-poznan']
for e in EXISTING: assert os.path.exists(os.path.join(D, f'clubs/pol/{e}.yaml')), e
dump('competitions/pol/ekstraklasa.yaml', {'id': 'football/competition/pol/ekstraklasa', 'sport': 'football', 'type': 'league', 'tier': 1, 'gender': 'men',
  'country': 'football/country/pol', 'names': {'en': 'Ekstraklasa'}, 'short': 'Ekstraklasa'})
dump('competitions/pol/ekstraklasa/2026-27.yaml', {'id': 'football/season/pol-ekstraklasa-2026-27', 'competition': 'football/competition/pol/ekstraklasa', 'season': '2026-27',
  'start': '2026-07-24', 'end': '2027-05-22', 'teams': sorted([f'football/team/pol/{s}' for s in EXISTING] + [f'football/team/pol/{c[0]}' for c in C]),
  'source': {'verified': True, 'url': W + urllib.parse.quote('2026–27_Ekstraklasa'), 'checked': CHECKED, 'basis': 'wikipedia',
             'note': '18 clubs and dates from the 2026-27 Ekstraklasa Wikipedia article (stadiums table). The official ekstraklasa.org list was not checked.'}})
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
    dump(f'clubs/pol/{slug}.yaml', {'id': f'football/club/pol/{slug}', 'country': 'football/country/pol', 'names': {'en': en}, 'short': en, 'city': city,
        'colours': {'primary': prim, 'secondary': sec}, 'badge': badge,
        'teams': [{'id': f'football/team/pol/{slug}', 'category': 'men', 'names': {'en': en}}],
        'source': {'verified': True, 'url': wurl, 'checked': CHECKED, 'basis': 'wikipedia',
                   'note': 'Name and city from the 2026-27 Ekstraklasa Wikipedia article; club colours follow the kits as sourced. Badge initials are generic, built from the name.'}})
    lead = ('Colours from the Wikipedia kit infobox, so shades are approximate. ' if basis == WIKI
            else 'Kit described by Footy Headlines; hex values approximate the named colours. ')
    full = lead + note + (' Footy Headlines: ' + ' ; '.join(arts) if arts else '')
    url = ov.get('url') or (wurl if basis == WIKI else arts[0])
    dump(f'clubs/pol/{slug}/kits/2026-27.yaml', {'team': f'football/team/pol/{slug}', 'season': '2026-27', 'kits': kits,
        'source': {'verified': True, 'url': url, 'note': full, 'checked': CHECKED, 'basis': basis, 'gaps': sorted(set(['exact-shades'] + gaps + (['main-pattern'] if 'not checked' in note or 'could not be checked' in note else [])))}})
print('wrote', len(C), 'clubs')
