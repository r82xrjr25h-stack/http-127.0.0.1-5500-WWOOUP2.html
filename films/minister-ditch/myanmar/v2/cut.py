"""cut.py : which picture belongs to which word -> film/web/v2cut.js. A row: [name, first new frame, [[new frame, source frame], ...], dissolve length]"""
import json
D=json.load(open('work/time.json')); N=D['N']; T=D['T']; p=lambda i,j=0:T[i][j][0]; e=lambda i:T[i][-1][1]; g=lambda i:round(p(i)-3)      # a line's picture starts 3 frames before its first word
R=[]
def row(name,a,keys,n=7): R.append([name,int(round(a)),[[round(x,2),round(y,2)] for x,y in keys],n])
row('hook',0,[(0,0),(20,20),(p(1,1)+3,121),(g(2)+3,143)],0)
row('pit',g(2),[(g(2),146),(p(2,1),146+p(2,1)-g(2))],5)
row('pit',p(2,1)-4,[(p(2,1)-4,238),(p(2,1)+10,252),(g(3),252+g(3)-p(2,1)-10)],5)
row('throne',g(3),[(g(3),331),(p(3,1)+6,391),(p(3,2),391+p(3,2)-p(3,1)-6)],7)
row('digpit',p(3,2)-4,[(p(3,2)-4,297),(g(4),297+g(4)-p(3,2)+4)],7)
row('burn',g(4),[(g(4),431),(p(4,2)-4,431+(p(4,2)-4-g(4)))],7)
row('noroof',p(4,2)-4,[(p(4,2)-4,406),(p(4,2)+8,418),(g(5),418+g(5)-p(4,2)-8)],7)
row('wallfar',g(5),[(g(5),484),(p(5,2)-3,484+min(27,p(5,2)-3-g(5)))],7)
row('wallfar',p(5,2)-4,[(p(5,2)-4,562),(g(6),562+min(30,g(6)-p(5,2)+4))],7)
row('rooffar',g(6),[(g(6),511),(p(6,2)-3,511+min(38,p(6,2)-3-g(6)))],7)
row('rooffar',p(6,2)-4,[(p(6,2)-4,570),(g(7),570+min(28,g(7)-p(6,2)+4))],7)
row('heap',g(7),[(g(7),0),(g(8),g(8)-g(7))],7)
row('ruins',g(8),[(g(8),603),(p(8,1)-4,603+(p(8,1)-4-g(8))),(p(8,2)+6,675),(g(9),675+min(24,g(9)-p(8,2)-6))],7)
row('earth',g(9),[(g(9),0),(g(10),g(10)-g(9))],8)
row('door',g(10),[(g(10),1731-(p(10,1)-g(10))),(p(10,1),1731),(g(11),1731+g(11)-p(10,1))],8)
row('dam',g(11),[(g(11),1251-min(56,(p(11,2)-g(11)))),(p(11,2)+1,1251),(p(11,2)+15,1265)],8)
row('bus',p(11,2)+15,[(p(11,2)+15,1267),(g(12),1267+min(90,1.15*(g(12)-p(11,2)-15)))],3)
k=p(12,2)                                                                       # "to the palace gate": the raft comes round, the gate at the end of the water
row('bus',g(12),[(g(12),1549),(p(12,1)+6,1549+(p(12,1)+6-g(12)))],9)
row('raft',p(12,1)+6,[(p(12,1)+6,1592),(p(13,1)-1,1655),(g(14),1655+g(14)-p(13,1)+1)],7)
row('pile',g(14),[(g(14),1814),(p(14,1)+4,1846),(p(14,2)+3,1889),(p(14,2)+12,1898),(p(15,1),1919),(p(15,1)+14,1930),(p(16,1),1955),(g(17),1955+g(17)-p(16,1))],8)
row('emp',g(17),[(g(17),1927),(p(17,1),1927+max(22,p(17,1)-g(17))),(g(18),1998)],8)
row('emp2',g(18),[(g(18),1998),(p(18,2),2018),(g(19)+2,2046)],0)
row('town',g(19),[(g(19),0),(g(20),g(20)-g(19))],9)
row('who',g(20),[(g(20),0),(g(21),g(21)-g(20))],8)
row('ask',g(21),[(g(21),1087),(g(22),1087+min(33,.9*(g(22)-g(21))))],7)
row('again',g(22),[(g(22),0),(p(22,1)+4,p(22,1)+4-g(22))],8)
row('emp',p(22,1)+4,[(p(22,1)+4,2084-min(24,p(22,2)-1-p(22,1))),(p(22,2)+3,2084),(N-1,2099)],7)
R=[r for r in R if r[0]!='emp2' or 1]
P=dict(DG=g(10)-g(9)+3,TW=g(20)-g(19)+4,GA=p(20,1)-g(20),GB=p(20,3)-g(20))
open('film/web/v2cut.js','w').write(f"// written by cut.py\nexport const N = {N}, ROWS = {json.dumps(R)}, PAR = {json.dumps(P)};\n"); json.dump(dict(N=N,R=R,P=P),open('work/cut.json','w'))
for a,b in zip(R,R[1:]+[[None,N]]):
    s=[(y2-y1)/max(.01,x2-x1) for (x1,y1),(x2,y2) in zip(a[2],a[2][1:])]; print(f"{a[0]:8s} {a[1]:5d}-{b[1]:5d} ({(b[1]-a[1])/30:4.1f}s) from {a[2][0][1]:6.0f} to {a[2][-1][1]:6.0f}  speed",' '.join('%.2f'%q for q in s),'  !!' if min(s)<.45 or max(s)>1.9 else '')
