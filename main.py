import json,os,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
D=((1,-1),(1,1),(-1,-1),(-1,1))
S,J=[[[-1]*4 for _ in range(32)] for _ in range(2)]
CR=(15<<28,15)
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1)
 for d,(a,b) in enumerate(D):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[s][d]=x*4+(y>>1)
  x+=a;y+=b
  if 0<=x<8 and 0<=y<8:J[s][d]=x*4+(y>>1)
MP=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
KP=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,6,0,-3,3,0,-6)
TT={};ND=0;LIM=24000;KL=[0]*64;H={}
class A(Exception):pass
def jumps(us,te,ki,sd,sq,path,caps,occ,out,kn,val):
 ds=range(4) if kn else range(2) if sd==0 else range(2,4);any=0
 for d in ds:
  t=J[sq][d]
  if t<0 or occ>>t&1:continue
  m=S[sq][d]
  if not te>>m&1:continue
  any=1;c=caps|1<<m;v=val+(300 if ki>>m&1 else 100)
  if not kn and CR[sd]>>t&1:out.append((path+(t,),c,v+30))
  else:jumps(us,te^1<<m,ki,sd,t,path+(t,),c,occ^1<<m,out,kn,v)
 if not any and caps:out.append((path,caps,val))
def gen(b,w,k,sd):
 us=b if sd==0 else w;te=w if sd==0 else b;oc=b|w;out=[];m=us;cap=0
 while m:
  l=m&-m;m^=l;sq=l.bit_length()-1;kn=(k>>sq)&1;ds=range(4) if kn else range(2) if sd==0 else range(2,4)
  for d in ds:
   t=S[sq][d]
   if t<0:continue
   if oc>>t&1:
    if te>>t&1:
     u=J[sq][d]
     if u>=0 and not oc>>u&1:cap=1
   else:out.append(((sq,t),0,30 if not kn and CR[sd]>>t&1 else 0))
 if cap:
  out=[];m=us
  while m:
   l=m&-m;m^=l;sq=l.bit_length()-1
   jumps(us,te,k,sd,sq,(sq,),0,oc^1<<sq,out,(k>>sq)&1,0)
  return out,1
 return out,0
def apply(b,w,k,sd,p,c):
 s=p[0];e=p[-1];wk=(k>>s)&1
 if sd==0:b^=1<<s|1<<e;w^=c
 else:w^=1<<s|1<<e;b^=c
 k&=~(1<<s|c)
 if wk or CR[sd]>>e&1:k|=1<<e
 return b,w,k,1-sd
def ev(b,w,k):
 s=0;mt=0;m=b
 while m:
  l=m&-m;m^=l;q=l.bit_length()-1
  if k>>q&1:s+=300+KP[q];mt+=300
  else:s+=100+MP[q];mt+=100
 m=w
 while m:
  l=m&-m;m^=l;q=l.bit_length()-1;qq=31-q
  if k>>q&1:s-=300+KP[qq];mt-=300
  else:s-=100+MP[qq];mt-=100
 n=(b|w).bit_count();return s+mt*(24-n)//96
def srch(b,w,k,sd,d,a,be,pl):
 global ND;ND+=1
 if ND>LIM:raise A
 key=(b,w,k,sd);e=TT.get(key)
 if e and e[0]>=d:
  fl=e[1];sc=e[2]
  if fl==1 or fl==2 and sc>=be or fl==3 and sc<=a:return sc
 mv,cp=gen(b,w,k,sd)
 if not mv:return -99999+pl
 if d<=0 and not cp:
  v=ev(b,w,k);return (v if sd==0 else -v)+2*len(mv)
 ao=a;best=-10**9;bm=mv[0];ttm=e[3] if e else None;kl=KL[pl]
 mv.sort(key=lambda mc:(mc!=ttm,mc!=kl,-mc[2]-min(H.get((mc[0][0],mc[0][-1]),0),300)))
 for i,(p,c,v) in enumerate(mv):
  nb,nw,nk,ns=apply(b,w,k,sd,p,c)
  if i==0:sc=-srch(nb,nw,nk,ns,d-1,-be,-a,pl+1)
  else:
   sc=-srch(nb,nw,nk,ns,d-1,-a-1,-a,pl+1)
   if a<sc<be:sc=-srch(nb,nw,nk,ns,d-1,-be,-a,pl+1)
  if sc>best:best=sc;bm=(p,c,v)
  if best>a:a=best
  if a>=be:
   if not c:
    KL[pl]=(p,c,v);q=(p[0],p[-1]);H[q]=H.get(q,0)+d*d
   break
 TT[key]=(d,1 if ao<best<be else 2 if best>=be else 3,best,bm)
 if len(TT)>2e5:TT.clear()
 return best
def root(b,w,k,sd):
 global ND;ND=0
 mv,cp=gen(b,w,k,sd)
 if len(mv)==1:return mv[0]
 mv.sort(key=lambda mc:-mc[2]);best=mv[0]
 for d in range(1,13):
  try:
   a=-10**9;cb=best
   for p,c,v in mv:
    nb,nw,nk,ns=apply(b,w,k,sd,p,c)
    s=-srch(nb,nw,nk,ns,d-1,-10**9,-a,1)
    if s>a:a=s;cb=(p,c,v)
   best=cb
  except A:break
 return best
def post(p,body):
 try:
  with urllib.request.urlopen(U+p,json.dumps(body).encode(),timeout=12) as r:return json.load(r)
 except Exception:return {"_err":1}
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 if "_err" in g:raise SystemExit
 while g.get("status")=="your_move":
  t=g["position"].split();b=w=k=0
  for i,ch in enumerate(t[0]):
   if ch!=".":
    if ch in "bB":b|=1<<i
    else:w|=1<<i
    if ch.isupper():k|=1<<i
  sd=0 if t[1]=="b" else 1
  mv=root(b,w,k,sd);ms="".join(F[(s&3)*2+((s>>2)&1)]+str((s>>2)+1) for s in mv[0])
  if ms not in g["legal_moves"]:ms=g["legal_moves"][0]
  n=g["game"]
  for m in [ms]+g["legal_moves"]:
   g=post("/move",{"game":n,"move":m})
   if "_err" not in g:break
  else:raise SystemExit
