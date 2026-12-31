#!/bin/sh
cd "$(dirname "$0")"; N=$(python3 -c "import json;print(json.load(open('film/words.json'))['len'])"); D=$1; H=$((N/4+1))
for i in 0 1 2 3; do a=$((i*H)); z=$(( (i+1)*H<N ? (i+1)*H : N )); node scan.mjs $D $a $z ${2:-270} & done; wait; echo SCAN DONE
