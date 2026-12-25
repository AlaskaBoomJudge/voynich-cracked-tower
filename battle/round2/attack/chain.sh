# everything in a row, one job at a time (two processes)
cd "$(dirname "$0")/../../.."; export PYTHONPATH="pixels;battle" PR=2 DN=6; A=battle/round2/attack; P="python -W ignore -X utf8 -B $A"
VAR=new $P/check34.py > $A/new34.txt 2>&1
VAR=new $P/det.py echo big stream e3 markelov markelov_rep chain syll shuffled e3_pub > $A/newdet.txt 2>&1
for v in it deal1 s2 deal2; do
 VAR=$v $P/gen_ours.py 82000 12 > $A/${v}gen.txt 2>&1
 VAR=$v $P/gen_out.py 6000 12 >> $A/${v}gen.txt 2>&1
 VAR=$v $P/check34.py > $A/${v}34.txt 2>&1
 VAR=$v $P/det.py REAL skribe drift echo big e3 syll markelov > $A/${v}det.txt 2>&1
done
echo done > $A/chain.done
