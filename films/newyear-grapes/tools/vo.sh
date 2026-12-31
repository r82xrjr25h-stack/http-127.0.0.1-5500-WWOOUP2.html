cd $(dirname $0); S=..; for s in 7 11; do TH=2 $S/vk/venv/bin/python gen_my.py $S/vck/voice-clone-kit $s > gen$s.log 2>&1 & done; wait; echo ALL
