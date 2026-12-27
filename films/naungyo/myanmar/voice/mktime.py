import json
d=json.load(open('work/time.json')); T=d['T']; r=lambda x:int(x+.5)
open('film/web/time.js','w').write('// written by mktime.py from the voice: do not edit\nexport const N = %d; export const T = %s; export const P = %s;\n'%(d['N'],json.dumps([[r(t[0][0]),r(t[-1][1])] for t in T]),json.dumps([[p[0] for p in t] for t in T]))); print(d['N'],[(r(t[0][0]),r(t[-1][1])) for t in T])
