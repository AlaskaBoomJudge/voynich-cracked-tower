# measures every finished copy once; one process
PY=../torch_gpu/Scripts/python
me(){ [ -f $2 ] || $PY -W ignore -X utf8 -B twins/ai/measure.py $1 $2 $3; }
export D=80 LAY=3 HEADS=4 TXT=zl; for k in 0 1 2 3 4 5 6 7; do me tinyai/gpu/f${k}_s1.pt twins/ai/gpu/m_zl_small_${k}_1.npz $k; done
for t in twA twB twV; do for g in small big; do [ $g = big ] && export D=160 LAY=4 HEADS=5 || export D=80 LAY=3 HEADS=4; for k in 0 3; do for s in 1 2; do p=twins/ai/gpu/${t}_${g}_f${k}_s$s.pt; [ -f $p ] && TXT=$t me $p twins/ai/gpu/m_${t}_${g}_${k}_$s.npz $k; done; done; done; done
