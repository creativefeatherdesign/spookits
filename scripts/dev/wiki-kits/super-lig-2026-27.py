# Writes Süper Lig 2026-27 data. Team list from the 2026-27 Süper Lig Wikipedia article (18 clubs).
# Beşiktaş, Fenerbahçe, Galatasaray and Trabzonspor already exist (European league phases) and keep
# their files; this adds the other 14. Kocaelispor and Rizespor colours were measured from their
# 2026-27 infobox pattern images (body only); the rest use base values or Footy Headlines text. Kits from Footy Headlines text (basis press) or the Wikipedia infobox where it
# shows 2026-27 pattern files (basis wikipedia).
# Where neither describes the 2026-27 home kit, the club colours from an older infobox are shown
# with home-kit and season-details gaps.
import os, sys, json, yaml, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
import re
def initials(name):  # like bl_meta.initials, but Turkish letters (ş, ğ, ı, İ) count as letters
    w = re.findall(r'[^\W\d_]+', name)
    return ''.join(x[0] for x in w).upper()[:3] if len(w) > 1 else name[:3].upper()
ROOT = sys.argv[1]; D = os.path.join(ROOT, 'data/football')
CHECKED = '2026-12-16'
W = 'https://en.wikipedia.org/wiki/'; FH = 'https://www.footyheadlines.com'
A = json.load(open(os.path.join(os.path.dirname(__file__), 'super-lig-fh-articles.json')))
def S(c, **k): return {'colour': c, **k}
def kit(shirt, shorts, socks): return {'shirt': shirt, 'shorts': {'colour': shorts}, 'socks': {'colour': socks}}
same = lambda c: kit(S(c), c, c)
P = lambda c, p, k, **x: S(c, pattern=p, patternColour=k, **x)
WIKI, PRESS = 'wikipedia', 'press'
# slug, Wikipedia title, en name, city, FH key, basis, kits, note, extra gaps[, {'badge': [primary, secondary]}]
C = [
 ('alanyaspor', 'Alanyaspor', 'Alanyaspor', 'Alanya', None, WIKI,
  {'home': kit(S('#E67019'), '#1F8633', '#E67019')},
  'No 2026-27 kit description found (no Footy Headlines article). Home shown in the traditional orange and green named in the Wikipedia article, with green shorts and orange socks from the 2024-26 infobox; shirt layout not confirmed. Away left out.', ['home-kit', 'season-details', 'away-kit']),
 ('amed', 'Amed S.F.K.', 'Amed', 'Diyarbakır', None, WIKI,
  {'home': same('#008000'), 'away': same('#000000'), 'third': same('#B01C25')},
  'From the 2026-27 infobox base values: green home, black away and red third, each with matching shorts and socks. Patterns and trim not drawn; no Footy Headlines article.', []),
 ('basaksehir', 'İstanbul Başakşehir F.K.', 'Başakşehir', 'Istanbul', None, WIKI,
  {'home': same('#FF7B0D')},
  'No 2026-27 kit description found. Home shown in the orange named in the Wikipedia article (orange and navy), with the orange shorts and socks of the 2025-26 infobox; shirt layout not confirmed. Away left out.', ['home-kit', 'season-details', 'away-kit'], {'badge': ['#FF7B0D', '#000060']}),
 ('corum', 'Çorum F.K.', 'Çorum', 'Çorum', 'Çorum FK', PRESS,
  {'home': kit(P('#E30613', 'stripes', '#000000'), '#000000', '#000000')},
  'Home classic red and black vertical stripes with matching shorts and socks (Footy Headlines; the shorts and socks colour is not named, drawn black as in the 2025-26 infobox). Away not described: left out.', ['home-shorts-socks', 'away-kit']),
 ('erzurumspor', 'Erzurumspor F.K.', 'Erzurumspor', 'Erzurum', None, WIKI,
  {'home': kit(S('#FFFFFF'), '#FFFFFF', '#0000FF')},
  'No 2026-27 kit description found. Home shown as in the older infobox (white shirt and shorts, blue socks); the article names blue and white as the club colours. Away left out.', ['home-kit', 'season-details', 'away-kit'], {'badge': ['#0044FF', '#FFFFFF']}),
 ('eyupspor', 'Eyüpspor', 'Eyüpspor', 'Istanbul', None, WIKI,
  {'home': same('#FCF366')},
  'No 2026-27 kit description found. Home shown as in the infobox (all yellow; season not stated); the article names purple and yellow as the club colours. Away left out.', ['home-kit', 'season-details', 'away-kit'], {'badge': ['#6600D7', '#FCF366']}),
 ('gaziantep', 'Gaziantep F.K.', 'Gaziantep', 'Gaziantep', 'Gaziantep', PRESS,
  {'home': same('#FF0000'),
   'away': kit(P('#FFFFFF', 'sash', '#E30613', patternColour2='#000000'), '#FFFFFF', '#FFFFFF')},
  'Away white with a red and black diagonal chest band (Footy Headlines); shorts and socks not stated, drawn white as in the 2023-24 infobox. No 2026-27 home description: home shown all red as in the German Wikipedia infobox (season not stated; club colours black, white and red: ' + 'https://de.wikipedia.org/wiki/Gaziantep_FK).', ['home-kit', 'season-details', 'away-shorts-socks']),
 ('genclerbirligi', 'Gençlerbirliği S.K.', 'Gençlerbirliği', 'Ankara', 'Genclerbirligi', PRESS,
  {'home': kit(P('#E30613', 'stripes', '#000000'), '#000000', '#000000')},
  'Footy Headlines lists four 2026-27 shirts without saying which is home: red and black stripes, white with grey accents, black with a red star graphic, and solid red. The striped shirt, in the traditional red and black named in the Wikipedia article, is shown as home; shorts and socks drawn black as in the older infobox. Others left out.', ['home-kit', 'home-shorts-socks', 'away-kit']),
 ('goztepe', 'Göztepe S.K.', 'Göztepe', 'İzmir', 'Göztepe', WIKI,
  {'home': kit(S('#FF0005'), '#000000', '#000000')},
  'The 2026-27 kit article gives no colours. Home shown as in the 2022-23 German Wikipedia infobox (red shirt, black shorts and socks; pattern not drawn). Away left out.', ['home-kit', 'season-details', 'away-kit'], {'url': 'https://de.wikipedia.org/wiki/G%C3%B6ztepe_Izmir'}),
 ('kasimpasa', 'Kasımpaşa S.K.', 'Kasımpaşa', 'Istanbul', None, WIKI,
  {'home': same('#FFFFFF'), 'away': kit(S('#0000FF'), '#000066', '#000066')},
  'No 2026-27 kit description found. Shown as in the infobox (season not stated): white home with a stripe template (not drawn), blue away with navy shorts and socks. The German Wikipedia names blue and white as the club colours.', ['home-kit', 'away-kit', 'season-details'], {'badge': ['#000066', '#FFFFFF']}),
 ('kocaelispor', 'Kocaelispor', 'Kocaelispor', 'İzmit', 'Kocaelispor', WIKI,
  {'home': kit(P('#006000', 'stripes', '#000000'), '#006600', '#006600'),
   'away': kit(S('#F0F0F0', collar='#006000'), '#004400', '#004400'),
   'third': kit(P('#006078', 'pinstripes', '#004848'), '#007783', '#007783')},
  'Measured from the 2026-27 infobox pattern images: home green with jagged black stripes (drawn straight), away white with green trim and a dotted graphic (not drawn), third teal with darker stripes. Shorts and socks from the same infobox. Footy Headlines gives no colours.', []),
 ('konyaspor', 'Konyaspor', 'Konyaspor', 'Konya', 'Konyaspor', WIKI,
  {'home': same('#008250'), 'away': kit(S('#FFFFFF'), '#006030', '#FFFFFF'), 'third': same('#000000')},
  'Home green with crocodile-inspired vertical stripes (not drawn), away white and green with black detailing, third black with silver logos and green details (Footy Headlines); base colours, shorts and socks from the 2026-27 infobox. The checkered fourth kit left out.', []),
 ('rizespor', 'Çaykur Rizespor', 'Rizespor', 'Rize', 'Caykur Rizespor', WIKI,
  {'home': kit(P('#0000D8', 'band', '#006000'), '#008000', '#0000FF'),
   'away': kit(P('#0030D8', 'hoops', '#007800'), '#008000', '#008000'),
   'third': kit(P('#FFFFFF', 'hoops', '#0060A8'), '#008000', '#0000FF')},
  'Measured from the 2026-27 infobox pattern images: home blue with a broad green centre stripe (green side panels not drawn), away blue and green zigzag waves and third white with blue waves (both drawn as hoops). Shorts and socks from the same infobox. Footy Headlines confirms Adidas templates in the traditional blue and green.', []),
 ('samsunspor', 'Samsunspor', 'Samsunspor', 'Samsun', 'Samsunspor', PRESS,
  {'home': kit(P('#FFFFFF', 'stripes', '#E30613', sleeves='#FFFFFF', collar='#E30613'), '#FFFFFF', '#FFFFFF')},
  'Home red vertical stripes over white with plain white sleeves, red cuffs and a red polo collar (Footy Headlines); shorts and socks not stated, drawn white as in the 2025-26 German Wikipedia infobox. Away not found; specials left out.', ['home-shorts-socks', 'away-kit']),
]
def dump(rel, obj):
    p = os.path.join(D, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f: yaml.safe_dump(obj, f, sort_keys=False, allow_unicode=True)
EXISTING = ['besiktas', 'fenerbahce', 'galatasaray', 'trabzonspor']
for e in EXISTING: assert os.path.exists(os.path.join(D, f'clubs/tur/{e}.yaml')), e
dump('competitions/tur/super-lig.yaml', {'id': 'football/competition/tur/super-lig', 'sport': 'football', 'type': 'league', 'tier': 1, 'gender': 'men',
  'country': 'football/country/tur', 'names': {'en': 'Süper Lig', 'tr': 'Süper Lig'}, 'short': 'Süper Lig'})
dump('competitions/tur/super-lig/2026-27.yaml', {'id': 'football/season/tur-super-lig-2026-27', 'competition': 'football/competition/tur/super-lig', 'season': '2026-27',
  'start': '2026-08-14', 'end': '2027-05-23', 'teams': sorted([f'football/team/tur/{s}' for s in EXISTING] + [f'football/team/tur/{c[0]}' for c in C]),
  'source': {'verified': True, 'url': W + urllib.parse.quote('2026–27_Süper_Lig'), 'checked': CHECKED, 'basis': 'wikipedia',
             'note': '18 clubs and dates from the 2026-27 Süper Lig Wikipedia article (stadiums table). The official TFF list was not checked.'}})
WHITE = ('#FFFFFF',)
for row in C:
    slug, wt, en, city, fhk, basis, kits, note, gaps = row[:9]
    h = kits['home']['shirt']; prim = h['colour']; pat = h.get('pattern')
    if pat == 'stripes':
        sec = h['patternColour']
        if prim in WHITE: prim, sec = sec, prim
        badge = {'shape': 'shield-a', 'pattern': 'stripes', 'colours': [prim, sec]}
    elif pat == 'band':  # shirt colour with a broad centre band; the band colour leads
        sec = prim; prim = h['patternColour']
        badge = {'shape': 'shield-a', 'pattern': 'band', 'colours': [sec, prim]}
    else:
        sec = h.get('sleeves') or kits['home']['shorts']['colour']
        if sec == prim and 'away' in kits: sec = kits['away']['shirt']['colour']
        if sec == prim: sec = '#000000' if prim == '#FFFFFF' else '#FFFFFF'
        if prim in WHITE: prim, sec = sec, prim
        badge = {'shape': 'shield-a', 'pattern': 'solid', 'colours': [prim]}
    ov = row[9] if len(row) > 9 else {}
    if 'badge' in ov:  # kits without a usable shirt colour: use the club colours the article names
        prim, sec = ov['badge']; badge = {'shape': 'shield-a', 'pattern': 'solid', 'colours': [prim]}
    badge['initials'] = initials(en)
    wurl = W + urllib.parse.quote(wt.replace(' ', '_'))
    arts = [FH + a for a in A.get(fhk, [])] if fhk else []
    dump(f'clubs/tur/{slug}.yaml', {'id': f'football/club/tur/{slug}', 'country': 'football/country/tur', 'names': {'en': en}, 'short': en, 'city': city,
        'colours': {'primary': prim, 'secondary': sec}, 'badge': badge,
        'teams': [{'id': f'football/team/tur/{slug}', 'category': 'men', 'names': {'en': en}}],
        'source': {'verified': True, 'url': wurl, 'checked': CHECKED, 'basis': 'wikipedia',
                   'note': 'Name and city from the 2026-27 Süper Lig Wikipedia article; club colours follow the home kit as sourced. Badge initials are generic, built from the name.'}})
    lead = ('Colours from the Wikipedia kit infobox, so shades are approximate. ' if basis == WIKI
            else 'Kit described by Footy Headlines; hex values approximate the named colours. ')
    full = lead + note + (' Footy Headlines: ' + ' ; '.join(arts) if arts else '')
    url = ov.get('url') or (wurl if basis == WIKI else arts[0])
    dump(f'clubs/tur/{slug}/kits/2026-27.yaml', {'team': f'football/team/tur/{slug}', 'season': '2026-27', 'kits': kits,
        'source': {'verified': True, 'url': url, 'note': full, 'checked': CHECKED, 'basis': basis, 'gaps': sorted(set(['exact-shades'] + gaps))}})
print('wrote', len(C), 'clubs')
