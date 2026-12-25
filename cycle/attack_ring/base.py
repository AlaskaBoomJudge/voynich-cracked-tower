import sys,os
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(D,"..","ring")); os.chdir(D)
from ring import *
from collections import defaultdict
from multiprocessing import Pool
