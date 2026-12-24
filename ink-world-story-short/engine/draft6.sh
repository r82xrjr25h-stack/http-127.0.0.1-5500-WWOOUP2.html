#!/bin/bash
# draft6.sh : every 6th frame of the whole film, small, 3 processes, plus sheets work/d0.jpg ... (needs work/N)
cd "$(dirname "$0")"; export PORT=${PORT:-8765}; N=$(cat work/N); rm -rf work/draft; mkdir -p work/draft
curl -s -o /dev/null localhost:$PORT/index.html || { nohup node server.mjs $PORT > server.log 2>&1 & echo $! > server.pid; sleep 1; }
P=(); for k in 0 1 2; do SC=.26 node render.mjs work/draft "$(seq -s, $((k*6)) 18 $((N-1)))" story > work/dr$k.log 2>&1 & P+=($!); done; wait "${P[@]}"
i=0; ls work/draft/f*.jpg | split -l 112 - work/sheet_; for s in work/sheet_*; do ffmpeg -v error -y -f concat -safe 0 -i <(sed "s|^|file '$PWD/|;s|\$|'|" $s) -vf "scale=180:-1,tile=14x8" -frames:v 1 work/d$i.jpg; i=$((i+1)); done; rm -f work/sheet_*; ls work/d[0-9]*.jpg
