import os,sys,json,http.client,urllib.parse
N=['abcdefgh'[i%4*2+i//4%2]+str(i//4+1) for i in range(32)]
R=[[abs(i//4-j//4)+abs(i%4-j%4) for j in range(32)] for i in range(32)]
D={};V={}
for p in (1,2,5,6):
 D[p]=[];V[p]=[]
 for i in range(32):
  x=i%4*2+i//4%2;y=i//4;t=[];r=y if p<4 else 7-y
  c=14-abs(2*x-7)-abs(2*y-7)
  V[p].append((100+4*r+c+10*(r==0) if p&1 else 260+2*c)*(1 if p<4 else -1))
  for dy in ((1,-1) if p&2 else ((1,) if p==1 else (-1,))):
   for dx in (-1,1):
    a=x+dx;c=y+dy
    if 0<=a<8 and 0<=c<8:
     j=c*4+a//2;a+=dx;c+=dy
     t.append((j,c*4+a//2 if 0<=a<8 and 0<=c<8 else -1))
  D[p].append(t)
def G(B,s,z=0):
 b=bytearray(B);o=[];st=[]
 def jump(i,p,m,v):
  c=p&1 and (i>=28 if s==0 else i<4);f=False
  for j,k in (() if c else D[p][i]):
   if k>=0 and not b[k] and b[j] and b[j]&4!=s:
    f=True;t=b[j];b[j]=0;jump(k,p,m+(k,),v+100+80*(t&2));b[j]=t
  if not f:
   b[i]=p+c;o.append((m,bytes(b),1,v+160*c));b[i]=0
 for i,p in enumerate(B):
  if p and p&4==s:
   b[i]=0
   for j,k in D[p][i]:
    if not b[j]:
     if not o and (not z or not st):
      if z:st=[0]
      else:st.append(((i,j),None,0,160*(p&1 and (j>=28 if s==0 else j<4))))
    elif k>=0 and not b[k] and b[j]&4!=s:
     t=b[j];b[j]=0;jump(k,p,(i,k),100+80*(t&2));b[j]=t
   b[i]=p
 return o or st
def E(b,s,q):
 e=a=n=0
 for i,p in enumerate(b):
  if p:
   z=1 if p<4 else -1;n+=1;a+=z*(100 if p&1 else 260)
   m=0
   for j,k in D[p][i]:m+=not b[j]
   e+=V[p][i]+z*(2*m or -6)
 e+=int(a*8/(n+4))
 if n<8 and a:
  u=[j for j,p in enumerate(b) if p and (p<4)!=(a>0)]
  e-=(1 if a>0 else -1)*2*sum(min((R[i][j] for j in u),default=0) for i,p in enumerate(b) if p&2 and (p<4)==(a>0))
 return int(e*(80-q)/80)*(1 if s==0 else -1)+2
L=20000
Z=P=0
T={};H={};K={}
def S(b,s,q,d,A,B,h):
 global Z
 Z+=1
 if Z>L:raise InterruptedError
 if q>=40:return 0
 if d<0:d=0
 k=(b,s,q,h);tt=T.get(k);a=A
 if tt and tt[0]>=d:
  _,v,f,m=tt
  if f==0 or f==1 and v>=B or f==-1 and v<=A:return v
 ms=G(b,s,not d)
 if not ms:return -10000
 if P+h>=400:return 0
 if not ms[0]:
  v=E(b,s,q);T[k]=(0,v,0,None);return v
 C=ms[0][2];t=tt[3] if tt else None
 ms.sort(key=lambda m:(m[0]==t,m[3],m[0]==K.get(h),H.get((s,m[0]),0),(V[b[m[0][0]]][m[0][-1]]-V[b[m[0][0]]][m[0][0]])*(1-s//2)),reverse=True)
 v=-20000;m0=ms[0][0]
 for j,(m,c,t,o) in enumerate(ms):
  if c is None:
   c=bytearray(b);c[m[0]]=0;c[m[-1]]=b[m[0]]+(o>0);c=bytes(c)
  dep=d-(len(ms)>1);cq=0 if t else q+1
  if j:
   r=int(d>=3 and j>=4 and not o and not C and m!=K.get(h))
   x=-S(c,s^4,cq,dep-r,-A-1,-A,h+1)
   if x>A and (r or x<B):x=-S(c,s^4,cq,dep,-B,-A,h+1)
  else:x=-S(c,s^4,cq,dep,-B,-A,h+1)
  if abs(x)>9000:x-=1 if x>0 else -1
  if x>v:v=x;m0=m
  A=max(A,x)
  if A>=B:
   K[h]=m;H[s,m]=H.get((s,m),0)+d*d;break
 T[k]=(d,v,-1 if v<=a else 1 if v>=B else 0,m0)
 return v
def choose(pos,ls,ply=0):
 global T,H,K,Z,P
 a,s,q=pos.split();b=bytes('.bB..wW'.index(p) for p in a);s=0 if s=='b' else 4
 ms=G(b,s);ns={''.join(N[i] for i in m[0]):m[0] for m in ms}
 if set(ns)!=set(ls):return ls[0]
 if len(ls)==1:return ls[0]
 T={};H={};K={};Z=0;P=ply;m0=next(iter(ns.values()))
 for d in range(1,65):
  try:v=S(b,s,int(q),d,-20000,20000,0);m0=T[b,s,int(q),0][3]
  except InterruptedError:break
  if abs(v)>9000:break
 return next(k for k,m in ns.items() if m==m0)
def run():
 u=urllib.parse.urlsplit(os.environ['MAKEFUN_ENV_URL'])
 c=(http.client.HTTPSConnection if u.scheme=='https' else http.client.HTTPConnection)(u.netloc)
 def post(p,v):
  c.request('POST',u.path.rstrip('/')+p,json.dumps(v),{'Content-Type':'application/json'})
  r=c.getresponse();a=json.loads(r.read())
  if r.status!=200:raise RuntimeError(a)
  return a
 while True:
  g=post('/game',{})
  if g['status']=='done':break
  while g['status']=='your_move':
   g=post('/move',{'game':g['game'],'move':choose(g['position'],g['legal_moves'],g['plies'])})
 c.close()
if __name__=='__main__':run()
