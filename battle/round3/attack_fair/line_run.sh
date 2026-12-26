cd "$(dirname "$0")/../../.."
export PYTHONPATH="pixels;tinyai;battle/round3" OMP_NUM_THREADS=1
python -W ignore -X utf8 -B battle/round3/attack_fair/line_var.py fit < /dev/null > battle/round3/attack_fair/line_fit.txt 2>&1
python -W ignore -X utf8 -B battle/round3/attack_fair/line_var.py run < /dev/null > battle/round3/attack_fair/line_var.txt 2>&1
echo done >> battle/round3/attack_fair/line_var.txt
