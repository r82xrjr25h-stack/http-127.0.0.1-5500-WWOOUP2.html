# needs frames/, caps/ (with blank.png), work/caps.txt and work/mix.wav
mkdir -p work/capseq out; [ -f caps/blank.png ] || ffmpeg -v error -f lavfi -i "color=black@0:s=1080x240,format=rgba" -frames:v 1 caps/blank.png
grep ^file work/caps.txt | sed "s/.*caps\/\(.*\)'/\1/" | awk '{printf "%s %04d\n",$1,NR-1}' | while read f n; do ln -sfn "$PWD/caps/$f" work/capseq/$n.png; done
set -e; T="$1"; IN=(-framerate 30 -start_number 0 -i frames/f%04d.jpg -framerate 30 -start_number 0 -i work/capseq/%04d.png)
FC="[0]format=gbrp[x];[1]format=gbrap[y];[x][y]overlay=0:1237:format=gbrp,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]"
X=(-c:v libx264 -preset medium -b:v 14.5M -maxrate 24M -bufsize 30M -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -g 60 -passlogfile work/x264)
ffmpeg -v error -y "${IN[@]}" -filter_complex "$FC" -map "[v]" "${X[@]}" -pass 1 -an -f null -
ffmpeg -v error -y "${IN[@]}" -i work/mix.wav -filter_complex "$FC" -map "[v]" -map 2:a "${X[@]}" -pass 2 -c:a aac -b:a 256k -t 70 -movflags +faststart out/_tmp.mp4; mv out/_tmp.mp4 "out/$T.mp4"; ls -la out
