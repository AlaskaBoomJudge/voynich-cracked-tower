"""Opens his unedited program inside one work folder: skribe(folder) -> (scribe module, measures module)"""
import sys,os
from pathlib import Path
def skribe(d):
    d=Path(d).resolve(); os.environ["SCRIBE_CORPUS"]=str(d/"corpus.json"); os.environ.pop("SCRIBE_TRAIN",None); sys.path.insert(0,str(d/"scribe")); sys.dont_write_bytecode=True
    import measures as M, scribe as S
    assert Path(S.__file__).resolve().parent==d/"scribe"; return S,M
