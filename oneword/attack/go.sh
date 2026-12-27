export PYTHONPATH="order;tinyai" OMP_NUM_THREADS=1; R="python -W ignore -X utf8 -B oneword/attack/a.py"
for v in ZL IT ZL_strict ZL_join; do $R real $v 400 > oneword/attack/real_$v.txt 2>&1 </dev/null & done
$R power A 100 20 100 > oneword/attack/pA.log 2>&1 </dev/null &
wait
$R real ZL_nodraw 400 > oneword/attack/real_ZL_nodraw.txt 2>&1 </dev/null &
$R power B 200 30 100 > oneword/attack/pB.log 2>&1 </dev/null &
for s in 300 310 320; do $R power C $s 8 60 > oneword/attack/pC$s.log 2>&1 </dev/null & done
wait
