export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for a in "0" "1 5 3" "2 4"; do python -W ignore -X utf8 -B practice.py $a > "practice_${a// /_}.txt" 2>&1 & done; wait
