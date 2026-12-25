#!/bin/bash
# waits until the LAST start of STEP in slot N has its END, then copies the log
n=$1; st=$2; d=$3; mkdir -p "$d"
for i in $(seq 1 180); do
  x=$(ssh gcstuf "grep -E '(start|END) $st\$' /tmp/s$n/runq.log | tail -1" 2>/dev/null)
  case "$x" in *END*) break;; esac; sleep 20
done
scp -q gcstuf:/tmp/s$n/$st.log "$d/"; echo "s$n $x"
