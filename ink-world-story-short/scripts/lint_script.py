#!/usr/bin/env python3
"""Story-Short script linter.  usage: python3 lint_script.py script.txt [--selftest]
script.txt: one sentence per line:   BEAT | N | text      (N narrator, D spoken line, M narrator line that contains speech)
beats in order of use: HOOK CHORUS PLANT QUESTION WORLD JAB LOW COUNT TURN JAB2 BLOW MECH CLOSE
optional first line:  # words=218 partial=1   (only for scripts with a missing end)"""
import re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
def toks(t): return [w for w in re.findall(r"[A-Za-z0-9'’\-]+",t)]
SY={'savings':2,'slowest':2,'horse':1,'race':1,'whole':1,'because':2,'hasn\'t':2,'single':2,'smiling':2,'mirror':2,'biggest':2,'favorite':2,'favorite\'s':2,'stays':1,'practically':4,'every':2,'everyone':3,'didn\'t':2,'wasn\'t':2,'nobody\'s':3,'anymore':3,'emperor':3,"emperor's":3,'empire':2,'dragon\'s':2,'laughed':1,'dropped':1,'called':1,'coiled':1,'happened':2,'dragged':1,'lived':1,'snapped':1,'rubble':2,'underneath':3,'earthquake':2,'pendulum':3,'expensive':3,'whoever':3,"country's":2,'business':2,'engineer':3,'purple':2,'clickety-clack':4,'finger-wide':3,'newspapers':3,'meanwhile':2,'39':3,'July':2,'racing':2,'companies':3,'company':3,'maybe':2,'racetrack':2,'jockey':2,'flashes':2,'pulling':2,'betting':2,'ripple':2,'people':2,'inventor':3,'someone':2,'shrinking':2,'thrilled':1,'spells':1,'glide':1,'time':1,'paper':2,'something':2,'harder':2,'giant':2,'alone':2,'outside':2,'inside':2,'later':2,'hungry':2,'being':2,"wouldn't":2,"couldn't":2}
def syl(w):
    w0=w; lw=w.lower()
    for k in (w,lw):
        if k in SY: return SY[k]
    x=re.sub(r"[^a-z]","",lw)
    if not x: return 2
    n=len(re.findall(r"[aeiouy]+",x))
    if x.endswith('e') and not x.endswith('le') and n>1: n-=1
    if x.endswith('ed') and n>1 and x[-3] not in 'td': n-=1
    if x.endswith('es') and n>1 and x[-3] not in 'szxcgh': n-=1
    return max(1,n)
FIN={'is','are',"he's","it's","isn't","aren't","hasn't","haven't",'has','have','comes','goes','wins','starts',"nobody's","won't","can't","doesn't","don't"}
PAS={'was','were',"wasn't","weren't",'had',"hadn't","didn't",'did'}
REASON=r"\b(because|so that|in order to|to stop|to prevent|to save|which is why)\b"
LECT=r"\b(physics|science|scientists?|principle|theory|energy|pressure|forces?|phenomenon|expansion|thermal|seismic|probability|in fact|actually|technically|known as|this is called|studies|research)\b"
HYPE=r"\b(very|really|incredibly|insane|crazy|amazing|unbelievable|literally|shocking|mind-blowing|epic)\b"
CTA=r"\b(subscribe|follow|like this|comment|tell me|let me know|part two|part 2|link in|share this)\b"
TAGV=r"\b(said|says|asked|asks|replied|replies|answered|exclaimed)\b"
LINK={'and','but','so','then','now','well','meanwhile','until','inside','up','in','by','at','not','you see','weeks','the next','one night'}
STOP=set("the a an and is are was were be his her he she they them it its it's to of in on at by so that then this for from with out up all no not you you're your i had has have while if as but he'd what who when just been one only did do".split())
def content(ws): return {re.sub(r"('s|s|ing|ed)$",'',w.lower()) for w in ws if w.lower() not in STOP and len(w)>2}
def lint(S,words=None,partial=False):
    W=[toks(t) for _,_,t in S]; L=[len(w) for w in W]; heard=sum(L); tot=words or heard
    cum=[sum(L[:i]) for i in range(len(L)+1)]; pc=lambda i:100*cum[i]/tot
    beats=[b for b,_,_ in S]; idx=lambda *b:[i for i,x in enumerate(beats) if x in b]
    low=[w.lower() for ws in W for w in ws]; text=' '.join(t for _,_,t in S); nar=' '.join(t for _,k,t in S if k!='D').lower()
    R=[]
    def rule(id,hard,val,ok,rng,msg,na=False): R.append((id,'HARD' if hard else 'soft','N/A' if na else ('ok' if ok else 'FAIL'),val,rng,msg))
    c=L[:-1] if partial else L
    rule('R01',1,tot,210<=tot<=250,'210-250','Total words out of range: at 3.2-3.8 words/s the film misses 60-68 s')
    n=len(c); m=sum(c)/n
    rule('R02',1,f'{n} / {m:.1f}',16<=n<=24 and 9<=m<=15,'16-24 sentences, mean 9-15','Sentence count or mean length wrong: merge crumbs or split a long one')
    rule('R03',1,max(c),max(c)<=30,'<=30','Longest sentence cannot be read in one breath')
    sh=sum(x<=5 for x in c); lo=sum(x>=18 for x in c)
    rule('R04',1,f'{sh} short / {lo} long',sh>=2 and lo>=1,'>=2 sentences of <=5 words and >=1 of >=18','Flat rhythm: add a 2-5-word punch or one long run-up')
    run=mx=0
    for x in c: run=run+1 if x>=18 else 0; mx=max(mx,run)
    rule('R05',1,mx,mx<=2,'<=2 in a row','Three long sentences in a row: put a short one between')
    h=W[0]; ht=S[0][2]
    rule('R06',1,f"{len(h)}: {h[0]} {h[1]}",8<=len(h)<=20 and h[0] in('He','She','They','Somebody','Someone'),'8-20 words, starts He/She/They (Somebody if nobody knows who)','Hook must be one person doing one physical act')
    hv=h[1].lower() in PASTV or h[1].lower().endswith('ed')
    rule('R07',1,h[1],hv,'word 2 = past-tense physical verb','Verb must come second and be past tense (sawed, put, bet)')
    rule('R08',1,len(re.findall(REASON,ht.lower())),not re.search(REASON,ht.lower()),'0','Hook gives the reason away')
    odd=bool(re.search(r"\d|\w+est\b|\bif\b|\b(two|three|four|five|six|seven|eight|nine|ten|twenty|hundred|thousand|every|own)\b",ht.lower()))
    rule('R09',0,odd,odd,'number, superlative, "own" or "if"','Hook has no odd detail to remember')
    names=[w for t in [x[2] for x in S] for w in re.findall(r"(?<=[a-z,;] )[A-Z][a-z]+",t) if w not in MONTHS]
    yrs=re.findall(r"\b1\d{3}\b|\b20\d\d\b|\bcentury\b",text)
    rule('R10',1,f'{len(set(names))} names, {len(yrs)} years',len(set(names))<=2 and not yrs,'<=2 proper nouns, 0 years','History-lesson smell: cut the year / the names')
    f=idx('CHORUS','JAB'); p=pc(f[0]) if f else 999
    rule('R11',1,round(p,1),p<=25,'first mockery starts <=25 % of words','Nobody doubts the hero early enough')
    d=[i for i,x in enumerate(S) if x[1]=='D']; ds=100*sum(L[i] for i in d)/tot
    rule('R12',1,f'{len(d)} lines, {ds:.1f}%, max {max([L[i] for i in d] or [0])}',2<=len(d)<=5 and 3<=ds<=14 and max(L[i] for i in d)<=17,'2-5 lines, 3-14 % of words, each <=17 words','Dialogue missing, too much, or a speech')
    rule('R13',1,len(re.findall(TAGV,nar)),not re.search(TAGV,nar),'0','Speech tag found: start the line with the insult itself')
    ys=[i for i,t in enumerate(S) if t[2].startswith('You see,')]; yp=[round(pc(i),1) for i in ys]
    rule('R14',1,yp,len(ys)==1 and (2<=yp[0]<=13 or 68<=yp[0]<=80),'exactly 1, at 2-13 % or 68-80 %','"You see," opens the world or opens the mechanism, once')
    t=idx('TURN'); tp=pc(t[0]) if t else 0
    rule('R15',1,f"{tp:.1f}% {S[t[0]][2].split()[0] if t else ''} {L[t[0]] if t else 0}w",bool(t) and 48<=tp<=58 and S[t[0]][2].startswith('Then') and 5<=L[t[0]]<=15,'"Then ...", 5-15 words, at 48-58 % of words','The turn is missing or off centre')
    j=idx('JAB2'); je=pc(j[-1]+1) if j else 0
    rule('R16',1,round(je,1),68<=je<=76,'last mockery ends at 68-76 %','The last laugh must end just before the truth starts')
    k=idx('MECH'); ks=pc(k[0]) if k else 0; kl=100*sum(L[i] for i in k)/tot if k else 0
    rule('R17',1,f'{ks:.1f}% len {kl:.1f}%',bool(k) and 68<=ks<=85 and kl<=25 and len(k)<=5,'starts 68-85 %, <=25 % of words, <=5 sentences','Mechanism too early, too long or missing',na=partial)
    q=idx('BLOW','MECH','CLOSE'); 
    cl=L[-1]; share=100*cl/tot
    rule('R18',1,f'{cl}w',12<=cl<=22,'12-22 words','Last sentence must be a run-up that lands on its last word',na=partial)
    first=set().union(*[content(W[i]) for i in range(len(S)) if pc(i)<35]); cb=content(W[-1])&first
    rule('R19',1,sorted(cb),len(cb)>=2,'>=2 content words of the last sentence already used in the first 35 %','Ending does not call back to the opening',na=partial)
    bad=re.findall(CTA,text.lower()); 
    rule('R20',1,f'{len(bad)} CTA, ends "{S[-1][2][-1]}"',not bad and S[-1][2][-1]=='.','0 calls to action, last mark is a full stop','Outro found: stop on the image',na=partial and not bad)
    fk=.39*heard/len(S)+11.8*sum(map(syl,low))/heard-15.59; one=100*sum(syl(w)==1 for w in low)/heard; big=100*sum(syl(w)>=3 for w in low)/heard
    rule('R21',1,f'FK {fk:.1f}, 1-syl {one:.0f}%, 3+syl {big:.1f}%',fk<=6 and one>=65 and big<=9,'FK <=6, >=65 % one-syllable words, <=9 % words of 3+ syllables','Too bookish: swap the long words')
    le=len(re.findall(LECT,text.lower())); hy=len(re.findall(HYPE,text.lower()))
    rule('R22',1,f'{le} lecture, {hy} hype',le==0 and hy==0,'0 / 0','Lecture or hype word: show the thing instead')
    mid=[toks(S[i][2]) for i in range(1,len(S)) if S[i][1]!='D' and beats[i] not in('MECH','CLOSE')]; fl=[w.lower() for ws in mid for w in ws]
    a=sum(w in FIN for w in fl); b=sum(w in PAS for w in fl)
    rule('R23',1,f'present {a} / past {b}',a==0 or b==0,'one family = 0 between hook and mechanism','Tense drifts inside the running scene')
    lk=sum(1 for ws,s in zip(W,S) if ws[0].lower() in LINK or ' '.join(ws[:2]).lower() in LINK); ls=100*lk/len(S)
    rule('R24',0,f'{ls:.0f}%',40<=ls<=65,'40-65 % of sentences open with a link word (And/But/So/Then/time/place)','List of facts (too few links) or nursery rhyme (too many)')
    import collections; cn=collections.Counter(re.sub(r"'s$|s$",'',w) for w in low if w not in STOP and len(w)>2); w0,k0=cn.most_common(1)[0]
    rule('R25',0,f'{w0} x{k0}',k0>=4,'one concrete noun >=4 times','No hero object: repeat the thing, do not vary the word')
    qs=text.count('?'); qn=sum('?' in t for _,k,t in S if k!='D')
    rule('R26',1,f'{qs} ({qn} by narrator)',qs<=2 and qn==0,'<=2 questions, 0 by the narrator','Narrator asks the viewer: give the question to a mocker')
    return R
PASTV=set("bet put sawed stuck built hid drank lifted dug drove crept threw took hung ran shot cut tied glued parked wrote sent stood sat set gave broke filled bought sold spent swept fed let left laid hit held wore blew made drew rode swam slid flew froze shook tore rolled poured painted unscrewed carried served sank poured pulled".split())
MONTHS=set("January February March April May June July August September October November December Monday Tuesday Wednesday Thursday Friday Saturday Sunday Empire Emperor".split())
def load(p):
    S=[];kw={}
    for l in open(p,encoding='utf8'):
        l=l.strip()
        if not l: continue
        if l[0]=='#':
            m=re.search(r'words=(\d+)',l); kw.update({'words':int(m.group(1))} if m else {}); kw.update({'partial':True} if 'partial=1' in l else {}); continue
        b,k,t=[x.strip() for x in l.split('|',2)]; S.append((b,k,t))
    return S,kw
def show(name,R):
    bad=[r for r in R if r[2]=='FAIL']; print(f"\n== {name}: hard fails {sum(r[1]=='HARD' for r in bad)}, soft fails {sum(r[1]=='soft' for r in bad)}, n/a {sum(r[2]=='N/A' for r in R)}")
    for r in R: print(f"{r[0]} {r[1]} {r[2]:4s} {str(r[3]):44s} [{r[4]}]"+(f"  << {r[5]}" if r[2]=='FAIL' else ''))
if __name__=='__main__':
    if '--selftest' in sys.argv:
        from data import FILMS
        for n,f in FILMS.items(): show(n,lint([(b,k,t) for _,_,b,t,k in f['S']],f['total'],f['partial']))
    for p in [a for a in sys.argv[1:] if not a.startswith('--')]:
        S,kw=load(p); R=lint(S,**kw); show(os.path.basename(p),R)
        if any(r[1]=='HARD' and r[2]=='FAIL' for r in R): sys.exit(1)
