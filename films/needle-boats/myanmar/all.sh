set -e; VK=/tmp/claude-0/-home-user-http-127-0-0-1-5500-WWOOUP2-html/063789c9-8060-5e11-9929-2f99c94d6994/scratchpad/vck
$VK/venv/bin/python gen_my.py $VK/voice-clone-kit 23 20,19 > gen23.log 2>&1; $VK/venv/bin/python score_my.py $VK/voice-clone-kit vo/*_s23.wav 2>&1 | grep -A2 cer > score23.log || true; cat score23.log
.venv/bin/python lay.py | tail -4; python3 mktime.py; ./mkpic.sh; rm -f score_done; N=$(cat work/N); mkdir -p film/frames
(.venv/bin/python audio_my.py > audio.log 2>&1; tail -2 audio.log; .venv/bin/python mix.py work/vo.wav work/music.wav work/sfx.wav work/mix.wav $(python3 -c "print($N/30)") > mix.log 2>&1; cat mix.log) &
cd film; export PORT=$(cat PORT) RESUME=1 Q=0.96
for i in 0 1 2; do (for t in 1 2 3 4 5 6; do node render.mjs frames $((i*N/3))-$(((i+1)*N/3-1)) story > work/r$i.log 2>&1 && break; sleep 3; done) & done; wait; echo "$(ls frames | wc -l) of $N frames"
