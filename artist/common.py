"""The 64 pages f25r to f56v and their one shuffled cutting order. The order itself stays in the key folder."""
import json,os,random
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(H)
SH=[dict(k=s['k'],pages=s['pages']) for s in json.load(open(R+'/oneline/sheets.json')) if all(25<=int(p[1:-1])<=56 for p in s['pages'] if p[1:-1].isdigit()) and s['k'][0] in 'DEFG' and s['g'].endswith('plants')]
PAGES=[p for s in SH for p in s['pages']]
def order(K):
    f=K+'/order.json'
    if not os.path.exists(f):
        o=PAGES[:];random.SystemRandom().shuffle(o);json.dump(o,open(f,'w'))
    return json.load(open(f))
