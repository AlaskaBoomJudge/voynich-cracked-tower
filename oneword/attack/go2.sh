export PYTHONPATH="order;tinyai" OMP_NUM_THREADS=1; R="python -W ignore -X utf8 -B oneword/attack"
for s in 300 310 320 330 340; do $R/a.py power C $s 5 60 > oneword/attack/pC$s.log 2>&1 </dev/null & done
wait
# $R/b.py ZL 60 > oneword/attack/line_likeness_ZL.txt; $R/b.py IT 60 > oneword/attack/line_likeness_IT.txt
