# Writes Bundesliga 2026-27 data. Base colours come from each club's Wikipedia kit infobox
# (parameter hex values); patterns and shorts/socks are cross-checked with Footy Headlines
# article text and, where downloadable, the infobox pattern images.
import os, sys, re, json, yaml, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from bl_meta import META, initials
ROOT = sys.argv[1]; D = os.path.join(ROOT, 'data/football')
CHECKED = '2026-12-04'
W = 'https://en.wikipedia.org/wiki/'
FH = 'https://www.footyheadlines.com'
A = json.load(open(os.path.join(os.path.dirname(__file__), 'bundesliga-fh-articles.json')))
def S(c, **k): return {'colour': c, **k}
def kit(shirt, shorts, socks): return {'shirt': shirt, 'shorts': {'colour': shorts}, 'socks': {'colour': socks}}
same = lambda c: kit(S(c), c, c)
# slug -> (kits, FH key, note, extra gaps)
K = {
 'augsburg': ({'home': kit(S('#EDE6DC'), '#680F00', '#EDE6DC'), 'away': same('#016C76'), 'third': same('#5C111B')}, 'Augsburg',
   'Home cream with an all-over dark red and green marble pattern (not drawn). Away petrol green. Third: maroon shorts and socks (Footy Headlines).', ['away-shorts-socks']),
 'union-berlin': ({'home': same('#FF0000'), 'away': kit(S('#444444'), '#000000', '#000000'), 'third': same('#FFF4D1')}, 'Union Berlin',
   'Home red with white details. Away dark grey with subtle tonal pinstripes (not drawn), black shorts and socks. Third off-white/cream with a light gold graphic (not drawn); Footy Headlines describes it as cream, so the infobox cream sock value is used for the whole kit, not its yellow body value.', ['home-shorts-socks']),
 'werder-bremen': ({'home': kit(S('#009A59', pattern='stripes', patternColour='#FFFFFF'), '#FFFFFF', '#009A59'), 'away': same('#004432'), 'third': kit(S('#FF7070'), '#006F6F', '#FF7070')}, 'Werder Bremen',
   'Home green and white stripes with the crest centred and a tonal geometric weave (not drawn) (Footy Headlines release); shorts white and socks green from the 2026-27 infobox. Away from the 2026-27 infobox: very dark green; Footy Headlines only had a leak calling it black with white and orange trim. Third coral red with teal shorts (Footy Headlines and infobox). An earlier all-white away "leak" was judged fake by Footy Headlines.', ['away-shorts-socks']),
 'borussia-dortmund': ({'home': kit(S('#FFE300'), '#000000', '#000000'), 'away': same('#000000'), 'third': same('#843DAF')}, 'Dortmund',
   'Home solid yellow, black shorts and socks (infobox and its pattern image; the Footy Headlines home article covers the cup kit with pinstripes, not drawn here). Away dark anthracite and black with a tonal pattern (not drawn). Third neon purple.', ['away-shorts-socks']),
 'elversberg': ({'home': kit(S('#000000', pattern='quartered', patternColour='#FFFFFF'), '#FFFFFF', '#FFFFFF'), 'away': same('#000000'), 'third': same('#FF0000')}, 'SV Elversberg',
   'Home black and white quarters (read from the infobox pattern image). Away black with gold diagonal lines (not drawn). Third bright red-orange with a halftone pattern (not drawn); the infobox gives only red shorts and socks, so the shirt shade is approximate.', ['away-shorts-socks']),
 'eintracht-frankfurt': ({'home': kit(S('#000000', pattern='stripes', patternColour='#D21F27'), '#000000', '#000000'), 'away': kit(S('#FFFFFF'), '#000000', '#FFFFFF')}, 'Eintracht Frankfurt',
   'Home black and red stripes in several shades ("barcode"), black shorts and socks (Footy Headlines; red measured from the infobox pattern image). Away from the infobox only: the Footy Headlines away article has no description. Third (muted grey, Bembel pattern) left out: the infobox gives no colours.', ['away-kit']),
 'freiburg': ({'home': kit(S('#FE0000', pattern='stripes', patternColour='#FFFFFF', sleeves='#FE0000'), '#FE0000', '#FE0000'), 'away': kit(S('#FFFFFF', pattern='pinstripes', patternColour='#FE0000'), '#FFFFFF', '#FFFFFF'), 'third': same('#000000')}, 'Freiburg',
   'Home red and white vertical stripes with red raglan sleeves. Away white with thin red pinstripes (Footy Headlines; the infobox gives no away colours, so white shorts and socks are assumed). Third black-to-burgundy gradient (not drawn).', ['away-shorts-socks']),
 'hamburger-sv': ({'home': kit(S('#FFFFFF'), '#FF0000', '#0000FF'), 'away': kit(S('#0000FF', collar='#FFFFFF'), '#000000', '#000000'), 'third': kit(S('#000066', pattern='stripes', patternColour='#FF0000', sleeves='#FF0000'), '#000066', '#000066')}, 'Hamburg',
   'Home near-white ("Blue Tint"), red shorts, blue socks. Away royal blue with white polo collar. Third red and dark navy vertical stripes with red sleeves, blue shorts and socks (Footy Headlines; the infobox lists black third shorts).', ['away-shorts-socks']),
 'hoffenheim': ({'home': kit(S('#0000FF', sleeves='#FFFFFF'), '#0000FF', '#0000FF'), 'away': same('#E0D9CC'), 'third': kit(S('#B7B5E8'), '#6D66AC', '#B7B5E8')}, 'Hoffenheim',
   'Home blue with white shoulders and raglan sleeves. Away off-white with dark blue details. Third two shades of lilac in a wide central band and fine lines (not drawn), purple shorts, light purple socks.', ['home-shorts-socks', 'away-shorts-socks']),
 'koln': ({'home': same('#FFFFFF'), 'away': kit(S('#FF0000', pattern='pinstripes', patternColour='#FFFFFF'), '#FF0000', '#FF0000'), 'third': same('#000055')}, 'Köln',
   'Home white with red and black trim; the engineered horizontal stripes Footy Headlines mentions are not visible in the infobox image and are not drawn. Away red with white pinstripes. Third navy with a red and white diagonal brushstroke (not drawn).', ['home-shorts-socks', 'away-shorts-socks']),
 'rb-leipzig': ({'home': kit(S('#FFFFFF', pattern='pinstripes', patternColour='#FF0000'), '#FF0000', '#FF0000'), 'away': same('#FF0000')}, 'RB Leipzig',
   'Home white with red fading dotted pinstripes. Away red with navy and yellow collar and cuffs. Third (deep navy with a graphic) left out: the infobox gives no colours.', ['home-shorts-socks', 'away-shorts-socks']),
 'bayer-leverkusen': ({'home': kit(S('#000000', sleeves='#E32221'), '#000000', '#000000'), 'away': kit(S('#D8E6E5'), '#587185', '#587185'), 'third': same('#FFFFFF')}, 'Bayer Leverkusen',
   'Home black with two thick red stripes (not drawn) and red lower sleeves, black shorts and socks; sleeve red approximate. Away light "Terrarium" with teal graphics (not drawn). Third white with black and red details, white shorts and socks (Footy Headlines; not in the infobox).', ['away-shorts-socks']),
 'mainz-05': ({'home': same('#FF0000'), 'away': same('#FFFFFF'), 'third': same('#555555')}, 'Mainz',
   'Home red with white details. Away white with red accents. Third dark anthracite with sandstone accents.', ['home-shorts-socks', 'away-shorts-socks']),
 'borussia-monchengladbach': ({'home': same('#FFFFFF'), 'away': same('#000000')}, 'Gladbach',
   'Home white with a green diagonal graphic (not drawn). Away black with gold and green details. Third left out: Footy Headlines shows light blue-turquoise, but the infobox lists black, so the colours are not settled.', ['home-shorts-socks', 'away-shorts-socks']),
 'bayern-munich': ({'home': kit(S('#FF0000'), '#FF0000', '#FF0000'), 'away': kit(S('#FFFFFF'), '#000F5A', '#FFFFFF'), 'third': same('#13003B')}, 'Bayern München',
   'Home red with darker tonal pinstripes (not drawn) and gold collar and cuffs. Away white with navy and red. Third navy-purple with navy-purple shorts and dark navy socks.', ['away-shorts-socks']),
 'paderborn': ({'home': same('#000000'), 'away': same('#FF0000'), 'third': same('#BAD6E6')}, 'Paderborn',
   'Home black with a tonal pattern (infobox image; no Footy Headlines article). Away red with gold accents (not drawn). Third turquoise with a peacock graphic and navy accents, matching shorts and socks; infobox value is a light blue, so the shade is approximate.', ['home-shorts-socks', 'away-shorts-socks']),
 'schalke-04': ({'home': kit(S('#0000DD'), '#FFFFFF', '#0000DD'), 'third': kit(S('#ABFF00'), '#0000DD', '#ABFF00')}, 'Schalke',
   'Home royal blue with a darker geometric graphic (not drawn), white shorts and blue socks. Third bright green with tonal pinstripes (not drawn) and white and royal blue trim. Away left out: only a leak, and the infobox gives no colours.', ['away-kit']),
 'stuttgart': ({'home': kit(S('#FFFFFF', sleeves='#FF0000'), '#FFFFFF', '#FFFFFF'), 'away': same('#FF0000'), 'third': same('#D2A564')}, 'Stuttgart',
   'Home white with the red chest band (Brustring, not drawn) and red gradient sleeves. Away red with the white chest band (not drawn). Third from the infobox only.', ['home-shorts-socks', 'away-shorts-socks']),
}
# home shirt -> club colours / badge
def dump(rel, obj):
    p = os.path.join(D, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f: yaml.safe_dump(obj, f, sort_keys=False, allow_unicode=True)
SEASON_URL = W + urllib.parse.quote('2026–27_Bundesliga')
dump('countries/deu.yaml', {'id': 'football/country/deu', 'iso': 'de', 'names': {'en': 'Germany'}, 'continent': 'europe', 'confederation': 'football/confederation/uefa'})
dump('competitions/deu/bundesliga.yaml', {'id': 'football/competition/deu/bundesliga', 'sport': 'football', 'type': 'league', 'tier': 1, 'gender': 'men',
  'country': 'football/country/deu', 'names': {'en': 'Bundesliga', 'de': 'Bundesliga'}, 'short': 'Bundesliga'})
dump('competitions/deu/bundesliga/2026-27.yaml', {'id': 'football/season/deu-bundesliga-2026-27', 'competition': 'football/competition/deu/bundesliga', 'season': '2026-27',
  'start': '2026-08-28', 'end': '2027-05-22', 'teams': [f'football/team/deu/{m[0]}' for m in META],
  'source': {'verified': True, 'url': SEASON_URL, 'checked': CHECKED, 'basis': 'wikipedia',
             'note': '18 clubs and dates from the 2026-27 Bundesliga Wikipedia article. bundesliga.com refused automated access, so the official list was not checked.'}})
assert {m[0] for m in META} == set(K), set(K) ^ {m[0] for m in META}
WHITE = ('#FFFFFF',)
for slug, wt, en, city in META:
    kits, fhk, note, gaps = K[slug]
    h = kits['home']['shirt']; prim = h['colour']
    if h.get('pattern') in ('stripes', 'quartered'):
        sec = h['patternColour']
        if prim in WHITE: prim, sec = sec, prim
        badge = {'shape': 'shield-a', 'pattern': 'stripes' if h['pattern'] == 'stripes' else 'solid', 'colours': [prim, sec] if h['pattern'] == 'stripes' else [prim]}
    else:
        sec = h.get('sleeves') or h.get('patternColour') or kits['home']['shorts']['colour']
        if sec == prim: sec = kits['away']['shirt']['colour']
        if prim in WHITE: prim, sec = sec, prim
        badge = {'shape': 'shield-a', 'pattern': 'solid', 'colours': [prim]}
    badge['initials'] = initials(en)
    if badge['colours'][0] in WHITE: badge['border'] = sec
    wurl = W + urllib.parse.quote(wt.replace(' ', '_'))
    dump(f'clubs/deu/{slug}.yaml', {'id': f'football/club/deu/{slug}', 'country': 'football/country/deu', 'names': {'en': en}, 'short': en, 'city': city,
        'colours': {'primary': prim, 'secondary': sec}, 'badge': badge,
        'teams': [{'id': f'football/team/deu/{slug}', 'category': 'men', 'names': {'en': en}}],
        'source': {'verified': True, 'url': wurl, 'checked': CHECKED, 'basis': 'wikipedia',
                   'note': 'Name and city from Wikipedia; club colours follow the sourced 2026-27 home kit. Badge initials are generic, built from the name.'}})
    arts = [FH + a for a in A.get(fhk, [])] if fhk else []
    full = ('Colours from the Wikipedia kit infobox (hex parameters), so shades are approximate. ' + note +
            (' Footy Headlines: ' + ' ; '.join(arts) if arts else ''))
    dump(f'clubs/deu/{slug}/kits/2026-27.yaml', {'team': f'football/team/deu/{slug}', 'season': '2026-27', 'kits': kits,
        'source': {'verified': True, 'url': wurl, 'note': full, 'checked': CHECKED, 'basis': 'wikipedia', 'gaps': sorted(set(['exact-shades'] + gaps))}})
print('wrote', len(K), 'clubs')
