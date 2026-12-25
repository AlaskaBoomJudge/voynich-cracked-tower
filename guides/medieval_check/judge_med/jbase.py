import sys,os
sys.dont_write_bytecode=True
OUTD=os.path.dirname(os.path.abspath(__file__))
for v in("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
GD="PROJECT/guides"
sys.path.insert(0,GD); os.chdir(GD)
from medvoy import *
