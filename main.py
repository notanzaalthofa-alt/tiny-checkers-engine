import json,os,sys,urllib.request as R
E=os.environ.get('MAKEFUN_ENV_URL')or sys.exit(1)
def ix(r,f):
 return r*4+(f-(r%2==1))//2 if 0<=r<8 and 0<=f<8 and not(r+f)%2 else-1
def jp(b,s,i,r,f,p,c,o):
 m=b[i];d=((1,1),(1,-1),(-1,1),(-1,-1))if abs(m)==2 else((s,1),(s,-1))
 n=0
 for dr,df in d:
  j=ix(r+dr,f+df)
  if j>=0 and b[j] and b[j]*s<0:
   l=ix(r+2*dr,f+2*df)
   if l>=0 and not b[l]:
    n=1;q=b[j];b[j]=0;b[i]=0;b[l]=m
    lr=l>>2
    if abs(m)==1 and lr==(7 if s>0 else 0):o.append((tuple(p+[l]),tuple(c+[j])))
    else:jp(b,s,l,lr,(l&3)*2+(lr&1),p+[l],c+[j],o)
    b[l]=0;b[i]=m;b[j]=q
 if not n and len(p)>1:o.append((tuple(p),tuple(c)))
def gen(b,s):
 C=[];Q=[]
 for i,m in enumerate(b):
  if m*s>0:
   r=i>>2;f=(i&3)*2+(r&1);o=[]
   jp(b,s,i,r,f,[i],[],o);C+=o
   if not o:
    d=((1,1),(1,-1),(-1,1),(-1,-1))if abs(m)==2 else((s,1),(s,-1))
    for dr,df in d:
     j=ix(r+dr,f+df)
     if j>=0 and not b[j]:Q.append(((i,j),()))
 return C or Q
def mk(b,m,s):
 p,c=m;o=b[p[0]];b[p[0]]=0;u=[(j,b[j])for j in c]
 for j,_ in u:b[j]=0
 v=o;r=p[-1]>>2
 if abs(o)==1 and r==(7 if s>0 else 0):v=o*2
 b[p[-1]]=v;return o,u
def un(b,m,s,t):
 p,c=m;o,u=t;b[p[-1]]=0;b[p[0]]=o
 for j,v in u:b[j]=v
def ev(b):
 t=0
 for i,p in enumerate(b):
  if p:
   r=i>>2;f=(i&3)*2+(r&1);v=100 if abs(p)==1 else 170
   if abs(p)==1:v+=(r if p>0 else 7-r)*6
   if 2<=f<=5:v+=3
   t+=v if p>0 else-v
 return t
N=0;LIM=12000
class X(Exception):pass
def sr(b,s,d,a,be,q):
 global N;N+=1
 if N>=LIM:raise X
 ms=gen(b,s)
 if not ms:return-100000+d
 c=abs((ms[0][0][1]>>2)-(ms[0][0][0]>>2))==2
 if d<=0:
  v=ev(b)*s
  if not c or q>10:return v
  a=max(a,v);dd=0;qq=q+1
 else:dd=d-1;qq=q
 if c:ms.sort(key=lambda z:-len(z[1]))
 w=-10**9
 for z in ms:
  t=mk(b,z,s)
  try:v=-sr(b,-s,dd,-be,-a,qq)
  finally:un(b,z,s,t)
  if v>w:w=v
  if w>a:a=w
  if a>=be:break
 return w
def sq(n):
 f=ord(n[0])-97;r=int(n[1])-1;return r*4+(f-(r%2==1))//2
def nm(i):
 return chr(97+(i&3)*2+(i>>2&1))+str((i>>2)+1)
def md(a,z):
 ra=a>>2;rz=z>>2;fa=(a&3)*2+(ra&1);fz=(z&3)*2+(rz&1)
 return ix((ra+rz)//2,(fa+fz)//2)
def ch(b,s,lm):
 global N
 if len(lm)==1:return lm[0]
 ms=[]
 for mv in lm:
  p=tuple(sq(mv[k:k+2])for k in range(0,len(mv),2))
  j=len(p)>1 and abs((p[1]>>2)-(p[0]>>2))==2
  ms.append((mv,p,tuple(md(a,z)for a,z in zip(p,p[1:]))if j else()))
 N=0;bm=lm[0]
 try:
  for d in range(2,9):
   bb=-10**9;bv=bm
   for mv,p,c in ms:
    t=mk(b,(p,c),s)
    try:v=-sr(b,-s,d-1,-10**9,10**9,0)
    finally:un(b,(p,c),s,t)
    if v>bb:bb=v;bv=mv
   bm=bv
 except X:pass
 return bm
def post(p,y):
 q=R.Request(E+p,data=json.dumps(y).encode(),headers={'content-type':'application/json'})
 try:
  with R.urlopen(q)as r:return json.load(r)
 except Exception as e:return{'_err':str(e)}
def bd(po):
 t={'b':1,'B':2,'w':-1,'W':-2,'.':0}
 return[t[c]for c in po.split()[0]]
while 1:
 g=post('/game',{})
 if g.get('status')=='done':break
 if '_err'in g:sys.exit(1)
 while g.get('status')=='your_move':
  s=1 if g['colour']=='black' else-1
  mv=ch(bd(g['position']),s,g['legal_moves'])
  h=post('/move',{'game':g['game'],'move':mv})
  if '_err'in h:
   h=post('/move',{'game':g['game'],'move':g['legal_moves'][0]})
  g=h
