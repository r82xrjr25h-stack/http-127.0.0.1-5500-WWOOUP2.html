#!/bin/bash
# make.sh STEP [args] — run inside a copy of engine/. Everything it writes goes to work/ frames/ out/.
#   voice IN.mp3 RAW.json SCRIPT.txt   tighten the voice, write work/vo.wav, work/words.json, web/words.js
#   serve                              start the page server (port $PORT, default 8765)
#   look "10,48,98"  [scale]           a few frames + contact sheet work/look.jpg (scale .3 = fast, 1 = final size)
#   lint                               acting and framing check of every frame, no drawing
#   draft                              the whole film small (about 3 min) -> work/draft_1.jpg ...: every 8th frame, read like a comic
#   render [procs=3]                   all frames, resumable: run it again and only missing frames are drawn
#   sound                              audio.py + mix -> work/mix.wav, captions -> work/cap.ass
#   encode "Title" [Mbps]              out/Title.mp4 (two-pass)      qa "Title"   size, loudness, flashes, hard cuts
set -e; cd "$(dirname "$0")"; export PORT=${PORT:-8765}; PY=${PY:-$([ -x .venv/bin/python ] && echo .venv/bin/python || echo python3)}; MOD=${MOD:-story}; mkdir -p work frames out
n(){ grep -oP 'export const N = \K\d+' web/$MOD.js; }; up(){ curl -s -o /dev/null localhost:$PORT/index.html || { nohup node server.mjs $PORT > work/server.log 2>&1 & echo $! > work/server.pid; sleep 1; }; }
case "$1" in
 voice) $PY tools/vo.py "$2" "$3" "$4" work/vo.wav work/words.json; $PY -c "import json;w=json.load(open('work/words.json'));open('web/words.js','w').write('// written by make.sh voice: do not edit\nexport const WORDS = '+json.dumps(w)+';\n');print(len(w),'words, voice ends',w[-1]['e'],'s -> set N =',int((w[-1]['e']+.95)*30),'in web/story.js')";;
 serve) up; echo "http://localhost:$PORT";;
 look) up; rm -rf work/look; mkdir -p work/look; SC=${3:-.3} node render.mjs work/look "$2" $MOD | grep -v 404 | tail -4; $PY tools/sheet.py work/look work/look.jpg 8 300;;
 lint) up; T=$(n); a=$((T/3)); b=$((2*T/3)); for r in 0-$a $((a+1))-$b $((b+1))-$((T-1)); do node tools/lint.mjs $r $MOD > work/lint_$r.txt 2>&1 & done; wait; cat work/lint_*.txt; rm -f work/lint_*.txt;;
 draft) up; T=$(n); rm -rf work/draft; mkdir -p work/draft; for i in 0 1 2; do SC=.3 node render.mjs work/draft $((i*T/3))-$(((i+1)*T/3-1)) $MOD > work/d$i.log 2>&1 & done; wait; rm -f work/draft_*.jpg; ffmpeg -v error -y -framerate 30 -i work/draft/f%04d.jpg -vf "select='not(mod(n,8))',scale=158:-1,tile=16x5" -vsync 0 work/draft_%d.jpg; ls work/draft_*.jpg;;
 render) up; T=$(n); K=${2:-3}; for ((i=0;i<K;i++)); do (for t in 1 2 3 4 5 6; do RESUME=1 Q=0.96 node render.mjs frames $((i*T/K))-$(((i+1)*T/K-1)) $MOD > work/r$i.log 2>&1 && break; sleep 3; done) & done; wait; echo "$(ls frames | wc -l) of $T frames";;
 sound) n > work/N; $PY audio.py; $PY tools/mix.py work/vo.wav work/music.wav work/sfx.wav work/mix.wav $($PY -c "print($(n)/30)"); $PY tools/captions.py work/words.json work/cap.ass;;
 encode) bash tools/encode.sh "$2" "${3:-14.5}";;
 qa) $PY tools/qa.py "out/$2.mp4"; $PY tools/flash.py frames; $PY tools/glitch.py frames; $PY tools/skypop.py frames;;
 *) sed -n 2,12p make.sh;;
esac
