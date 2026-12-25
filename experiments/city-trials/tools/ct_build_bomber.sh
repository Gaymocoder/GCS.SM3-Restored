ulimit -v 3000000; W=~/.cache/claude-tools/sm3-exp/res/city-trials/work; T=~/Projects/GCS.SM3-Restored/experiments/city-trials/tools
python3 $T/ct_bomber.py $W/ub_named.sxa $W/../../../cut-mission-1/build/k18.sxa $W/ub_new.sxa && python3 $W/asm.py $W/ub_new.sxa $W/ub_new.sx && timeout 115 python3 $T/ct_play.py $W/ub_new.sxa 2>&1 | grep -v texts | cut -c1-300
