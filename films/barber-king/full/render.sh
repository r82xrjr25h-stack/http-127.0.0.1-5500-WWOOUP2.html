#!/bin/sh
# full-size frames in small parts, 4 at a time
cd "$(dirname "$0")"; N=$(python3 -c "import json;print(json.load(open('film/words.json'))['len'])")
python3 -c "
N=$N
for a in range(0,N,250): print(a,min(N,a+250))" | xargs -P4 -L1 node cap.mjs fr
echo RENDER DONE
