# Voynich copies, winning recipe. Three seeds. Then the size test for Latin (its small copy underfits).
PY=../torch_gpu/Scripts/python
until [ "$(grep -c "group" tinyai/gpu/mix.txt 2>/dev/null || true)" -ge 8 ]; do sleep 20; done
go(){ F=tinyai/gpu/log/$1.txt; shift; grep -q DONE $F 2>/dev/null || $PY -W ignore -X utf8 -B tinyai/gpt2.py run "$@" > $F 2>&1; echo "$F $(tail -n1 $F)" >> tinyai/gpu/full.txt; }
zl(){ D=80 LAY=3 HEADS=4 DROP=0.1 WD=0.1 STEPS=5000 CTX=384; export D LAY HEADS DROP WD STEPS CTX; export TXT=zl; }
zl; for k in 0 1 2 3 4 5 6 7; do go full_zl_${k}_1 $k 1; done
export TXT=latin STEPS=8000
for r in "160 4 5 0.1" "224 4 7 0.1" "224 4 7 0.25" "256 5 8 0.2"; do set -- $r; export D=$1 LAY=$2 HEADS=$3 DROP=$4
 for k in 0 3; do go lat_$1_$4_$k $k 9; done; done
zl; for k in 0 1 2 3 4 5 6 7; do go full_zl_told_${k}_1 $k told 1; done
for s in 2 3; do for k in 0 1 2 3 4 5 6 7; do go full_zl_${k}_$s $k $s; go full_zl_told_${k}_$s $k told $s; done; done
