#!/bin/bash
# tools/encode.sh "Title" [Mbps] : frames/ + mix.wav + cap.ass -> out/Title.mp4 (two-pass, one file of 100-150 MB)
set -e; T="$1"; BR="${2:-14.5}M"; mkdir -p out; VF="subtitles=work/cap.ass:fontsdir=capfont,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p"
IN=(-framerate 30 -start_number 0 -i frames/f%04d.jpg); X=(-c:v libx264 -preset medium -b:v $BR -maxrate 24M -bufsize 30M -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -g 60 -passlogfile work/x264)
[ -n "$SKIP1" ] || ffmpeg -v error -y "${IN[@]}" -vf "$VF" "${X[@]}" -pass 1 -an -f null -
ffmpeg -v error -y "${IN[@]}" -i work/mix.wav -vf "$VF" "${X[@]}" -pass 2 -map 0:v -map 1:a -c:a aac -b:a 256k -shortest -movflags +faststart "out/_tmp.mp4"; mv out/_tmp.mp4 "out/$T.mp4"; ls -la out
