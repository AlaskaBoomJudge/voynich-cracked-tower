PY=../torch_env/Scripts/python
w(){ for x in "$@"; do set -- $x; [ -f tinyai/out/f$1${2:+_$2}_s0.npz ] || TH=3 $PY -W ignore -X utf8 -B tinyai/gpt.py run $1 $2 > tinyai/out/log/f$1$2.txt 2>&1; done; }
w 0 2 4 6 "0 told" "2 told" "4 told" "6 told" & w 1 3 5 7 "1 told" "3 told" "5 told" "7 told" & wait; tail -qn1 tinyai/out/log/*.txt
