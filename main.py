import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
def p(a,b):
 r=urllib.request.Request(U+a,data=json.dumps(b).encode())
 try:
  with urllib.request.urlopen(r) as x:return json.load(x)
 except Exception:sys.exit(a)
FA=0x0101010101010101;FH=0x8080808080808080;CB=0xAA00000000000000;CW=0x55;M6=(1<<64)-1;L=12000
J=[]
for q in range(64):
 r=q//8;f=q%8;J.append([((r+a)*8+f+b,(r+2*a)*8+f+2*b) if 0<=r+2*a<8 and 0<=f+2*b<8 else(-1,-1) for a,b in((1,-1),(1,1),(-1,-1),(-1,1))])
PM=[0]*64;PK=[0]*64
for q in range(64):
 r=q//8;f=q%8;PM[q]=(6 if r==0 else 0)+r*3+(0,0,2,4,4,2,0,0)[f];PK[q]=int((6-abs(f-3.5)-abs(r-3.5))*2)
DR=((0,1),(2,3),(0,1,2,3));T={};K={};Y={};N=[0]
def C(bm,bk,wm,wk,s,o,a,q,k,t):
 v=bm|bk|wm|wk;e=(wm|wk) if s==0 else(bm|bk);j=J[q];d=DR[2] if k else DR[s];z=0;W=CB if s==0 else CW
 for w in d:
  m,n=j[w]
  if m<0:continue
  if((e>>m)&1) and not((v>>n)&1):
   z=1;h=1<<m;u=t|h
   if not k and(W>>n)&1:o.append(a|(n<<6)|(u<<13))
   elif s==0:C(bm,bk,wm&~h,wk&~h,s,o,a,n,k,u)
   else:C(bm&~h,bk&~h,wm,wk,s,o,a,n,k,u)
 if not z and t:o.append(a|(q<<6)|(t<<13))
def G(bm,bk,wm,wk,s,z=0):
 if s==0:m,n=bm,bk
 else:m,n=wm,wk
 o=bm|bk|wm|wk;f=[];v=m|n
 while v:
  l=v&-v;q=l.bit_length()-1;v^=l;k=(n>>q)&1
  if s==0:B=(bm&~l,bk&~l,wm,wk)
  else:B=(bm,bk,wm&~l,wk&~l)
  C(B[0],B[1],B[2],B[3],s,f,q,q,k,0)
 if f or z:return f
 w=~o&M6;Z=[(m,7),(m,9)] if s==0 else[(m,-9),(m,-7)]
 for y,h in Z+[(n,7),(n,9),(n,-9),(n,-7)]:
  k=FA if h in(7,-9) else FH;t=((y&~k)<<h)&w if h>0 else((y&~k)>>-h)&w
  while t:
   l=t&-t;q=l.bit_length()-1;t^=l;f.append((q-h)|(q<<6))
 return f
def A(bm,bk,wm,wk,s,v):
 B=[bm,bk,wm,wk];a=v&63;b=(v>>6)&63;t=v>>13;o=s*2;e=(1-s)*2
 B[o]&=~(1<<a);B[e]&=~t;B[e+1]&=~t
 if(B[o+1]>>a)&1:B[o+1]&=~(1<<a);B[o+1]|=1<<b
 elif(s==0 and b>=56)or(s==1 and b<=7):B[o+1]|=1<<b
 else:B[o]|=1<<b
 return B[0],B[1],B[2],B[3]
def E(bm,bk,wm,wk,s):
 a=100*(bm.bit_count()+3*bk.bit_count()-wm.bit_count()-3*wk.bit_count());g=0
 for b,t,u in((bm,PM,0),(wm,PM,1),(bk,PK,0),(wk,PK,1)):
  while b:
   l=b&-b;q=l.bit_length()-1;b^=l;g+=t[q] if u==0 else -t[63-q]
 n=(bm|bk|wm|wk).bit_count();r=a+g+((a*(24-n))>>5)
 return r if s==0 else -r
def S(bm,bk,wm,wk,s,d,a,b,p):
 N[0]+=1
 if N[0]>L:raise TimeoutError
 k=(bm,bk,wm,wk,s);e=T.get(k)
 if e is not None and e[0]>=d:
  _,f,v,_=e
  if f==0:return v
  if f==1 and v>=b:return v
  if f==2 and v<=a:return v
 if d<=0:return Q(bm,bk,wm,wk,s,a,b,p)
 m=G(bm,bk,wm,wk,s)
 if not m:return -100000+p
 t=e[3] if e is not None else -1;g=[]
 for v in m:
  c=1000000 if v==t else 0;h=v>>13
  if h:c+=10000*h.bit_count()
  c+=Y.get((s,v&63,(v>>6)&63),0)
  if K.get((p,v&63,(v>>6)&63)):c+=5000
  g.append((-c,v))
 g.sort();u=-10**9;w=g[0][1];z=a
 for _,v in g:
  try:o=-S(*A(bm,bk,wm,wk,s,v),1-s,d-1,-b,-z,p+1)
  except TimeoutError:raise
  if o>u:u=o;w=v
  if u>z:z=u
  if z>=b:
   K[(p,v&63,(v>>6)&63)]=1;k=(s,v&63,(v>>6)&63);Y[k]=Y.get(k,0)+d*d;break
 T[k]=(d,0 if a<u<b else(1 if u>=b else 2),u,w)
 return u
def Q(bm,bk,wm,wk,s,a,b,p):
 N[0]+=1
 if N[0]>L:raise TimeoutError
 m=G(bm,bk,wm,wk,s)
 if not m:return -100000+p
 if not(m[0]>>13):return E(bm,bk,wm,wk,s)
 u=-10**9;z=a
 for v in m:
  o=-Q(*A(bm,bk,wm,wk,s,v),1-s,-b,-z,p+1)
  if o>u:u=o
  if u>z:z=u
  if z>=b:break
 return u
def R(bm,bk,wm,wk,s,m):
 N[0]=0;T.clear();d=1;w=m[0]
 while 1:
  try:
   g=[]
   for v in m:
    o=-S(*A(bm,bk,wm,wk,s,v),1-s,d-1,-10**9,10**9,1);g.append((-o,v))
   g.sort();w=g[0][1];m=[v for _,v in g];d+=1
  except TimeoutError:break
 return w
def V(x,s):
 z=[(ord(x[i])-ord('a'))+(int(x[i+1])-1)*8 for i in range(0,len(x),2)]
 return z[0]|(z[-1]<<6)|(sum(1<<((a+b)//2) for a,b in zip(z,z[1:])if abs(b-a)>9)<<13)
def W(x):
 f,s,_=x.split();B=[0]*5
 for i,ch in enumerate(f):B['bBwW.'.index(ch)]|=1<<(i*2+(i//4)%2)
 return B[0],B[1],B[2],B[3],0 if s=='b' else 1
while 1:
 g=p("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  bm,bk,wm,wk,s=W(g["position"]);m={V(x,s):x for x in g["legal_moves"]};v=list(m)
  g=p("/move",{"game":g["game"],"move":m[R(bm,bk,wm,wk,s,v) if len(v)>1 else v[0]]})
