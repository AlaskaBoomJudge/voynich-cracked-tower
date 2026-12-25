until [ "$(grep -c full_zl_ tinyai/gpu/full.txt 2>/dev/null || true)" -ge 8 ]; do sleep 20; done
for c in 48 384; do for k in 0 3; do F=tinyai/gpu/log/ctx_zl_lines_${c}_$k.txt
TXT=zl_lines CTX=$c BS=$((12288/c)) D=80 LAY=3 HEADS=4 DROP=0.25 ../torch_gpu/Scripts/python -W ignore -X utf8 -B tinyai/gpt2.py run $k 7 > $F 2>&1
echo "zl_lines ctx $c group $k $(tail -n1 $F)" >> tinyai/gpu/lines.txt; done; done; cat tinyai/gpu/lines.txt
