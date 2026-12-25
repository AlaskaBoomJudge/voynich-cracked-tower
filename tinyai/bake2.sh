sed '/^for p in/,$d' tinyai/bake.sh > tinyai/_run.sh; . tinyai/_run.sh
export STEPS=5000
run 0.2Mlong 80 3 4 0.1 0.1; run 0.2Mlong 80 3 4 0.25 0.1; run 0.4Mlong 104 3 4 0.15 0.1; run 0.1Mlong 64 2 4 0.0 0.1
