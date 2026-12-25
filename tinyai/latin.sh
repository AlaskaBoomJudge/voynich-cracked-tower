until [ -f tinyai/out/f6_s0.npz ] && [ -f tinyai/out/f7_s0.npz ]; do sleep 60; done
w(){ for k in "$@"; do TXT=latin TH=2 ../torch_env/Scripts/python -W ignore -X utf8 -B tinyai/gpt.py run $k > tinyai/out/log/latin$k.txt 2>&1; done; }
w 0 2 4 6 & w 1 3 5 7 & wait; tail -qn1 tinyai/out/log/latin*.txt
