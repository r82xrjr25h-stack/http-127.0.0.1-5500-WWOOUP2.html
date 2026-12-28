#!/bin/bash
# lo.sh A B LOG [STEP]: rough pass of the film for the flow check (resumable)
cd "$(dirname "$0")"; PORT=$(cat PORT) SC=.25 STEP=${4:-3} RESUME=1 timeout 560 node render.mjs work/lo $1-$2 > work/lo/$3.log 2>&1
