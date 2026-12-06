import os,json,random,urllib.request as U
R=range
def C(i):
 r=i//4;return 2*(i%4)+(r&1),r
def Q(f,r):return r*4+(f-(r&1))//2
A=[[-1]*4 for _ in R(32)]
L=[[-1]*4 for _ in R(32)]
for i in R(32):
 f,r=C(i)
 for d,(x,y) in enumerate(((-1,1),(1,1),(-1,-1),(1,-1))):
  if 0<=f+x<8 and 0<=r+y<8:
   A[i][d]=Q(f+x,r+y)
   if 0<=f+2*x<8 and 0<=r+2*y<8:L[i][d]=Q(f+2*x,r+2*y)
D=(0,1),(2,3),R(4)
def gen(b,s):
 cp=[]
 for i,p in enumerate(b):
  if not p or (p<3)*2-1!=s:continue
  k=p%2==0;ds=D[2]if k else D[s<0]
  st=[(i,b,(i,))]
  while st:
   pos,bd,pa=st.pop();ex=0
   for d in ds:
    a=A[pos][d];l=L[pos][d]
    if a>=0 and l>=0 and bd[a] and (bd[a]<3)*2-1==-s and not bd[l]:
     nb=bd[:];nb[l]=nb[pos];nb[pos]=0;nb[a]=0;ex=1
     if not k and l//4==(7 if s>0 else 0):cp.append(pa+(l,))
     else:st.append((l,nb,pa+(l,)))
   if not ex and len(pa)>1:cp.append(pa)
 if cp:return cp
 qt=[]
 for i,p in enumerate(b):
  if not p or (p<3)*2-1!=s:continue
  ds=D[2]if p%2==0 else D[s<0]
  for d in ds:
   a=A[i][d]
   if a>=0 and not b[a]:qt.append((i,a))
 return qt
def app(b,m):
 nb=b[:];p=nb[m[0]];nb[m[0]]=0
 for x,y in zip(m,m[1:]):
  fx,rx=C(x);fy,ry=C(y)
  if abs(ry-rx)==2:nb[Q((fx+fy)//2,(rx+ry)//2)]=0
 if p%2 and m[-1]//4==(7 if p<3 else 0):p+=1
 nb[m[-1]]=p;return nb
PM=7,10,14,10,0,4,0,-3,-3,0,4,0,6,10,6,3,9,12,16,12,18,22,18,15,29,32,36,32,30,34,30,27
PK=[(6-abs(2*f-7)-abs(2*r-7))//2*3 for f,r in (C(i) for i in R(32))]
V=[[0]*32,[100+PM[i] for i in R(32)],[300+PK[i] for i in R(32)],[-100-PM[31-i] for i in R(32)],[-300-PK[31-i] for i in R(32)]]
VM=0,100,300,-100,-300
def ev(b):
 t=m=n=0
 for i,p in enumerate(b):
  if p:t+=V[p][i];m+=VM[p];n+=1
 return t+m*(24-n)//32
_r=random.Random(7)
Z=[[_r.getrandbits(64)if j else 0 for j in R(5)]for _ in R(32)]
ZS=_r.getrandbits(64)
def hs(b,s):
 h=ZS*(s<0)
 for i,p in enumerate(b):
  if p:h^=Z[i][p]
 return h
def apph(b,m,h):
 nb=app(b,m);h^=ZS^Z[m[0]][b[m[0]]]^Z[m[-1]][nb[m[-1]]]
 for x,y in zip(m,m[1:]):
  fx,rx=C(x);fy,ry=C(y)
  if abs(ry-rx)==2:q=Q((fx+fy)//2,(rx+ry)//2);h^=Z[q][b[q]]
 return nb,h
TT={};ND=[0];BUD=14000;INF=10**9;MATE=100000;KL={}
class TO(Exception):pass
def S(b,s,dep,a,be,ply,h):
 ND[0]+=1
 if ND[0]>BUD and ND[0]&511==0:raise TO
 ms=gen(b,s)
 if not ms:return -MATE+ply
 cap=abs(ms[0][1]//4-ms[0][0]//4)==2
 if dep<=0:
  if not cap:return ev(b)*s
  dep=1
 e=TT.get(h);bm=e and e[3]
 if e and e[0]>=dep:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  else:be=min(be,e[1])
  if a>=be:return e[1]
 def sc(m):
  v=10**7*(m==bm)
  fx,rx=C(m[0]);fy,ry=C(m[1])
  if cap:v+=1000+10*(100 if b[Q((fx+fy)//2,(rx+ry)//2)]%2 else 300)
  if b[m[0]]%2 and m[-1]//4%7==0:v+=500
  if m==KL.get(ply):v+=450
  return v
 ms.sort(key=sc,reverse=True)
 a0=a;best=-INF;bb=ms[0]
 for m in ms:
  nb,h2=apph(b,m,h)
  v=-S(nb,-s,dep-1,-be,-a,ply+1,h2)if best==-INF else-S(nb,-s,dep-1,-a-1,-a,ply+1,h2)
  if best>-INF and a<v<be:v=-S(nb,-s,dep-1,-be,-a,ply+1,h2)
  if v>best:best=v;bb=m
  if v>a:a=v
  if a>=be:
   if not cap:KL[ply]=m
   break
 TT[h]=(dep,best,(best<=a0)*2+(best>=be),bb)
 if len(TT)>3e5:TT.clear()
 return best
def best(b,s):
 ND[0]=0;TT.clear()
 ms=gen(b,s)
 if len(ms)==1:return ms[0]
 bm=ms[0];h0=hs(b,s);dep=2;RS={}
 while dep<=30:
  try:
   ms.sort(key=lambda m:-RS.get(m,0));a=-INF
   for m in ms:
    nb,h2=apph(b,m,h0)
    v=-S(nb,-s,dep-1,-INF,-a,1,h2);RS[m]=v
    if v>a:a=v;bm=m
  except TO:break
  dep+=1
 return bm
def init():return[1]*12+[0]*8+[3]*12
def parse(t):
 w=t.split()
 return['.bBwW'.index(c)for c in w[0]],1 if w[1]=='b'else-1
E=os.getenv('MAKEFUN_ENV_URL','')
def rq(path,d):
 q=U.Request(E+path,data=json.dumps(d).encode(),method='POST',headers={'Content-Type':'application/json'})
 return json.loads(U.urlopen(q,timeout=120).read())
def main():
 g=rq('/game',{})
 while g.get('status')!='done':
  if g.get('status')=='your_move':
   b,s=parse(g['position'])
   t=''.join(chr(97+C(x)[0])+str(C(x)[1]+1)for x in best(b,s))
   if t not in g['legal_moves']:t=g['legal_moves'][0]
   g=rq('/move',{'game':g['game'],'move':t})
  else:g=rq('/game',{})
if __name__=='__main__'and E:main()
