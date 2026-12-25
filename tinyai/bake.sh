PY=../torch_gpu/Scripts/python
until $PY -c "import torch,sys;sys.exit(0 if torch.cuda.is_available() else 1)" 2>/dev/null; do sleep 20; done
# size: width layers heads (about .1M .2M .5M 1M 2M 3.2M); light and heavy protection; two hidden groups; same starting seed
run(){ N=$1_$5; for k in 0 3; do F=tinyai/gpu/log/bake_${N}_$k.txt; grep -q DONE $F 2>/dev/null && continue
 T0=$SECONDS; D=$2 LAY=$3 HEADS=$4 DROP=$5 WD=$6 $PY -W ignore -X utf8 -B tinyai/gpt2.py run $k 9 > $F 2>&1; mv tinyai/gpu/f${k}_s9.npz tinyai/gpu/bake_${N}_$k.npz 2>/dev/null; rm -f tinyai/gpu/f${k}_s9.pt; echo "$N group $k $(tail -n1 $F) $((SECONDS-T0))s" | tee -a tinyai/gpu/bake.txt; done; }
for p in "0.25 0.1" "0.4 0.1"; do run 0.2M 80 3 4 $p; run 0.6M 128 3 4 $p; run 1.2M 160 4 5 $p; run 2.4M 224 4 7 $p; run 4M 256 5 8 $p; run 0.1M 64 2 4 $p; done
