cd "PROJECT"; export PYTHONPATH="pixels;tinyai" OMP_NUM_THREADS=1
python -W ignore -X utf8 -B pen/dev.py 8 "$1" > $2 2>&1
