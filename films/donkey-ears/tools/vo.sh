cd /tmp/claude-0/s/013703582101/scratchpad/ears
for s in 7 11 21; do HF_HUB_OFFLINE=1 ../vk/venv/bin/python gen_my.py ../vck/voice-clone-kit $s > gen$s.log 2>&1; HF_HUB_OFFLINE=1 TH=4 ../vk/venv/bin/python score_my.py ../vck/voice-clone-kit vo/*_s$s.wav > score$s.log 2>score$s.err; done; echo VOICEDONE > vo.done
