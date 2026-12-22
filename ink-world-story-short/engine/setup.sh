#!/bin/bash
# setup.sh : one-time, inside a copy of engine/. Safe to run again.
cd "$(dirname "$0")"; export PATH="$PWD/.venv/bin:$PATH"; mkdir -p work frames out
[ -d node_modules/three ] || npm i three@0.170.0 --no-fund --no-audit --silent
node -e "require('playwright')" 2>/dev/null || { npm i playwright --no-fund --no-audit --silent && npx playwright install chromium; }
[ -d .venv ] || python3 -m venv .venv; .venv/bin/pip install -q numpy scipy opencv-python-headless pillow && .venv/bin/pip install -q --no-deps tinysoundfont pretty_midi   # pretty_midi only for the General MIDI soundfont it ships
command -v ffmpeg >/dev/null || echo "MISSING: ffmpeg"; .venv/bin/python -c "import numpy,scipy,cv2,PIL,tinysoundfont; print('python ok')"; node -e "require('playwright'); console.log('browser ok')"
