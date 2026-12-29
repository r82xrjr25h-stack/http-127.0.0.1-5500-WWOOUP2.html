#!/bin/bash
# ov.sh NAME COLS SCALE f1 f2 ... : draws frames with the whole film in three parallel browsers and lays them out with captions
cd /tmp/claude-0/s/127019774595/scratchpad/alaung/film; N=$1 C=$2 S=$3; shift 3; F=("$@"); n=${#F[@]}; k=$(( (n+2)/3 ))
for i in 0 1 2; do G=$(IFS=,; echo "${F[*]:$((i*k)):$k}"); [ -n "$G" ] && (CAP=0 timeout 170 ./look.sh $N$i "$G" 99 $S story > work/$N$i.txt 2>&1; grep -h "ERR\|done" work/$N$i.txt | sort | uniq -c | head -4) & done; wait
cd ..; python3 - $N $C $S "${F[@]}" <<'P'
import sys,os; from PIL import Image
n,c,s,F=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),[int(x) for x in sys.argv[4:]]; L=open('work/caps.txt').read().split('\n'); w,h=int(1080*s),int(1920*s); T=Image.new('RGB',(c*w,-(-len(F)//c)*h))
for i,f in enumerate(F):
    p=next((f'film/work/{n}{k}/f{f:04d}.jpg' for k in range(3) if os.path.exists(f'film/work/{n}{k}/f{f:04d}.jpg')),None)
    if not p: print('missing',f); continue
    im=Image.open(p).convert('RGB').resize((w,h))
    if L[f]!='blank': q=Image.open(f'caps/{L[f]}.png').resize((w,int(240*s))); im.paste(q,(0,int(1237*s)),q)
    T.paste(im,(i%c*w,i//c*h))
T.save(f'work/{n}.jpg',quality=88); print(T.size)
P
