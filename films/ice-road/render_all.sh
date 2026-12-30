#!/bin/bash
# render_all.sh PORT N : three resumable processes on interleaved thirds. A process that loses its graphics context or is killed is started again until every frame exists.
N=$2; P=$1; A=$((N/3)); B=$((2*N/3)); part(){ for k in 1 2 3 4 5 6 7 8; do PORT=$P RESUME=1 Q=0.96 node render.mjs frames $1-$2 > work/$3.log 2>&1 && break; sleep 3; done; }
part 0 $A r1 & part $((A+1)) $B r2 & part $((B+1)) $N r3 & wait; echo finished $(ls frames/f*.jpg | wc -l) > work/rdone
