PY=../torch_gpu/Scripts/python; export DROP=0.1 WD=0.1 CTX=384 STEPS=5000 TH=2 D=80 LAY=3 HEADS=4 TAG=small_
for t in opA opB opC; do TXT=$t $PY -W ignore -X utf8 -B twins/attack/gpt2.py run 0 1 > twins/attack/gpu/log/$t.txt 2>&1; tail -n1 twins/attack/gpu/log/$t.txt
TXT=$t $PY -W ignore -X utf8 -B twins/attack/measure.py twins/attack/gpu/${t}_small_f0_s1.pt twins/attack/gpu/m_$t.npz 0; done
echo ALLDONE
