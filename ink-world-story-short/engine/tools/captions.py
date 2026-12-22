#!/usr/bin/env python3
"""captions.py words.json out.ass : 1-3 words at a time, white Franklin heavy, black outline, centre at y = 70.7 % (the same on all three references).
words.json comes from tools/vo.py: spelling is the script's, times are exact. Check the printed list by eye before the final encode."""
import json,sys,re
w=json.load(open(sys.argv[1])); ch=[];cur=[]; short=lambda t:len(re.sub(r'\W','',t))<=3
for i,x in enumerate(w):
    cur.append(x); j=' '.join(c['w'] for c in cur); nx=w[i+1] if i+1<len(w) else None
    if nx is None or re.search(r'[.,!?]$',x['w']) or len(j)+1+len(nx['w'])>13 or len(cur)==3 or (len(cur)==2 and not short(nx['w'])) or not (short(cur[-1]['w']) or short(nx['w'])): ch.append(cur);cur=[]
ts=lambda t:f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
H="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,LF Caption,96,&H00FFFFFF,&H00FFFFFF,&H00100C0C,&H60000000,0,0,0,0,100,100,0,0,1,7,3,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
L=[]
for i,c in enumerate(ch):
    s=max(0,c[0]['s']-.03); n=ch[i+1][0]['s']-.03 if i+1<len(ch) else c[-1]['e']+.9; e=min(n,max(s+.2,c[-1]['e']+.55))
    L.append(f"Dialogue: 0,{ts(s)},{ts(e)},Cap,,0,0,0,,{{\\pos(540,1357)}}{' '.join(x['w'] for x in c)}")
open(sys.argv[2],'w').write(H+'\n'.join(L)+'\n'); print(len(ch),'captions:',' | '.join(' '.join(x['w'] for x in c) for c in ch))
