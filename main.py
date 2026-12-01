import json as j,os,urllib.request as u
M=10**5
R=[s//4 for s in range(32)]
F=[(s&3)*2+(s//4&1) for s in range(32)]
Q=lambda f,r:r*4+(f-(r&1))//2
D=((1,-1),(1,1),(-1,-1),(-1,1))
S=[tuple((Q(F[s]+e,R[s]+d),d) for d,e in D if 0<=R[s]+d<8 and 0<=F[s]+e<8) for s in range(32)]
J=[tuple((Q(F[s]+e,R[s]+d),Q(F[s]+2*e,R[s]+2*d),d) for d,e in D if 0<=R[s]+2*d<8 and 0<=F[s]+2*e<8) for s in range(32)]
N=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
K=[3*(min(F[s],7-F[s])+min(R[s],7-R[s]))-6 for s in range(32)]
C=(15<<28,15)
class X(Exception):...
class E:
 t={};n=0
 def p(s,o):
  t,d,q=o.split();b=w=k=m=n=0;e=0
  for i,c in enumerate(t):
   if c=='.':continue
   n+=1;v=1<<i;u=c in'bB';g=1 if u else-1;h=c in'BW';z=i if u else 31-i
   if u:b|=v
   else:w|=v
   if h:k|=v
   m+=(130 if h else 100)*g;e+=(K[z] if h else N[z])*g
  return[b,w,k,0 if d=='b' else 1,int(q),e,m,n]
 def v(s,a):
  m,n=a[6],a[7];t=m*(24-n);x=a[5]+int(t/96)
  return x if a[3]==0 else-x
 def j(s,a,p,k,g,f,y,t,d,o):
  i=p[-1];z=0
  for m,l,e in J[i]:
   if(k or e==g)and not f>>l&1 and y>>m&1:
    z=1;v=t|1<<m
    if not k and C[d]>>l&1:o.append((p+(l,),v))
    else:s.j(a,p+(l,),k,g,f&~(1<<m),y&~(1<<m),v,d,o)
  if not z and t:o.append((p,t))
 def g(s,a):
  o=[];b,w,k,d=a[0],a[1],a[2],a[3];z=b if d==0 else w;y=w if d==0 else b;f=b|w;g=1 if d==0 else-1;m=z
  while m:
   l=m&-m;i=l.bit_length()-1;m^=l;s.j(i,(i,),k>>i&1,g,f^l,y,0,d,o)
  if o:return list({(x[0][0],x[0][-1],x[1]):x for x in o}.values()),1
  m=z
  while m:
   l=m&-m;i=l.bit_length()-1;m^=l;v=k>>i&1
   for t,e in S[i]:
    if(v or e==g)and not f>>t&1:o.append(((i,t),0))
  return o,0
 def m(s,a,v,z):
  f,t=v[0][0],v[0][-1];c=v[1];z.append(tuple(a));b,w,k,d,q,e,m,n=a
  B=d==0;g=1 if B else-1;w2=k>>f&1;r=not w2 and(C[d]>>t&1);x=c
  while x:
   l=x&-x;i=l.bit_length()-1;x^=l;y=k>>i&1;z2=31-i if B else i
   m+=(130 if y else 100)*g;e+=(K[z2] if y else N[z2])*g;n-=1
  if B:b=b^1<<f|1<<t;w&=~c
  else:w=w^1<<f|1<<t;b&=~c
  u=f if B else 31-f;o=t if B else 31-t;e-=g*(K[u] if w2 else N[u])
  if r:m+=30*g;e+=g*K[o]
  elif w2:e+=g*K[o]
  else:e+=g*N[o]
  k&=~c
  if w2:k=k^1<<f|1<<t
  elif r:k|=1<<t
  a[0],a[1],a[2]=b,w,k;a[3]=d^1;a[4]=0 if c else q+1;a[5],a[6],a[7]=e,m,n
 def s(s,a,e,A,B,p,z):
  s.n+=1
  if s.n>s.l:raise X()
  if a[4]>=40:return 0
  v,c=s.g(a)
  if not v:return-M+p
  if e<=0 and not c:
   a[3]^=1;o,_=s.g(a);a[3]^=1;return s.v(a)+2*(len(v)-len(o))
  y=(a[0],a[1],a[2],a[3],a[4]);T=s.t.get(y);t=None
  if T and T[0]>=e:
   w=T[1]
   if w>M-200:w-=p
   elif w<-M+200:w+=p
   if T[2]==1 or(T[2]==2 and w>=B)or(T[2]==3 and w<=A):return w
   t=T[3]
  v2=[]
  for x in v:
   pa,ca=x;w=0
   if x==t:w=1000000
   elif ca:
    w=500000+100*ca.bit_count()
    if C[a[3]]>>pa[-1]&1 and not a[2]>>pa[0]&1:w+=50
   v2.append((-w,x))
  v2.sort();a0=A;be=-M-1;bm=v2[0][1]
  for _,x in v2:
   s.m(a,x,z);w=-s.s(a,e-1,-B,-A,p+1,z);a[:]=z.pop()
   if w>be:be,bm=w,x
   if w>A:A=w
   if A>=B:break
  if len(s.t)>300000:s.t.clear()
  w=be
  if w>M-200:w+=p
  elif w<-M+200:w-=p
  s.t[y]=(e,w,3 if be<=a0 else(2 if be>=B else 1),bm)
  return be
 def r(s,a,l):
  w=[]
  for ms in l:
   p=tuple(Q(ord(ms[i])-97,int(ms[i+1])-1) for i in range(0,len(ms),2));c=0
   for x,y in zip(p,p[1:]):
    if abs(R[y]-R[x])>1:c|=1<<Q((F[x]+F[y])//2,(R[x]+R[y])//2)
   w.append(((p,c),ms))
  if len(w)==1:return w[0][1],0,0
  s.l=12000 if a[7]<9 else 5000;z=[];bm,bs=w[0][1],-M-1;o=w;d=0
  for e in range(1,31):
   s.n=0;v=[]
   try:
    A=-M-1
    for x,ms in o:
     s.m(a,x,z);w2=-s.s(a,e-1,-M-1,-A,1,z);a[:]=z.pop();v.append((w2,x,ms))
     if w2>A:A=w2
    v.sort(key=lambda z:-z[0]);bs,bm=v[0][0],v[0][2];o=[(x,ms) for _,x,ms in v];d=e
    if bs>M-200:break
   except X:break
  return bm,bs,d
def main():
 U=os.getenv("MAKEFUN_ENV_URL")
 def P(p,b):return j.loads(u.urlopen(U+p,j.dumps(b).encode()).read())
 e=E();c=-1
 while 1:
  g=P("/game",{})
  if g["status"][0]=="d":break
  if g["game"]-c:e.t={};c=g["game"]
  while g["status"][0]=="y":
   g=P("/move",{"game":g["game"],"move":e.r(e.p(g["position"]),g["legal_moves"])[0]})
main()