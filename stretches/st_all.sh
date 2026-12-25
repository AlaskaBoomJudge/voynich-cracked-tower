for p in "$@"; do python -W ignore -X utf8 -B stretches/st_run.py $p > stretches/st_$p.err 2>&1; done
