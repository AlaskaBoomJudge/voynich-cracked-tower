"""python runset.py N job job ... : runs ord2.py jobs one after another for ZL"""
import sys,subprocess
for j in sys.argv[2:]: subprocess.run([sys.executable,"-W","ignore","-X","utf8","-B","choice/attack/ord2.py","ZL",j,"0",sys.argv[1]])
