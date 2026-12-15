# Writes Liga Portugal (Primeira Liga) 2026-27 data. Where a club's Wikipedia infobox shows 2026-27
# pattern files, colours are measured from them; where it still shows an older season, the kit comes
# from Footy Headlines text (basis press) and hex values only approximate the named colours.
import os, sys, json, yaml, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from bl_meta import initials
ROOT = sys.argv[1]; D = os.path.join(ROOT, 'data/football')
CHECKED = '2026-12-15'
W = 'https://en.wikipedia.org/wiki/'; FH = 'https://www.footyheadlines.com'
A = json.load(open(os.path.join(os.path.dirname(__file__), 'ligaportugal-fh-articles.json')))
def S(c, **k): return {'colour': c, **k}
def kit(shirt, shorts, socks): return {'shirt': shirt, 'shorts': {'colour': shorts}, 'socks': {'colour': socks}}
same = lambda c: kit(S(c), c, c)
P = lambda c, p, k, **x: S(c, pattern=p, patternColour=k, **x)
WIKI, PRESS = 'wikipedia', 'press'
# slug, Wikipedia title, en name, city, FH key, basis, kits, note, extra gaps
C = [
 ('academico-de-viseu', 'Académico de Viseu F.C.', 'Académico de Viseu', 'Viseu', 'Académico de Viseu', PRESS,
  {'home': same('#000000'), 'away': same('#FFFFFF')},
  'Home all black with white collar and cuffs; away white with burgundy and black trim (Footy Headlines; the infobox shows a generic template). Shorts and socks not stated, matched to the shirt. Third (wine burgundy) left out: no colour value.', ['home-shorts-socks', 'away-shorts-socks']),
 ('alverca', 'F.C. Alverca', 'Alverca', 'Alverca do Ribatejo', 'Alverca', PRESS,
  {'home': same('#FFFFFF'), 'away': same('#0000FF'), 'third': kit(S('#2B2B2B'), '#000000', '#000000')},
  'Home white with a red vertical stripe on the left bordered in blue; away the inverse in blue (Footy Headlines; single stripe not drawn). The 2026-27 infobox has the same two shirts but labels the blue one as home. Third black and anthracite with horizontal striping (not drawn).', ['exact-shades']),
 ('arouca', 'F.C. Arouca', 'Arouca', 'Arouca', 'Arouca', PRESS,
  {'home': kit(S('#FFFF00'), '#002244', '#FFFF00'), 'third': same('#000000')},
  'Home yellow with navy accents, dark navy shorts and yellow socks. Third black with white trim, black shorts and socks (Footy Headlines). Shades from the infobox, which does not name a season. Away not described: left out.', []),
 ('benfica', 'S.L. Benfica', 'Benfica', 'Lisbon', 'Benfica', WIKI,
  {'home': kit(S('#FE0000'), '#FFFFFF', '#FE0000'), 'away': same('#FFFFFF'), 'third': same('#000000')},
  'Home red with white details. Away white with red collar, cuffs and stripes (Footy Headlines leak, matching the infobox). Third black with a pink and red spray-paint graphic (not drawn).', ['away-shorts-socks']),
 ('braga', 'S.C. Braga', 'Braga', 'Braga', 'Braga', WIKI,
  {'home': kit(S('#FF0000', sleeves='#FFFFFF'), '#FFFFFF', '#FF0000')},
  'Home red body with white sleeves. Away (turquoise and petrol blue) and third (burgundy) left out: the infobox still shows 2025-26 kits and Footy Headlines gives no colour values.', ['away-kit']),
 ('casa-pia', 'Casa Pia A.C.', 'Casa Pia', 'Lisbon', 'Casa Pia', WIKI,
  {'home': same('#000000'), 'away': same('#FFFFFF')},
  'Home black and away white with red trim. Third (red and light blue hoops) left out: no colour values in the infobox.', ['home-shorts-socks', 'away-shorts-socks']),
 ('estoril-praia', 'G.D. Estoril Praia', 'Estoril Praia', 'Estoril', 'Estoril', PRESS,
  {'home': kit(P('#FFE000', 'pinstripes', '#FFFFFF'), '#0033FF', '#0033FF')},
  'Home yellow with white pinstripes and blue crest (Footy Headlines). Shades and blue shorts and socks from the older infobox kit. Away (grey with blue-green sea pattern) left out: no colour values.', ['home-shorts-socks', 'away-kit']),
 ('estrela-da-amadora', 'C.F. Estrela da Amadora', 'Estrela da Amadora', 'Amadora', 'Estrela da Amadora', WIKI,
  {'home': kit(P('#006633', 'stripes', '#600020', sleeves='#600020'), '#FFFFFF', '#FFFFFF'), 'away': same('#FFFFFF')},
  'Home green and maroon vertical stripes separated by thin white lines, maroon sleeves. Away white with a green and maroon stripe on the left chest (not drawn). Third (sky blue with a green chest block) left out: no colour values.', ['home-shorts-socks', 'away-shorts-socks']),
 ('famalicao', 'F.C. Famalicão', 'Famalicão', 'Vila Nova de Famalicão', 'Famalicão', WIKI,
  {'home': same('#FFFFFF')},
  'No 2026-27 home or away description found (the Footy Headlines kits article has no text; web search found none). Home shown in club colours from the infobox, which still shows the 2024-25 kit. Third (mint green) left out: no colour value.', ['home-kit', 'away-kit', 'season-details']),
 ('gil-vicente', 'Gil Vicente F.C.', 'Gil Vicente', 'Barcelos', 'Gil Vicente', PRESS,
  {'home': same('#0000FF'), 'third': same('#000000')},
  'Home blue with a white polo collar and red trim; third black with pink details, black shorts and socks (Footy Headlines; the infobox still shows 2019-20). Home shorts and socks not stated, matched to the shirt. Away (pinstripes, colours not stated) left out.', ['home-shorts-socks', 'away-kit']),
 ('maritimo', 'C.S. Marítimo', 'Marítimo', 'Funchal', 'Marítimo', PRESS,
  {'home': kit(P('#FF0000', 'stripes', '#009150'), '#FFFFFF', '#FF0000')},
  'Home red and green vertical stripes, white shorts and red socks (Footy Headlines). Shades from the older infobox. Third (wine red) left out: no colour value; no away article found.', ['away-kit']),
 ('moreirense', 'Moreirense F.C.', 'Moreirense', 'Guimarães', 'Moreirense', WIKI,
  {'home': kit(S('#FFFFFF', sleeves='#008000'), '#FFFFFF', '#FFFFFF')},
  'No 2026-27 colour description found (Footy Headlines says only "classic colours"). Home shown in club colours from the infobox, which still shows the 2019-20 kit.', ['home-kit', 'away-kit', 'season-details']),
 ('nacional', 'C.D. Nacional', 'Nacional', 'Funchal', 'Nacional', PRESS,
  {'home': kit(P('#FFFFFF', 'stripes', '#000000'), '#000000', '#000000')},
  'Home black and white vertical stripes with yellow details, black shorts and socks (Footy Headlines). Away (gold with white pinstripes) and third (purple) left out: no colour values.', ['away-kit']),
 ('porto', 'FC Porto', 'Porto', 'Porto', 'Porto', WIKI,
  {'home': kit(P('#FFFFFF', 'stripes', '#0022EA'), '#0122EB', '#0122EB'), 'away': same('#41001D'), 'third': same('#BAE0E3')},
  'Home thick blue and white stripes with blue shorts and socks (Footy Headlines; the infobox lists white socks). Away ruby with tonal stripes (not drawn). Third sky light blue with matching shorts and socks.', ['away-shorts-socks']),
 ('rio-ave', 'Rio Ave F.C.', 'Rio Ave', 'Vila do Conde', 'Rio Ave', WIKI,
  {'home': kit(P('#FFFFFF', 'stripes', '#007711'), '#007711', '#007711'), 'away': kit(S('#000055', sleeves='#87CEEB'), '#000055', '#000055')},
  'Home green and white stripes with white sleeves. Away navy with light blue horizontal graphics (not drawn) and light blue sleeves, navy shorts and socks.', ['home-shorts-socks']),
 ('santa-clara', 'C.D. Santa Clara', 'Santa Clara', 'Ponta Delgada', 'Santa Clara', WIKI,
  {'home': kit(S('#FF0000'), '#FF0000', '#FF0000'), 'away': kit(S('#FFFFFF'), '#000055', '#FFDD00')},
  'Home red with a dark red pattern (not drawn), red shorts and socks (Footy Headlines; the infobox lists white shorts). Away white with blue waves (not drawn; leak article, matching the infobox). Third (royal blue) left out: no colour values.', ['away-shorts-socks']),
 ('sporting-cp', 'Sporting CP', 'Sporting CP', 'Lisbon', 'Sporting', WIKI,
  {'home': kit(P('#FFFFFF', 'hoops', '#06442E'), '#000000', '#FFFFFF'), 'away': same('#D3B06C')},
  'Home green and white hoops with black shorts; hooped socks drawn white. Away gold with black Total 90-style piping (not drawn). The infobox third (plain dark green, named for the 120th anniversary) is not described elsewhere: left out.', ['home-shorts-socks', 'away-shorts-socks']),
 ('vitoria-guimaraes', 'Vitória S.C.', 'Vitória de Guimarães', 'Guimarães', 'Vitória', PRESS,
  {'home': same('#FFFFFF')},
  'Home white with black accents (Footy Headlines; the infobox still shows 2024-25). Shorts and socks not stated, matched to the shirt. Away (colour not stated) and third (yellow with stripes) left out.', ['home-shorts-socks', 'away-kit']),
]
def dump(rel, obj):
    p = os.path.join(D, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f: yaml.safe_dump(obj, f, sort_keys=False, allow_unicode=True)
dump('countries/prt.yaml', {'id': 'football/country/prt', 'iso': 'pt', 'names': {'en': 'Portugal'}, 'continent': 'europe', 'confederation': 'football/confederation/uefa'})
dump('competitions/prt/liga-portugal.yaml', {'id': 'football/competition/prt/liga-portugal', 'sport': 'football', 'type': 'league', 'tier': 1, 'gender': 'men',
  'country': 'football/country/prt', 'names': {'en': 'Liga Portugal', 'pt': 'Liga Portugal'}, 'short': 'Liga Portugal'})
dump('competitions/prt/liga-portugal/2026-27.yaml', {'id': 'football/season/prt-liga-portugal-2026-27', 'competition': 'football/competition/prt/liga-portugal', 'season': '2026-27',
  'start': '2026-08-07', 'end': '2027-05-16', 'teams': [f'football/team/prt/{c[0]}' for c in C],
  'source': {'verified': True, 'url': W + urllib.parse.quote('2026–27_Primeira_Liga'), 'checked': CHECKED, 'basis': 'wikipedia',
             'note': '18 clubs and dates from the 2026-27 Primeira Liga Wikipedia article. ligaportugal.pt loads its club list with JavaScript, so the official list was not checked.'}})
WHITE = ('#FFFFFF',)
for slug, wt, en, city, fhk, basis, kits, note, gaps in C:
    h = kits['home']['shirt']; prim = h['colour']; pat = h.get('pattern')
    if pat in ('stripes', 'hoops'):
        sec = h['patternColour']
        if prim in WHITE: prim, sec = sec, prim
        badge = {'shape': 'shield-a', 'pattern': pat, 'colours': [prim, sec]}
    else:
        sec = h.get('sleeves') or h.get('patternColour') or kits['home']['shorts']['colour']
        if sec == prim and 'away' in kits: sec = kits['away']['shirt']['colour']
        if sec == prim: sec = '#000000' if prim == '#FFFFFF' else '#FFFFFF'
        if prim in WHITE: prim, sec = sec, prim
        badge = {'shape': 'shield-a', 'pattern': 'solid', 'colours': [prim]}
    badge['initials'] = initials(en)
    wurl = W + urllib.parse.quote(wt.replace(' ', '_'))
    arts = [FH + a for a in A.get(fhk, [])]
    dump(f'clubs/prt/{slug}.yaml', {'id': f'football/club/prt/{slug}', 'country': 'football/country/prt', 'names': {'en': en}, 'short': en, 'city': city,
        'colours': {'primary': prim, 'secondary': sec}, 'badge': badge,
        'teams': [{'id': f'football/team/prt/{slug}', 'category': 'men', 'names': {'en': en}}],
        'source': {'verified': True, 'url': wurl, 'checked': CHECKED, 'basis': 'wikipedia',
                   'note': 'Name and city from the 2026-27 Primeira Liga Wikipedia article; club colours follow the 2026-27 home kit as sourced. Badge initials are generic, built from the name.'}})
    lead = ('Colours from the Wikipedia kit infobox (base hex and 2026-27 pattern images, measured), so shades are approximate. ' if basis == WIKI
            else 'Kit described by Footy Headlines; hex values approximate the named colours. ')
    full = lead + note + (' Footy Headlines: ' + ' ; '.join(arts) if arts else '')
    url = wurl if basis == WIKI else arts[0]
    dump(f'clubs/prt/{slug}/kits/2026-27.yaml', {'team': f'football/team/prt/{slug}', 'season': '2026-27', 'kits': kits,
        'source': {'verified': True, 'url': url, 'note': full, 'checked': CHECKED, 'basis': basis, 'gaps': sorted(set(['exact-shades'] + gaps))}})
print('wrote', len(C), 'clubs')
