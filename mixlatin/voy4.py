"""Same as `run.py voynich`, but 4 processes instead of 5 (computer shared). Refuses to start before table_kept.txt is saved."""
import sys,os,json; sys.path.insert(0,"mixlatin")
import importlib.util; sp=importlib.util.spec_from_file_location("mx","mixlatin/run.py"); m=importlib.util.module_from_spec(sp); sys.modules["mx"]=m; sp.loader.exec_module(m)
if __name__=="__main__":
    assert os.path.getsize("mixlatin/table_kept.txt")>3000
    from multiprocessing import Pool
    T=[(f,"all",None) for f in("ZL","IT")]+[(f,st,w) for st in "AB" for f,w in [("ZL",None),("IT",None)]+[("jackdaw",i) for i in range(10)]+[("kestrel",i) for i in range(10)]]
    with Pool(4) as P: X=P.map(m.vjob,T,chunksize=1)
    json.dump(X,open(m.C_+"voynich.json","w")); m.vshow()
