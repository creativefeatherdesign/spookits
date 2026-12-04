# slug, Wikipedia title, en name and city as in the 2026-27 Bundesliga article's stadium table
import re
META = [
 ('augsburg','FC Augsburg','FC Augsburg','Augsburg'),
 ('union-berlin','1. FC Union Berlin','Union Berlin','Berlin'),
 ('werder-bremen','SV Werder Bremen','Werder Bremen','Bremen'),
 ('borussia-dortmund','Borussia Dortmund','Borussia Dortmund','Dortmund'),
 ('elversberg','SV Elversberg','SV Elversberg','Spiesen-Elversberg'),
 ('eintracht-frankfurt','Eintracht Frankfurt','Eintracht Frankfurt','Frankfurt'),
 ('freiburg','SC Freiburg','SC Freiburg','Freiburg im Breisgau'),
 ('hamburger-sv','Hamburger SV','Hamburger SV','Hamburg'),
 ('hoffenheim','TSG 1899 Hoffenheim','TSG Hoffenheim','Sinsheim'),
 ('koln','1. FC Köln','1. FC Köln','Cologne'),
 ('rb-leipzig','RB Leipzig','RB Leipzig','Leipzig'),
 ('bayer-leverkusen','Bayer 04 Leverkusen','Bayer Leverkusen','Leverkusen'),
 ('mainz-05','1. FSV Mainz 05','Mainz 05','Mainz'),
 ('borussia-monchengladbach','Borussia Mönchengladbach','Borussia Mönchengladbach','Mönchengladbach'),
 ('bayern-munich','FC Bayern Munich','Bayern Munich','Munich'),
 ('paderborn','SC Paderborn 07','SC Paderborn','Paderborn'),
 ('schalke-04','FC Schalke 04','Schalke 04','Gelsenkirchen'),
 ('stuttgart','VfB Stuttgart','VfB Stuttgart','Stuttgart'),
]
def initials(name):  # generic badge label made from the name, not a club abbreviation
    w = re.findall(r'[A-Za-zÀ-ÿ]+', name)
    return ''.join(x[0] for x in w).upper()[:3] if len(w) > 1 else name[:3].upper()
