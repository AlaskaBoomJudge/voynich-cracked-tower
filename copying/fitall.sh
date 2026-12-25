#!/bin/bash
# two processes at once, never more
for g in "$@"; do
  for s in 11 12; do [ -f copying/fit_${g}_$s.json ] || PYTHONPATH=pixels python -W ignore -X utf8 -B copying/fitsmall.py $g $s >> copying/fit.log 2>&1 & done; wait
  python -c "
import json,sys
a=[json.load(open(f'copying/fit_${g}_{s}.json')) for s in (11,12)]; json.dump(min(a,key=lambda x:x['loss']),open('copying/fit_${g}.json','w'),indent=1)"
done
