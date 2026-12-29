#!/bin/bash
# ./look.sh NAME "10,48,98" [COLS=6] [SCALE=.33] [MODULE=story] : draws frames, burns the captions of the film into them (CAP=0 = without) and tiles them to work/NAME/s.jpg (single frames: work/NAME/f0048.jpg). PROCS=1 by default: 4 shared cores.
cd "$(dirname "$0")"; PORT=$(cat PORT); export PORT; curl -s -o /dev/null localhost:$PORT/index.html || { nohup node server.mjs $PORT > server.log 2>&1 & echo $! > server.pid; sleep 1; }
o=work/$1; rm -rf "work/$1"; mkdir -p $o; IFS=, read -ra F <<< "$2"; n=${PROCS:-1}; declare -a a P; for i in "${!F[@]}"; do k=$((i%n)); a[$k]+="${a[$k]:+,}${F[$i]}"; done
for ((k=0;k<n;k++)); do [ -n "${a[$k]}" ] && SC=${4:-.33} timeout ${TMO:-560} taskset -c ${CORE:-0-3} node render.mjs $o "${a[$k]}" ${5:-story} > $o/log$k 2>&1 & P+=($!); done; wait "${P[@]}"; cat $o/log* | grep -v 404 | sort | uniq -c | head -12
if [ "${CAP:-1}" = 1 ] && [ "${5:-story}" = story ]; then for p in $o/f*.jpg; do b=$(basename $p .jpg); t=$((10#${b#f})); ffmpeg -v error -y -i $p -vf "setpts=PTS+$t/30/TB,ass=/tmp/claude-0/s/127019774595/scratchpad/curry/film/work/cap.ass:fontsdir=/tmp/claude-0/s/127019774595/scratchpad/castle/film/capfont" -frames:v 1 -update 1 -q:v 3 $o/c.jpg && mv $o/c.jpg $p; done; fi
ffmpeg -v error -y -pattern_type glob -i "$o/f*.jpg" -vf "tile=${3:-6}x$(( (${#F[@]}+${3:-6}-1)/${3:-6} ))" -frames:v 1 -q:v 3 $o/s.jpg; ls -la $o/s.jpg
