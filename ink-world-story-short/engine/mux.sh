#!/bin/bash
# ./mux.sh FROM NAME [wav]: draft pictures + captions + a fixed copy of the sound, plus dense sheets work/st/NAME_*.jpg
cd "$(dirname "$0")"; o=work/dr_$2; cp ${3:-work/mix.wav} $o/a.wav; S=$(python3 -c "print($1/30)")
ffmpeg -v error -y -framerate 15 -i $o/seq/%05d.jpg -ss $S -i $o/a.wav -vf "setpts=PTS+$S/TB,ass=work/cap.ass:fontsdir=capfont,setpts=PTS-$S/TB" -c:v libx264 -crf 22 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 160k -shortest $o/$2.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 $o/$2.mp4
rm -f work/st/$2_*.jpg; ffmpeg -v error -y -i $o/$2.mp4 -vf "fps=7.5,scale=150:-2,tile=14x5" -q:v 3 work/st/$2_%d.jpg; ls work/st/$2_*
