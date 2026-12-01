import json,os,random
from urllib.request import*
o=os.getenv;E=o('MAKEFUN_ENV_URL')
G=random.Random(o('MAKEFUN_TRIAL_SEED')or'')
X=[];Y=[];S=[-1]*128;J=[-1]*128;D={};Z={'b':1,'B':2,'w':-1,'W':-2,'.':0}
C=[0,2,4,6,6,4,2,0];DX=(-1,1,-1,1);DY=(-1,-1,1,1)
for i in range(32):
 y=i//4;x=(i%4)*2+y%2;X+=[x];Y+=[y];D[chr(97+x)+str(y+1)]=i
 for d in range(4):
  a=x+DX[d];b=y+DY[d]
  if 0<=a<8 and 0<=b<8:S[i*4+d]=b*4+(a-b%2)//2
  a+=DX[d];b+=DY[d]
  if 0<=a<8 and 0<=b<8:J[i*4+d]=b*4+(a-b%2)//2
L=[G.getrandbits(30)for _ in range(32)]
class A(Exception):pass
T={};H={};K=[0]*128;M=0;n=0
def R(p):return(2,3)if p==1 else(0,1)if p==-1 else(0,1,2,3)
def W(b,i,p,c,f,o):
 global n
 if c:
  n+=1
  if n>M:raise A
 z=0
 for d in R(p):
  l=J[i*4+d];m=S[i*4+d]
  if l<0 or b[l] or b[m]*p>=0:continue
  z=1;v=b[m];b[m]=0
  if(p==1 and Y[l]==7)or(p==-1 and Y[l]==0):
   t=list(b);t[l]=p*2;o+=[(tuple(t),c+1,1,f,l)]
  else:W(b,l,p,c+1,f,o)
  b[m]=v
 if not z and c:
  t=list(b);t[i]=p;o+=[(tuple(t),c,0,f,i)]
def V(b,s):
 o=[];t=list(b)
 for i,p in enumerate(t):
  if p*s>0:t[i]=0;W(t,i,p,0,i,o);t[i]=p
 if o:return o
 for i,p in enumerate(t):
  if p*s>0:
   for d in R(p):
    q=S[i*4+d]
    if q>=0 and not t[q]:
     u=list(t);u[i]=0;u[q]=p*2 if(p==1 and Y[q]==7)or(p==-1 and Y[q]==0)else p;o+=[(tuple(u),0,u[q]!=p,i,q)]
 return o
def F(b):
 d=e=f=g=h=j=k=l=m=n2=o=0
 for i,p in enumerate(b):
  if p:
   o+=1;x=X[i];y=Y[i]
   if p>0:
    m+=1;h+=x;j+=y
    if p==1:d+=100;r=y;e+=3*r+C[x]//2+2*(r>=5);f+=y==0
    else:d+=160;e+=2*(C[x]+C[y])
   else:
    n2+=1;k+=x;l+=y
    if p==-1:d-=100;r=7-y;e-=3*r+C[x]//2+2*(r>=5);g+=y==7
    else:d-=160;e-=2*(C[x]+C[y])
 s=abs(d)*(72-o)//48*(d>=0 or-1)+e+6*min(f,2)+4*(f>=2)-6*min(g,2)-4*(g>=2)
 if o<=8 and d and m and n2:
  t=max(abs(h*n2-k*m),abs(j*n2-l*m))//(m*n2);s-=2*((d>0)*2-1)*t
 return s
def Q(b,s,d,a,e,q,r,p):
 global n;n+=1
 if n>M:raise A
 if q>=40:return 0
 k=(b,s,q,r);t=T.get(k)
 if t and t[0]>=d:
  if t[2]==0:return t[1]
  if t[2]==1 and t[1]>a:a=t[1]
  if t[2]==2 and t[1]<e:e=t[1]
  if a>=e:return t[1]
 v=V(b,s)
 if not v:return-30000
 if r<=0:return 0
 if d<=0:
  c=[x for x in v if x[1]]
  if not c:
   z=F(b)
   if q>24:z=abs(z)*(40-q)//16*(z>=0 or-1)
   return s*z+2
  v=c
 w=sorted(v,key=lambda x:(x[0]!=t[3]if t else 1,-x[1],not x[2],x[0]!=K[p],-H.get((s,x[3],x[4]),0),L[x[3]]^L[x[4]]))
 B=-30001;N2=None;O=a
 for x in w:
  z=-Q(x[0],-s,d-1 if d>0 else 0,-e,-a,0 if x[1] else q+1,r-1,p+1)
  if z>B:B=z;N2=x[0]
  if B>a:a=B
  if a>=e:
   if not x[1]:
    K[p]=x[0];h=(s,x[3],x[4]);H[h]=H.get(h,0)+d*d
    if H[h]>9999:
     for y in H:H[y]//=2
   break
 T[k]=(d,B,0 if O<B<e else 1 if B>=e else 2,N2)
 return B
def P(b,m):
 t=list(b);q=[D[m[i:i+2]]for i in range(0,len(m),2)];p=t[q[0]];t[q[0]]=0;j=0
 for a in range(len(q)-1):
  u,v=q[a],q[a+1]
  if abs(Y[v]-Y[u])==2:
   j+=1;w=(X[u]+X[v])//2;z=(Y[u]+Y[v])//2;t[z*4+(w-z%2)//2]=0
 t[q[-1]]=p*2 if(p==1 and Y[q[-1]]==7)or(p==-1 and Y[q[-1]]==0)else p
 return tuple(t),j,t[q[-1]]!=p
def U(b,s,L2,q,r,t):
 global M,n
 M=16384 if t<16 else 8192 if t<32 else 2048;n=0
 if len(L2)==1:return L2[0]
 c=[]
 for m in L2:
  v=P(b,m);c+=[[m,v[0],v[1],v[2]]];n+=v[1]
 c.sort(key=lambda z:(-z[2],not z[3],L[D[z[0][:2]]]^L[D[z[0][-2:]]]))
 best=L2[0];d=1
 while 1:
  try:
   w=[]
   for z in c:w+=[(-Q(z[1],-s,d-1,-30001,30001,0 if z[2] else q+1,r-1,1),z)]
   w.sort();best=w[0][1][0];c=[z for v,z in w];d+=1
  except A:break
 return best
def O(p,y):
 try:
  q=Request(E+p,data=json.dumps(y).encode())
  with urlopen(q)as r:return json.load(r)
 except Exception:return None
t=0;g2=None
while 1:
 g=O('/game',{})
 if not g or g.get('status')=='done':break
 if g['game']!=g2:g2=g['game'];T.clear();H.clear();K=[0]*128;t=0
 while g.get('status')=='your_move':
  u=g['position'].split();b=tuple(Z[c]for c in u[0]);s=1 if u[1]=='b' else-1;q=int(u[2]);L2=g['legal_moves']
  m=U(b,s,L2,q,400-g['plies'],t);h=None
  for z in[m]+[x for x in L2 if x!=m]:
   h=O('/move',{'game':g['game'],'move':z})
   if h:g=h;t+=1;break
  if not h:O('/resign',{'game':g['game']});break
