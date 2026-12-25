from iso import *
if __name__=="__main__":
    n=9000; mix=cut(P("columella*.tess"),n)+cut(P("exam/livy*part.1*.tess"),n)
    for k,s in [("Voynich ZL scribe 2",vtext("ZL","2")),("Voynich ZL scribe 3",vtext("ZL","3")),("Voynich ZL scribe 1",vtext("ZL","1")),("Voynich IT scribe 2",vtext("IT","2")),("Voynich IT scribe 3",vtext("IT","3")),("Columella 9000",cut(P("columella*.tess"),n)),("German gospels 9000",gospel("German",n)),("Korean 9000",gospel("Korean",n)),("self-copying 9000",made("data__controls__selfcitation__selfcite_seed1.txt",n)),("seam book of 2",vtext("ZL","2",1)),("two Latin authors glued",mix),("two languages glued half and half with shared words? no: Italian+Spanish",gospel("Italian",n)+gospel("Spanish",n))]:
        print(f"{k:40s} isotropy {round_(emb(s,100,25)[1]):.2f}",flush=True)
