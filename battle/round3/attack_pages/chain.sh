# all steps in order; never more than 4 workers
P=battle/round3/attack_pages; export PYTHONPATH="pixels;tinyai;battle/round3" OMP_NUM_THREADS=1; R="python -W ignore -X utf8 -B"
for v in deal1 deal2 deal3 deal4 deal5 it s2 s2p; do VAR=$v $R $P/score.py line2_bat,line2_pub,line3_bat,grille_pub; done
$R $P/write.py line2_fit,line3_fit,grille_fit 4
for v in deal1 deal2 deal3 deal4 deal5 it s2 s2p; do VAR=$v $R $P/score.py line2_fit,line3_fit,grille_fit; done
echo end
