# second part, shortened: other jobs share the PC. Refits only where the settings are most foreign (s2, s2p) and for deal1; counts of the suspected faults
P=battle/round3/attack_pages; export PYTHONPATH="pixels;tinyai;battle/round3" OMP_NUM_THREADS=1; R="python -W ignore -X utf8 -B"
$R $P/counts.py zl > $P/counts_zl.txt; $R $P/counts.py it > $P/counts_it.txt
$R $P/write.py line2_fit,grille_fit,line3_fit 4 s2,s2p,deal1
for v in s2 s2p deal1; do VAR=$v $R $P/score.py line2_fit,line3_fit,grille_fit; done
echo end
