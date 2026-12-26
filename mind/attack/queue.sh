PY=../torch_gpu/Scripts/python
while read a; do $PY -W ignore -X utf8 -B mind/attack/view.py $a 2>&1 | tail -n1 >> mind/attack/train.txt; done <<L
zl line 0 1
zl word 0 1
heavy all 0 1
latintop all 0 1
light all 0 1
zl line 3 1
zl word 3 1
zl line 0 1 kind
zl all 0 1 kind
light line 0 1
zl line 3 1 kind
zl all 3 1 kind
zl itself 0 1
zl line 5 1
zl word 5 1
zl itself 3 1
L
