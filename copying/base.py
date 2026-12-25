"""Shared loading. Imports Andrey Markelov's program unedited (MIT, github.com/amarcus/voynich)."""
import sys,types,random,json,math
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent; MK=ROOT/"data/raw/markelov"; HERE=ROOT/"copying"
sys.path.insert(0,str(MK))
import voynich_scribe as vs
# stand-in for the module that was not downloaded
o=types.ModuleType("other_languages_scribe")
class Cipher: NAMES=[]
class OtherAlphabetScribe:
    @staticmethod
    def make_scribe(exemplar,params,rng,edit=None): return vs.Scribe(exemplar,params,rng)
o.Cipher=Cipher; o.OtherAlphabetScribe=OtherAlphabetScribe; o.Language=None; sys.modules["other_languages_scribe"]=o
import fit as mfit
T=vs.Transcription
LINES=T.format(T.load(ROOT/"data/raw/zl/ZL3b-n.txt"))
HIS=vs.Scribe.load_params(MK/"ZL3b-n.params.json")
GROUPS={"home":("A","1","H"),"bath":("B","2","B"),"s2plants":("B","2","H"),"stars":("B","3","S"),"jars":("A","1","P")}
def sheets(g):
    L,H,I=GROUPS[g]; return T.select_bifolia(LINES,language=L,scribe=H,section=I)
