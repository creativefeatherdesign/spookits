# Writes Saudi Pro League 2026-27 data. Where a club's Wikipedia infobox (English, or German for Al-Hilal,
# Abha and Neom) shows the 2026-27 kits, its base hex values are used, checked against Footy Headlines text;
# the pattern images were not measured (upload.wikimedia.org kept answering 429). Otherwise the kit comes
# from Footy Headlines text (basis press) and hex values only approximate the named colours. Six clubs have
# no readable 2026-27 description: their home kit shows club colours from an older infobox (home-kit gap).
import os, sys, json, yaml, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from bl_meta import initials
ROOT = sys.argv[1]; D = os.path.join(ROOT, 'data/football')
CHECKED = '2026-12-15'
W = 'https://en.wikipedia.org/wiki/'; WDE = 'https://de.wikipedia.org/wiki/'; FH = 'https://www.footyheadlines.com'
A = json.load(open(os.path.join(os.path.dirname(__file__), 'saudipro-fh-articles.json')))
def S(c, **k): return {'colour': c, **k}
def kit(shirt, shorts, socks): return {'shirt': shirt, 'shorts': {'colour': shorts}, 'socks': {'colour': socks}}
same = lambda c: kit(S(c), c, c)
P = lambda c, p, k, **x: S(c, pattern=p, patternColour=k, **x)
WIKI, PRESS, OLD = 'wikipedia', 'press', 'old'
NOFH = ('No 2026-27 colour description could be read: Footy Headlines lists the kits but links only to Football Kit Archive, '
        'which serves a bot check, and web search found none. Home shown in club colours from the infobox, which still shows an older season.')
OLDW = ' Base colour from the {} Wikipedia infobox, whose kits are older; the English one has pattern images only.'
# slug, Wikipedia page (url), en name, city, FH key, basis, kits, note, extra gaps
C = [
 ('abha', W + 'Abha_Club', 'Abha', 'Abha', 'Abha', PRESS,
  {'home': same('#FFFFFF'), 'third': same('#7B3FA0')},
  'Home white with a blue and red chevron band across the chest (not drawn) and white sleeves; the German Wikipedia infobox has the 2026-27 home shirt in white. '
  'Third purple with a darker purple graphic (not drawn) and purple shorts. Shorts and socks for home and third socks not stated, matched to the shirt. Away not described: left out.',
  ['home-shorts-socks', 'away-kit']),
 ('al-ahli', W + 'Al-Ahli_Saudi_FC', 'Al-Ahli', 'Jeddah', 'Al-Ahli', WIKI,
  {'home': kit(S('#008456', sleeves='#FFFFFF'), '#FFFFFF', '#008456'), 'away': kit(S('#F5F3E8', sleeves='#008456'), '#008456', '#008456'), 'third': same('#87CEEB')},
  'Home green with a scale-like texture (not drawn) and white raglan sleeves. Away off-white with faint pinstripes (not drawn), deep green sleeves and gold details. '
  'Third light sky blue with a water-inspired graphic and green trim (Footy Headlines, matching the infobox).', []),
 ('al-diriyah', W + 'Diriyah_Club', 'Al-Diriyah', 'Diriyah', 'Al-Diriyah', PRESS,
  {'home': kit(S('#FFFFFF', trim='#00563F'), '#FFFFFF', '#FFFFFF'), 'away': same('#00563F')},
  'Home white with dark green and gold trim and a tonal chevron pattern; away deep green with gold details and tonal stripes (not drawn). '
  'Shorts and socks not stated, matched to the shirt. The tan "Historic" special kit is not a home, away or third kit: left out.',
  ['home-shorts-socks', 'away-shorts-socks']),
 ('al-ettifaq', W + 'Al-Ettifaq_Club', 'Al-Ettifaq', 'Dammam', 'Al-Ettifaq', PRESS,
  {'home': kit(S('#006B3C'), '#FFFFFF', '#FF0000'), 'away': kit(S('#FF0000', trim='#006B3C'), '#006B3C', '#FF0000')},
  'Home green with a tonal wavy pattern (not drawn), white shorts and red socks; away red with green trim (Footy Headlines leak and release). '
  'Shades and away shorts and socks from the older infobox kit.', ['away-shorts-socks']),
 ('al-faisaly', W + 'Al_Faisaly_FC', 'Al-Faisaly', 'Harmah', None, OLD,
  {'home': same('#600020')}, NOFH, ['home-kit', 'away-kit', 'season-details']),
 ('al-fateh', 'https://it.wikipedia.org/wiki/Al-Fateh_Saudi_Club', 'Al-Fateh', 'Al-Mubarraz', None, OLD,
  {'home': same('#0434B1')}, NOFH + ' Club colour blue (hex from the Italian Wikipedia infobox colour swatch; the infobox kits have pattern images only).', ['home-kit', 'away-kit', 'season-details']),
 ('al-fayha', W + 'Al-Fayha_Club', 'Al-Fayha', 'Majmaah', 'Al-Fayha', PRESS,
  {'home': kit(S('#F36532', trim='#000040'), '#F36532', '#F36532'), 'away': kit(S('#FFFFFF', trim='#F36532'), '#FFFFFF', '#FFFFFF'),
   'third': kit(S('#000080', trim='#87CEEB'), '#000080', '#000080')},
  'Home orange with navy cuff patterning; away white with orange side panels (not drawn) and orange trims; third deep blue with sky blue collar and cuffs (Footy Headlines). '
  'Orange shade from the older infobox. Shorts and socks not stated, matched to the shirt.', ['home-shorts-socks', 'away-shorts-socks']),
 ('al-hazem', WDE + 'Al-Hazem', 'Al-Hazem', 'Ar Rass', None, OLD,
  {'home': same('#FAEB20')}, NOFH + OLDW.format('German'), ['home-kit', 'away-kit', 'season-details']),
 ('al-hilal', WDE + urllib.parse.quote('Al-Hilal_(Saudi-Arabien)'), 'Al-Hilal', 'Riyadh', 'Al-Hilal', WIKI,
  {'home': same('#0839C3'), 'away': kit(S('#FFFFFF', trim='#000040'), '#FFFFFF', '#FFFFFF'), 'third': same('#000040')},
  'Home "Blue Intense" with a tonal wavy dune graphic (not drawn) and silver logos; base colour from the German Wikipedia 2026-27 kit (the English infobox still shows 2025-26). '
  'Away white with a light blue swirl (not drawn) and navy details; third deep navy with navy shorts and socks (Footy Headlines).', ['away-shorts-socks']),
 ('al-ittihad', W + 'Al-Ittihad_Club_(Jeddah)', 'Al-Ittihad', 'Jeddah', 'Al-Ittihad', WIKI,
  {'home': kit(S('#FFDD00'), '#000000', '#000000'), 'away': kit(S('#D3D3D3', trim='#000000'), '#D3D3D3', '#D3D3D3'), 'third': same('#000000')},
  'Home yellow with two vertical stripes and a claw design (not drawn), black shorts and socks. Away light grey with black trim; third black with light grey trim and gold branding, '
  'black shorts and socks (Footy Headlines).', ['away-shorts-socks']),
 ('al-khaleej', W + 'Al-Khaleej_FC', 'Al-Khaleej', 'Saihat', None, OLD,
  {'home': same('#FFFF00')}, NOFH, ['home-kit', 'away-kit', 'season-details']),
 ('al-kholood', W + 'Al-Kholood_Club', 'Al-Kholood', 'Ar Rass', 'Al-Kholood', PRESS,
  {'home': kit(S('#8B0000', trim='#FFFFFF'), '#8B0000', '#8B0000'), 'away': kit(S('#FFFFFF', sleeves='#00563F'), '#FFFFFF', '#FFFFFF'), 'third': same('#000000')},
  'Home deep red with a tonal zig-zag graphic (not drawn) and white trim; away white with deep green raglan sleeves; third black with dark green geometric patterns, '
  'black shorts and socks (Footy Headlines). Home and away shorts and socks not stated, matched to the shirt.', ['home-shorts-socks', 'away-shorts-socks']),
 ('al-nassr', W + 'Al-Nassr_FC', 'Al-Nassr', 'Riyadh', 'Al-Nassr', WIKI,
  {'home': kit(S('#FFFF00'), '#000044', '#FFFF00'), 'away': same('#00122C'), 'third': same('#F5F3E8')},
  'Home yellow with patterned collar and cuffs, navy shorts and yellow socks. Away deep navy with pale yellow accents. '
  'Third off-white with subtle ornamental stripes and gold details (not drawn), off-white shorts and socks (Footy Headlines).', ['away-shorts-socks']),
 ('al-qadsiah', W + 'Al_Qadsiah_FC', 'Al-Qadsiah', 'Khobar', 'Al-Qadsiah', WIKI,
  {'home': same('#FC1C14'), 'away': same('#FFFFFF'), 'third': kit(P('#000055', 'pinstripes', '#FC1C14', sleeves='#FC1C14'), '#000055', '#000055')},
  'Home red (with yellow, per Footy Headlines); away white and red. Third dark navy with thin red pinstripes and red sleeves (Footy Headlines); navy socks from the infobox.',
  ['home-shorts-socks', 'away-shorts-socks']),
 ('al-riyadh', W + 'Al-Riyadh_SC', 'Al-Riyadh', 'Riyadh', None, OLD,
  {'home': kit(P('#FF0000', 'stripes', '#000000'), '#000000', '#FF0000')}, NOFH, ['home-kit', 'away-kit', 'season-details']),
 ('al-shabab', W + 'Al_Shabab_Club', 'Al-Shabab', 'Riyadh', 'Al-Shabab', PRESS,
  {'home': kit(P('#FFFFFF', 'stripes', '#000000', collar='#000000'), '#FFFFFF', '#FFFFFF'), 'away': kit(S('#000000', trim='#C9A227'), '#000000', '#000000')},
  'Home bold black and white vertical stripes with a black collar; away black with gold details and a subtle graphic (Footy Headlines). Shorts and socks not stated, matched to the shirt.',
  ['home-shorts-socks', 'away-shorts-socks']),
 ('al-taawoun', WDE + 'Al-Taawoun', 'Al-Taawoun', 'Buraidah', None, OLD,
  {'home': same('#FDCF17')}, NOFH + OLDW.format('German'), ['home-kit', 'away-kit', 'season-details']),
 ('neom', W + 'Neom_SC', 'Neom', 'Tabuk', 'Neom', WIKI,
  {'home': kit(S('#334CEB', trim='#FFFFFF'), '#0000DE', '#0000DD'), 'away': kit(S('#FFFFFF', trim='#0000DE'), '#FFFFFF', '#FFFFFF')},
  'Home vibrant blue with a pixelated pattern (not drawn) and white accents; away white with light blue wavy horizontal stripes (not drawn) and blue trim (Footy Headlines). '
  'Base colours from the German Wikipedia 2026-27 kits (the English infobox still shows an older season).', []),
]
def dump(rel, obj):
    p = os.path.join(D, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f: yaml.safe_dump(obj, f, sort_keys=False, allow_unicode=True)
dump('countries/sau.yaml', {'id': 'football/country/sau', 'iso': 'sa', 'names': {'en': 'Saudi Arabia'}, 'continent': 'asia', 'confederation': 'football/confederation/afc'})
dump('competitions/sau/saudi-pro-league.yaml', {'id': 'football/competition/sau/saudi-pro-league', 'sport': 'football', 'type': 'league', 'tier': 1, 'gender': 'men',
  'country': 'football/country/sau', 'names': {'en': 'Saudi Pro League', 'ar': 'دوري روشن السعودي'}, 'short': 'Saudi Pro League'})
dump('competitions/sau/saudi-pro-league/2026-27.yaml', {'id': 'football/season/sau-saudi-pro-league-2026-27', 'competition': 'football/competition/sau/saudi-pro-league', 'season': '2026-27',
  'start': '2026-08-13', 'end': '2027-05-29', 'teams': [f'football/team/sau/{c[0]}' for c in C],
  'source': {'verified': True, 'url': W + urllib.parse.quote('2026–27_Saudi_Pro_League'), 'checked': CHECKED, 'basis': 'wikipedia',
             'note': '18 clubs, cities and dates from the 2026-27 Saudi Pro League Wikipedia article (Arabic league name from its infobox). The league\'s own site was not checked.'}})
WHITE = ('#FFFFFF',)
for slug, wurl, en, city, fhk, basis, kits, note, gaps in C:
    h = kits['home']['shirt']; prim = h['colour']; pat = h.get('pattern')
    if pat in ('stripes', 'hoops'):
        sec = h['patternColour']
        if prim in WHITE: prim, sec = sec, prim
        badge = {'shape': 'shield-a', 'pattern': pat, 'colours': [prim, sec]}
    else:
        sec = h.get('sleeves') or h.get('trim') or h.get('patternColour') or kits['home']['shorts']['colour']
        if sec == prim and 'away' in kits: sec = kits['away']['shirt']['colour']
        if sec == prim and 'third' in kits: sec = kits['third']['shirt']['colour']
        if sec == prim: sec = '#000000' if prim == '#FFFFFF' else '#FFFFFF'
        if prim in WHITE: prim, sec = sec, prim
        badge = {'shape': 'shield-a', 'pattern': 'solid', 'colours': [prim]}
    badge['initials'] = initials(en.removeprefix('Al-'))
    arts = [FH + a for a in A.get(fhk, [])] if fhk else []
    dump(f'clubs/sau/{slug}.yaml', {'id': f'football/club/sau/{slug}', 'country': 'football/country/sau', 'names': {'en': en}, 'short': en, 'city': city,
        'colours': {'primary': prim, 'secondary': sec}, 'badge': badge,
        'teams': [{'id': f'football/team/sau/{slug}', 'category': 'men', 'names': {'en': en}}],
        'source': {'verified': True, 'url': W + urllib.parse.quote('2026–27_Saudi_Pro_League'), 'checked': CHECKED, 'basis': 'wikipedia',
                   'note': 'Name and city from the 2026-27 Saudi Pro League Wikipedia article; club colours follow the home kit as sourced. Badge initials are generic, built from the name.'}})
    lead = {WIKI: 'Colours from the Wikipedia 2026-27 kit infobox (base hex values; pattern images not measured), checked against Footy Headlines, so shades are approximate. ',
            PRESS: 'Kit described by Footy Headlines; hex values approximate the named colours. ',
            OLD: ''}[basis]
    full = lead + note + (' Footy Headlines: ' + ' ; '.join(arts) if arts else '')
    url = arts[0] if basis == PRESS else wurl
    dump(f'clubs/sau/{slug}/kits/2026-27.yaml', {'team': f'football/team/sau/{slug}', 'season': '2026-27', 'kits': kits,
        'source': {'verified': True, 'url': url, 'note': full, 'checked': CHECKED, 'basis': 'press' if basis == PRESS else 'wikipedia',
                   'gaps': sorted(set(['exact-shades'] + gaps))}})
print('wrote', len(C), 'clubs')
