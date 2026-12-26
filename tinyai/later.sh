# bet again with a Latin copy that beats the chain; flavor/order again with more page groups for the noise
until [ "$(grep -c lat_ tinyai/gpu/full.txt)" -ge 8 ]; do sleep 20; done
PY=../torch_gpu/Scripts/python; export STEPS=6000 WD=0.1
r(){ F=tinyai/gpu/log/re_$1_$2_$3.txt; grep -q DONE $F 2>/dev/null && return; TXT=$1 CTX=$2 BS=$(( 12288/$2 > 256 ? 256 : 12288/$2 )) $PY -W ignore -X utf8 -B tinyai/gpt2.py run $3 6 > $F 2>&1; echo "$1 $2 $3 $(tail -n1 $F)" >> tinyai/gpu/re.txt; }
export D=80 LAY=3 HEADS=4 DROP=0.1
for k in 0 3 1 5; do for t in zl zl_mix zl_lines; do for c in 48 384; do r $t $c $k; done; done; done
export D=160 LAY=4 HEADS=5 DROP=0.1
for k in 0 3 1 5; do for t in latin latin_mix; do for c in 48 384; do r $t $c $k; done; done; done
for k in 0 3; do for c in 12 24 96 192 768; do r latin $c $k; done; done
