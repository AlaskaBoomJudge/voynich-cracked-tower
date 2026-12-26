# when train.sh is through, run it again for copies that died for lack of card memory
until grep -q ALLDONE twins/ai/gpu/log/train.txt; do sleep 20; done
for i in 1 2 3 4 5 6; do [ $(grep -l DONE twins/ai/gpu/log/tw*.txt | wc -l) -ge 20 ] && break; bash twins/ai/train.sh; sleep 30; done
echo FINISHED
