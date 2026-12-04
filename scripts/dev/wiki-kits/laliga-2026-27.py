# Writes La Liga 2026-27 data. Decisions come from the rendered Wikipedia kit infoboxes
# (pattern images composited and measured), Footy Headlines, and club announcements.
import os, sys, yaml
ROOT = sys.argv[1]; D = os.path.join(ROOT, 'data/football')
CHECKED = '2026-12-04'
W = 'https://en.wikipedia.org/wiki/'
def S(c, **k): return {'colour': c, **k}
def kit(shirt, shorts, socks): return {'shirt': shirt, 'shorts': {'colour': shorts}, 'socks': {'colour': socks}}
st = lambda c, p: S(c, pattern='stripes', patternColour=p)
WIKI_NOTE = ("2026-27 kits from the club's Wikipedia kit infobox (season-named pattern files); "
             "pattern and colours read from the rendered infobox, hex measured from its images, so shades are approximate.")
# slug, wiki title, en name, short, city, LaLiga code, kits, source override
C = [
 ('alaves','Deportivo Alavés','Alavés','Alavés','Vitoria-Gasteiz','ALA',
  {'home':kit(st('#FFFFFF','#0000FE'),'#0000FF','#FFFFFF'),'away':kit(S('#201719'),'#000000','#000000'),'third':kit(S('#AAFFEF'),'#A9FDED','#AAFFEF')}),
 ('athletic-club','Athletic Bilbao','Athletic Club','Athletic','Bilbao','ATH',
  {'home':kit(st('#F20606','#FFFFFF'),'#000000','#000000'),'away':kit(S('#000000'),'#FE0A0A','#FF0000')}),
 ('atletico-madrid','Atlético Madrid','Atlético Madrid','Atlético','Madrid','ATM',
  {'home':kit(st('#F70000','#FFFFFF'),'#0000E8','#0000FF'),'away':kit(S('#0F0F0F',trim='#DFF85C'),'#0E0E0E','#000000'),
   'third':kit(S('#D3D3D4',pattern='hoops',patternColour='#E2001D'),'#D9D9D9','#D3D3D4')}),
 ('barcelona','FC Barcelona','Barcelona','Barça','Barcelona','BAR',
  {'home':kit(st('#041D63','#C30842'),'#040037','#05003B'),'away':kit(S('#000000'),'#7E1FDF','#000000'),
   'third':kit(S('#89DAD4',pattern='halves',patternColour='#03B9C8'),'#89DAD4','#88D9D3')}),
 ('celta-vigo','RC Celta de Vigo','Celta Vigo','Celta','Vigo','CEL',
  {'home':kit(S('#90CCFF',collar='#F2EADB'),'#F9F7F3','#90CCFF'),'away':kit(S('#14213D',sleeves='#F2EADB',collar='#14213D'),'#14213D','#14213D'),
   'third':kit(S('#D30430',collar='#14213D'),'#14213D','#14213D')},
  {'url':'https://www.footyheadlines.com/2620423786/celta-vigo-26-27-home-away-kits-released.html','basis':'press',
   'note':"Home sky blue with cream collar; away dark navy with cream raglan shoulders (Footy Headlines home/away article). Third: red with sky-blue/navy diamond pattern, navy shorts and socks (Footy Headlines third article, footyheadlines.com/1456860129). Home white shorts from the Wikipedia infobox; away shorts/socks not stated, navy assumed. Diamond pattern not drawn.",
   'gaps':['home-shorts-socks','away-shorts-socks','exact-shades']}),
 ('deportivo-la-coruna','Deportivo de A Coruña','Deportivo La Coruña','Deportivo','A Coruña','DEP',
  {'home':kit(st('#FFFFFF','#0000FF'),'#0000FF','#0000FF'),'away':kit(S('#000000'),'#000000','#000000')}),
 ('elche','Elche CF','Elche','Elche','Elche','ELC',
  {'home':kit(S('#FFFFFF',collar='#008127'),'#FFFFFF','#FFFFFF'),'away':kit(S('#5F04B4'),'#5F04B4','#5F04B4'),'third':kit(S('#005A18'),'#000000','#000000')}),
 ('espanyol','RCD Espanyol','Espanyol','Espanyol','Cornellà de Llobregat','ESP',
  {'home':kit(st('#FFFFFF','#1A4FA0') | {'sleeves':'#1A4FA0','trim':'#111111'},'#111111','#1A4FA0'),'away':kit(S('#D3122A'),'#D3122A','#D3122A'),
   'third':kit(S('#D7F205',collar='#111111',trim='#111111'),'#D7F205','#D7F205')},
  {'url':'https://www.rcdespanyol.com/en/new/rcd-espanyol-unveil-202627-home-kit/20405','basis':'official',
   'note':"Home: white and blue vertical stripes outlined in black, black shorts (club). Away: red base with horizontal blue and white stripes across the sleeves (club, rcdespanyol.com/en/new/espanyols-away-kit-has-been-unveiled/20435); sleeve stripes not drawn. Third: lemon-lime gradient with black collar, shoulders and cuffs (Footy Headlines, footyheadlines.com/2729984665). Socks and away/third shorts not stated: matched to the shirt.",
   'gaps':['home-shorts-socks','away-shorts-socks','exact-shades']}),
 ('getafe','Getafe CF','Getafe','Getafe','Getafe','GET',
  {'home':kit(S('#0000FF'),'#0000FF','#0000FF'),'away':kit(S('#7C1020'),'#7A0017','#7B0018'),'third':kit(S('#C3DAFF'),'#C1D9FE','#C2DAFF')}),
 ('levante','Levante UD','Levante','Levante','Valencia','LEV',
  {'home':kit(st('#070842','#85132C'),'#020341','#222730'),'away':kit(st('#FBFBFB','#060606'),'#FFFFFF','#FFFFFF')}),
 ('malaga','Málaga CF','Málaga','Málaga','Málaga','MGA',
  {'home':kit(st('#FDFDFD','#A1BCE7'),'#0E3D9E','#FFFFFF'),'away':kit(S('#E0706F',sleeves='#F2ECEB'),'#F2ECEB','#F2ECEB'),'third':kit(S('#000000'),'#000000','#000000')}),
 ('osasuna','CA Osasuna','Osasuna','Osasuna','Pamplona','OSA',
  {'home':kit(S('#FB0000'),'#000054','#000000'),'away':kit(S('#ECEBE7'),'#F6F6F3','#F0EFEB'),'third':kit(S('#080808'),'#BEBEBE','#BEBEBE')}),
 ('racing-santander','Racing de Santander','Racing Santander','Racing','Santander','RAC',
  {'home':kit(S('#FBFBFB'),'#000000','#368F28'),'away':kit(S('#012000',pattern='pinstripes',patternColour='#818262'),'#011B00','#021D01'),'third':kit(S('#000000'),'#000000','#000000')}),
 ('rayo-vallecano','Rayo Vallecano','Rayo Vallecano','Rayo','Madrid','RAY',
  {'home':kit(S('#FFFFFF',pattern='sash',patternColour='#FF0000'),'#FFFFFF','#FFFFFF'),'away':kit(S('#FC0000',pattern='sash',patternColour='#FFFFFF'),'#FF0000','#FF0000'),
   'third':kit(S('#EEC261',pattern='sash',patternColour='#A90000'),'#F1C463','#F1C463')}),
 ('real-betis','Real Betis','Real Betis','Betis','Seville','BET',
  {'home':kit(st('#339A5B','#F8FAF9'),'#FFFFFF','#359B5C'),'away':kit(S('#016939'),'#005B28','#005C29'),'third':kit(st('#000001','#0000B1'),'#000000','#000000')}),
 ('real-madrid','Real Madrid CF','Real Madrid','Real Madrid','Madrid','RMA',
  {'home':kit(S('#FCFCFC'),'#FFFFFF','#FFFFFF'),'away':kit(S('#142D32'),'#152D31','#162E32'),'third':kit(S('#E26A81'),'#E4607B','#E26A81')}),
 ('real-sociedad','Real Sociedad','Real Sociedad','Real Sociedad','San Sebastián','RSO',
  {'home':kit(st('#0011A2','#FFFFFF'),'#FFFFFF','#FFFFFF'),'away':kit(S('#060606'),'#000000','#000000'),'third':kit(S('#B61D2F'),'#B61D2F','#B61D2F')}),
 ('sevilla','Sevilla FC','Sevilla','Sevilla','Seville','SEV',
  {'home':kit(S('#F9F9F9'),'#FFFFFF','#E20000'),'away':kit(S('#E20000'),'#E20000','#E20001'),'third':kit(S('#000000'),'#000000','#000000')}),
 ('valencia','Valencia CF','Valencia','Valencia','Valencia','VAL',
  {'home':kit(S('#FEFEFE'),'#000000','#000000'),'away':kit(S('#02445F'),'#02445F','#024560')}),
 ('villarreal','Villarreal CF','Villarreal','Villarreal','Villarreal','VIL',
  {'home':kit(S('#FFFF00'),'#FFFF00','#FFFF00'),'away':kit(S('#CBCBCB',sleeves='#1880FF'),'#CBCBCB','#CBCBCB'),'third':kit(S('#35B8B6'),'#22B6B4','#22B6B4')}),
]
def dump(rel, obj):
    p = os.path.join(D, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f: yaml.safe_dump(obj, f, sort_keys=False, allow_unicode=True)
dump('countries/esp.yaml', {'id':'football/country/esp','iso':'es','names':{'en':'Spain'},'continent':'europe','confederation':'football/confederation/uefa'})
dump('competitions/esp/la-liga.yaml', {'id':'football/competition/esp/la-liga','sport':'football','type':'league','tier':1,'gender':'men',
  'country':'football/country/esp','names':{'en':'La Liga','es':'LaLiga'},'short':'La Liga'})
dump('competitions/esp/la-liga/2026-27.yaml', {'id':'football/season/esp-la-liga-2026-27','competition':'football/competition/esp/la-liga','season':'2026-27',
  'start':'2026-08-15','end':'2027-05-30','teams':[f'football/team/esp/{c[0]}' for c in C],
  'source':{'verified':True,'url':'https://www.laliga.com/en-GB/laliga-easports/clubs','checked':CHECKED,'basis':'official',
            'note':'20 clubs on LaLiga\'s clubs page; matches the 2026-27 La Liga Wikipedia article (dates from that article).'}})
for c in C:
    slug, wt, en, short, city, code, kits = c[:7]; src = c[7] if len(c) > 7 else None
    home = kits['home']['shirt']
    WHITE = ('#FFFFFF','#FCFCFC','#FEFEFE','#FBFBFB','#F9F9F9','#FDFDFD')
    if home.get('pattern') == 'stripes':
        prim, sec = (home['patternColour'], home['colour']) if home['colour'].upper() in WHITE else (home['colour'], home['patternColour'])
    else:
        prim = home['colour']; sec = home.get('patternColour') or kits['home']['shorts']['colour']
        if sec.upper() == prim.upper(): sec = kits['away']['shirt']['colour']
    badge = {'shape':'shield-a','pattern':'stripes' if home.get('pattern')=='stripes' else 'solid','colours':[prim, sec] if home.get('pattern')=='stripes' else [prim],'initials':code}
    if prim.upper() in ('#FFFFFF','#FCFCFC','#FEFEFE','#FBFBFB','#F9F9F9'): badge['border'] = sec
    import urllib.parse; wurl = W + urllib.parse.quote(wt.replace(' ', '_'))
    dump(f'clubs/esp/{slug}.yaml', {'id':f'football/club/esp/{slug}','country':'football/country/esp','names':{'en':en},'short':short,'city':city,
        'colours':{'primary':prim,'secondary':sec},'badge':badge,
        'teams':[{'id':f'football/team/esp/{slug}','category':'men','names':{'en':en}}],
        'source':{'verified':True,'url':wurl,'note':'Name and city from Wikipedia and LaLiga; club colours follow the sourced 2026-27 home kit. Badge initials are LaLiga\'s three-letter club code.','checked':CHECKED,'basis':'wikipedia'}})
    s = src or {'url': wurl, 'basis': 'wikipedia', 'note': WIKI_NOTE, 'gaps': ['exact-shades']}
    dump(f'clubs/esp/{slug}/kits/2026-27.yaml', {'team':f'football/team/esp/{slug}','season':'2026-27','kits':kits,
        'source':{'verified':True,'url':s['url'],'note':s['note'],'checked':CHECKED,'basis':s['basis'],'gaps':s['gaps']}})
print('wrote', len(C), 'clubs')
