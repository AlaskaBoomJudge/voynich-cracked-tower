until [ "$(wc -l < tinyai/gpu/bake.txt)" -ge 24 ]; do sleep 20; done
PY=../torch_gpu/Scripts/python
for t in zl latin; do for c in 12 24 48 96 192 384 768 1536; do for k in 0 3; do
 F=tinyai/gpu/log/ctx_${t}_${c}_$k.txt; b=$((12288/c)); [ $b -gt 256 ] && b=256
 TXT=$t CTX=$c BS=$b D=80 LAY=3 HEADS=4 DROP=0.25 $PY -W ignore -X utf8 -B tinyai/gpt2.py run $k 8 > $F 2>&1
 pre=$([ $t = zl ] || echo latin_); mv tinyai/gpu/${pre}f${k}_s8.npz tinyai/gpu/ctx_${t}_${c}_$k.npz 2>/dev/null
 echo "$t ctx $c group $k $(tail -n1 $F)" | tee -a tinyai/gpu/ctx.txt; done; done; done
