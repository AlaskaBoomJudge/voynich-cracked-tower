# one training at a time. Seed 1 first, then seed 2.
PY=../torch_gpu/Scripts/python; export DROP=0.1 WD=0.1 CTX=384 STEPS=5000 TH=2
go(){ F=twins/ai/gpu/log/$1_$TAG$2_$3.txt; grep -q DONE $F 2>/dev/null || TXT=$1 $PY -W ignore -X utf8 -B twins/ai/gpt2.py run $2 $3 > $F 2>&1; echo "$(tail -n1 $F)"; }
small(){ export D=80 LAY=3 HEADS=4 TAG=small_; }; big(){ export D=160 LAY=4 HEADS=5 TAG=big_; }
for s in 1 2; do small; for k in 0 3; do for t in twA twB twV; do go $t $k $s; done; done; big; for k in 0 3; do go twA $k $s; done; done
for s in 1 2; do for k in 0 3; do go twB $k $s; done; done
echo ALLDONE
