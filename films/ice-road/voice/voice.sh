V=${KITDIR:?folder that holds voice-clone-kit and its venv}; P=$V/venv/bin/python; K=$V/voice-clone-kit; R="env OMP_NUM_THREADS=3 MKL_NUM_THREADS=3 $P"
for s in 7 11; do $R gen_my.py $K $s > gen$s.log 2>&1; $R score_my.py $K vo/*_s$s.wav > score$s.log 2>&1; done
for s in 23 5; do W=$($P -c "
import json,glob
print(','.join(str(i) for i in range(27) if min([json.load(open(f))['cer'] for f in glob.glob(f'vo/{i:02d}_s*.json')] or [9])>.14))"); echo "seed $s weak $W"; [ -z "$W" ] && break; $R gen_my.py $K $s $W > gen$s.log 2>&1; $R score_my.py $K vo/*_s$s.wav > score$s.log 2>&1; done
$P -c "
import json,glob
for i in range(27): print(i,sorted((round(json.load(open(f))['cer'],2),f[6:-5]) for f in glob.glob(f'vo/{i:02d}_s*.json')))"; echo ALLDONE
