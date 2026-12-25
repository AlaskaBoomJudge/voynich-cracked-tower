# all copies, winning recipe: .27M, dropout .1, context 384. Three seeds, averaged later.
until [ "$(grep -c "group" tinyai/gpu/mix.txt 2>/dev/null || true)" -ge 8 ]; do sleep 20; done
PY=../torch_gpu/Scripts/python; export D=80 LAY=3 HEADS=4 DROP=0.1 WD=0.1 STEPS=5000 CTX=384
for s in 1 2 3; do for w in "zl -" "latin -" "zl told"; do set -- $w; for k in 0 1 2 3 4 5 6 7; do
 n=$1_$2_${k}_$s; F=tinyai/gpu/log/full_$n.txt; T=; [ $2 = told ] && T=told
 grep -q DONE $F 2>/dev/null || TXT=$1 $PY -W ignore -X utf8 -B tinyai/gpt2.py run $k $T $s > $F 2>&1
 echo "$n $(tail -n1 $F)" >> tinyai/gpu/full.txt; done; done; done
