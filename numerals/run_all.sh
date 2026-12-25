export PYTHONPATH=pixels OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONHASHSEED=0
python -W ignore -X utf8 -B numerals/part1.py practice > numerals/practice1.txt
python -W ignore -X utf8 -B numerals/part1.py run > numerals/shape.txt
python -W ignore -X utf8 -B numerals/part3.py shape > numerals/shape_more.txt
python -W ignore -X utf8 -B numerals/part3.py new > numerals/new.txt
python -W ignore -X utf8 -B numerals/part3.py key > numerals/key.txt
python -W ignore -X utf8 -B numerals/part2.py voynich > numerals/voynich.txt 
python -W ignore -X utf8 -B numerals/part3.py hand > numerals/hand.txt 
python -W ignore -X utf8 -B numerals/part2.py latin > numerals/codes_latin.txt 
python -W ignore -X utf8 -B numerals/part2.py castilian other > numerals/codes_castilian.txt 
python -W ignore -X utf8 -B numerals/part3.py power > numerals/power.txt 
python -W ignore -X utf8 -B numerals/table.py > numerals/facts_table.txt
