import json,os
from urllib.request import*
U=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
N=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;d=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  t=[]
  for k in(1,2):
   r2=r+k*dr;f2=f+k*df;t.append(r2*4+(f2-r2%2)//2 if 0<=r2<8 and 0<=f2<8 else-1)
  d.append(tuple(t))
 N.append(d)
Z=[i*2654435761&2147483647 for i in range(160)]
TT={};H=0;ND=0;LIM=15000;M=100000
A=Exception
def drs(p,sd):return range(4) if abs(p)==2 else(0,1) if sd>0 else(2,3)
def j(b,sd,i,p,pa,cp,out):
 f=0
 for d in drs(p,sd):
  a,l=N[i][d]
  if a>=0 and l>=0 and b[l]==0 and b[a]*sd<0:
   f=1;q=b[a];b[a]=0;b[i]=0;b[l]=p;pa.append(l);cp.append((a,q))
   if abs(p)==1 and l//4==(7 if sd>0 else 0):out.append((tuple(pa),tuple(cp)))
   else:j(b,sd,l,p,pa,cp,out)
   pa.pop();cp.pop();b[l]=0;b[a]=q;b[i]=p
 if not f and len(pa)>1:out.append((tuple(pa),tuple(cp)))
def gen(b,sd):
 c=[]
 for i,p in enumerate(b):
  if p*sd>0:j(b,sd,i,p,[i],[],c)
 if c:return c,1
 m=[]
 for i,p in enumerate(b):
  if p*sd>0:
   for d in drs(p,sd):
    a,_=N[i][d]
    if a>=0 and b[a]==0:m.append(((i,a),()))
 return m,0
def do(b,mo):
 global H
 pa,cp=mo;p=b[pa[0]];H^=Z[pa[0]*5+p+2];b[pa[0]]=0
 for a,v in cp:H^=Z[a*5+v+2];b[a]=0
 cr=abs(p)==1 and pa[-1]//4==(7 if p>0 else 0)
 q=p*2 if cr else p;H^=Z[pa[-1]*5+q+2];b[pa[-1]]=q
 return p,cr
def un(b,mo,p,cr):
 global H
 pa,cp=mo;q=b[pa[-1]];H^=Z[pa[-1]*5+q+2];b[pa[-1]]=0
 for a,v in cp:H^=Z[a*5+v+2];b[a]=v
 H^=Z[pa[0]*5+p+2];b[pa[0]]=p
T=[ord(c)-98 for c in"ajfjbbbacggdfiiehllimpplqrrrbbba"]
def ev(b,sd):
 s=0;mt=0;pc=0
 for i,p in enumerate(b):
  if p:
   pc+=1;r=i//4;f=(i%4)*2+r%2
   if p==1:s+=100+T[i];mt+=100
   elif p==-1:s-=100+T[31-i];mt-=100
   else:
    k=3*(min(f,7-f)+min(r,7-r))-6
    s+=130+k if p==2 else-130-k;mt+=130 if p==2 else-130
 s+=mt*(24-pc)//96
 return s*sd
def cv(m):return sum(abs(v) for _,v in m[1])
def ok(m,tm,sd):return -(1000000 if m==tm else 0)-cv(m)*100-(500 if m[0][-1]//4==(7 if sd>0 else 0) else 0)
def qs(b,sd,al,be):
 global ND
 ND+=1
 if ND>LIM:raise A
 ms,cp=gen(b,sd)
 if not ms:return -M
 st=ev(b,sd)
 if st>=be:return be
 if st>al:al=st
 if not cp:return al
 ms.sort(key=lambda m:-cv(m))
 for m in ms:
  p,cr=do(b,m);v=-qs(b,-sd,-be,-al);un(b,m,p,cr)
  if v>=be:return be
  if v>al:al=v
 return al
def sr(b,sd,d,al,be,pl):
 global ND
 ND+=1
 if ND>LIM:raise A
 ms,cp=gen(b,sd)
 if not ms:return -M+pl
 if d<=0:return qs(b,sd,al,be)
 k=H^sd;e=TT.get(k);tm=None
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:al=max(al,e[1])
  else:be=min(be,e[1])
  if al>=be:return e[1]
  tm=e[3]
 ao=al;bv=None;bm=ms[0]
 ms.sort(key=lambda m:ok(m,tm,sd))
 for n,m in enumerate(ms):
  p,cr=do(b,m);r=d-1-(n>2<d and not m[1]);v=-sr(b,-sd,r,-be,-al,pl+1)
  if r<d-1 and al<v<be:v=-sr(b,-sd,d-1,-be,-al,pl+1)
  un(b,m,p,cr)
  if bv is None or v>bv:bv=v;bm=m
  if v>=be:
   TT[k]=(d,v,1,m);return be
  if v>al:al=v
 TT[k]=(d,bv,(bv<=ao)*2+(bv>=be),bm)
 return bv
def choose(b,sd):
 global ND
 ms,cp=gen(b,sd)
 if len(ms)==1:return ms[0]
 bm=ms[0]
 ms.sort(key=lambda m:-cv(m))
 ND=0
 for d in range(1,17):
  al=-M;bs=-M;cb=bm
  try:
   ms.sort(key=lambda m:m is not bm)
   for m in ms:
    p,cr=do(b,m);v=-sr(b,-sd,d-1,-M,-al,1);un(b,m,p,cr)
    if v>bs:bs=v;cb=m
    if v>al:al=v
   bm=cb
  except A:break
 return bm
def mstr(m):return "".join(F[(i%4)*2+(i//4)%2]+str(i//4+1) for i in m[0])
def parse(pos):
 global H
 f=pos.split();b=[0]*32;H=0
 for i,c in enumerate(f[0]):
  b[i]=(1,2,-1,-2,0)["bBwW.".find(c)]
  if b[i]:H^=Z[i*5+b[i]+2]
 return b,1 if f[1]=="b" else -1
def post(p,y):
 q=Request(U+p,data=json.dumps(y).encode())
 try:
  with urlopen(q) as s:return json.load(s)
 except Exception as e:return {"error":str(e)}
def main():
 while 1:
  g=post("/game",{})
  if g.get("status")=="done":break
  while g.get("status")=="your_move":
   b,sd=parse(g["position"]);mo=choose(b,sd);mv=mstr(mo)
   if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
   h=post("/move",{"game":g["game"],"move":mv})
   g=h if "status" in h else post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
main()
