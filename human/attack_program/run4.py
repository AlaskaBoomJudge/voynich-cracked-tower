"""Eyes against memory with every other setting equal; ruts kept away from special places; ruts with the growing weight repaired."""
import al; from al import *; from runs import gap
class NoPlaceRut(scribe.Scribe):
    def word(s,m,prev,pl,room,tired,r):
        k=s.o["rut"]
        if pl: s.o["rut"]=0
        try: return super().word(m,prev,pl,room,tired,r)
        finally: s.o["rut"]=k
_b=al.book
@functools.lru_cache(12)
def book(r,key):
    o=dict(key)
    if o.pop("NPR",0): return NoPlaceRut(info(r)[4],**o)
    return _b(r,key)
al.book=book
if __name__=="__main__":
    B,E,M=FZ["both"],FZ["eyes"],FZ["memory"]
    with ProcessPoolExecutor(3) as p:
        V={"eyes settings, eyes":E,"eyes settings, memory instead":{**E,"eye":0},"eyes settings, memory, longer (tau 20)":{**E,"eye":0,"tau":20},"both, no ruts, eyes only":{**B,"rut":0,"eye":1},"both, no ruts, memory only":{**B,"rut":0,"eye":0},"both, ruts only at ordinary words":{**B,"NPR":1},"both, no ruts, no paragraph starts":{**B,"rut":0,"para":0},"both, no ruts, no flow":{**B,"rut":0,"flow":0}}
        for t,rs in (("practice",PR),("contest",MAIN)): print("==",t); o=play(p,V,rs,24,60000); gap(o["eyes settings, eyes"],o["eyes settings, memory instead"],"eyes - memory (eyes settings)"); gap(o["eyes settings, eyes"],o["eyes settings, memory, longer (tau 20)"],"eyes - longer memory"); gap(o["both, no ruts, eyes only"],o["both, no ruts, memory only"],"eyes - memory (both, no ruts)")
