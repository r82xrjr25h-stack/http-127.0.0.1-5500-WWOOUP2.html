# encode_v2.sh "Title" MBIT : captions over the pictures, two passes, sound; length from work/N
set -e; T="$1"; M=${2:-17}; N=$(cat work/N); /tmp/claude-0/s/127019774595/scratchpad/hw/film/.venv/bin/python - <<'P'
import os; from PIL import Image; os.path.exists('caps/blank.png') or Image.new('RGBA',(1080,240),(0,0,0,0)).save('caps/blank.png') # frames without a caption
L=open('work/caps.txt').read().split('\n'); N=int(open('work/N').read()); os.makedirs('work/capseq',exist_ok=True)
for k in range(N):
    p=f'work/capseq/{k:04d}.png'
    if os.path.lexists(p): os.remove(p)
    os.symlink(os.path.abspath(f'caps/{L[k]}.png'),p)
P
IN=(-framerate 30 -start_number 0 -i film/frames/f%04d.jpg -framerate 30 -start_number 0 -i work/capseq/%04d.png)
FC="[0]format=gbrp[x];[1]format=gbrap[y];[x][y]overlay=0:1237:format=gbrp,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]"
X=(-c:v libx264 -preset medium -b:v ${M}M -maxrate 28M -bufsize 34M -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -g 60 -passlogfile work/x264 -frames:v $N)
ffmpeg -v error -y "${IN[@]}" -filter_complex "$FC" -map "[v]" "${X[@]}" -pass 1 -an -f null -
ffmpeg -v error -y "${IN[@]}" -i work/mix.wav -filter_complex "$FC" -map "[v]" -map 2:a "${X[@]}" -pass 2 -c:a aac -b:a 256k -t $(python3 -c "print($N/30)") -movflags +faststart out/_tmp.mp4; mv out/_tmp.mp4 "out/$T.mp4"; ls -la out
