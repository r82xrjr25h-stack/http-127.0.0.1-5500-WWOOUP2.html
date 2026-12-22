#!/bin/bash
# moving draft: every 2nd frame at .33, captions + sound. ./draft.sh FROM TO NAME AUDIO.wav  (PROCS=3)
cd "$(dirname "$0")"; PORT=${PORT:-8765}; export PORT; curl -s -o /dev/null localhost:$PORT/index.html || { nohup node server.mjs $PORT > server.log 2>&1 & sleep 1; }
o=work/dr_$3; mkdir -p $o; rm -f $o/f*.jpg; n=${PROCS:-3}; P=()
for ((k=0;k<n;k++)); do L=$(python3 -c "
F=list(range($1,$2,2)); m=len(F)//$n+1; print(','.join(map(str,F[$k*m:($k+1)*m])))"); SC=.33 node render.mjs $o "$L" story > $o/log$k 2>&1 & P+=($!); done; wait "${P[@]}"; cat $o/log* | grep -v 404 | sort | uniq -c | head
i=0; rm -rf $o/seq; mkdir $o/seq; for p in $o/f*.jpg; do ln -s ../$(basename $p) $o/seq/$(printf %05d $i).jpg; i=$((i+1)); done

./mux.sh $1 $3 $4
