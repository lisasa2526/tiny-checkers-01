import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh"
D=((1,-1),(1,1),(-1,-1),(-1,1))
def g(q,a,b):
 r,f=q//4,((q&3)*2)|(q//4&1);r+=a;f+=b
 return r*4+f//2 if 0<=r<8 and 0<=f<8 else -1
S=[[g(q,a,b) for a,b in D]for q in range(32)]
J=[[g(q,2*a,2*b) for a,b in D]for q in range(32)]
M=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
K=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
def B(p):
 b=[0]*32
 for i,c in enumerate(p.split()[0]):b[i]={'b':1,'B':2,'w':3,'W':4}.get(c,0)
 return b
def C(b,s,q,t,o):
 p=b[q];k=p==2 or p==4;r=(0,1,2,3)if k else((0,1)if s==1 else(2,3));a=0
 for d in r:
  m=S[q][d];l=J[q][d]
  if m<0 or l<0 or b[l]:continue
  v=b[m]
  if s==1:
   if v!=3 and v!=4:continue
  elif v!=1 and v!=2:continue
  a=1;b[m]=0;b[q]=0;b[l]=p
  if not k and(l>=28 if s==1 else l<4):o.append(t+[l])
  else:C(b,s,l,t+[l],o)
  b[m]=v;b[q]=p;b[l]=0
 if not a and len(t)>1:o.append(t)
def L(b,s):
 c=[];q=[]
 for x in range(32):
  p=b[x]
  if not p:continue
  if s==1:
   if p!=1 and p!=2:continue
  elif p!=3 and p!=4:continue
  k=p==2 or p==4;r=(0,1,2,3)if k else((0,1)if s==1 else(2,3));h=0
  for d in r:
   t=S[x][d]
   if t>=0 and not b[t]:q.append([x,t])
   l=J[x][d]
   if t>=0 and l>=0 and not b[l]:
    v=b[t]
    if s==1:
     if v==3 or v==4:h=1
    elif v==1 or v==2:h=1
  if h:C(b,s,x,[x],c)
 return c or q
def V(b,t):
 p=b[t[0]];c=[];b[t[0]]=0
 for i in range(1,len(t)):
  a,e=t[i-1],t[i]
  if abs(e//4-a//4)==2:
   ar,af=a//4,((a&3)*2)|(a//4&1);cr,cf=e//4,((e&3)*2)|(e//4&1);z=((ar+cr)//2)*4+((af+cf)//2)//2
   c.append((z,b[z]));b[z]=0
 w=0;z=t[-1]
 if p==1 and z>=28:p=2;w=1
 elif p==3 and z<4:p=4;w=1
 b[z]=p
 return t[0],p if not w else(1 if p==2 else 3),c,w
def W(b,t,i):
 s,o,c,w=i;b[t[-1]]=0
 for q,v in c:b[q]=v
 b[s]=o
def E(b,s):
 t=0;n=0
 for q in range(32):
  p=b[q]
  if not p:continue
  n+=1
  if p==1:t+=100+M[q]
  elif p==2:t+=175+K[q]
  elif p==3:t-=100+M[31-q]
  else:t-=175+K[31-q]
 t+=t*(24-n)//96 if t>0 else -((-t)*(24-n))//96
 return t if s==1 else -t
N=[0];P=[100000];T={}
def A(b,s,d,a,e,y):
 N[0]+=1
 if N[0]>P[0]:raise TimeoutError
 if y>=64:return E(b,s)
 k=(bytes(b),s);n=T.get(k);o=a
 if n is not None and n[0]>=d:
  if n[1]==0:return n[2]
  if n[1]==1 and n[2]>=e:return n[2]
  if n[1]==2 and n[2]<=a:return n[2]
 v=L(b,s)
 if not v:return -100000+y
 if d<=0:
  c=[m for m in v if len(m)>2 or abs(m[1]//4-m[0]//4)==2]
  if not c:return E(b,s)
  v=c
 if n is not None and n[3] is not None:
  z=n[3];v.sort(key=lambda m:0 if m==z else 1)
 B=-100000;m0=v[0];f=3 if s==1 else 1
 for mv in v:
  i=V(b,mv)
  try:u=-A(b,f,d-1,-e,-a,y+1)
  except TimeoutError:W(b,mv,i);raise
  W(b,mv,i)
  if u>B:B=u;m0=mv
  if u>a:a=u
  if a>=e:break
 g=2 if B<=o else 1 if B>=e else 0
 if len(T)<300000:T[k]=(d,g,B,m0)
 return B
def H(b,s,m):
 v=L(b,s)
 if len(v)==1:return Y(v[0])
 f=3 if s==1 else 1;n=sum(1 for p in b if p);P[0]=16000 if n<=10 else 8000 if n<=16 else 5000;N[0]=0;T.clear();z=v[0]
 try:
  for d in range(1,13):
   q=[];a=-100000
   for mv in v:
    i=V(b,mv)
    try:u=-A(b,f,d-1,-100000,-a,1)
    except TimeoutError:W(b,mv,i);raise
    W(b,mv,i);q.append((u,mv))
    if u>a:a=u
   q.sort(key=lambda t:-t[0]);z=q[0][1];v=[m for _,m in q]
   if q[0][0]>99900:break
 except TimeoutError:pass
 t=Y(z)
 if t not in m:print(f"WARN move {t} not in env legal {m}",file=sys.stderr);return m[0]
 return t
def Y(t):
 o=""
 for q in t:
  r,f=q//4,((q&3)*2)|(q//4&1);o+=F[f]+str(r+1)
 return o
def O(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q)as r:return json.load(r)
 except Exception as e:sys.exit(f"{p}: {e}")
while 1:
 g=O("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  s=1 if g["colour"]=="black" else 3
  g=O("/move",{"game":g["game"],"move":H(B(g["position"]),s,g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
