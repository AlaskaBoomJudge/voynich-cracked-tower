PY=../torch_gpu/Scripts/python
for t in zl_mix latin_mix; do for c in 48 384; do for k in 0 3; do F=tinyai/gpu/log/ctx_${t}_${c}_$k.txt
TXT=$t CTX=$c BS=$((12288/c)) D=80 LAY=3 HEADS=4 DROP=0.25 $PY -W ignore -X utf8 -B tinyai/gpt2.py run $k 7 > $F 2>&1
echo "$t ctx $c group $k $(tail -n1 $F)" >> tinyai/gpu/mix.txt; done; done; done
