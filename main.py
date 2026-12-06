import os,json,urllib.request as U
D=0xAA55AA55AA55AA55;A=0x0101010101010101;H=0x8080808080808080
FD=(((7,A),(9,H)),((-7,H),(-9,A)));KD=((7,A),(9,H),(-7,H),(-9,A));PROM=(0xAA<<56,0x55)
P=[]
for c in(0,1):
 P.append(([100+(a:=r if c==0 else 7-r)**2*2+a*3+(4 if 1<f<6 else 0)+(8 if a==0 else 0)+(14 if a==6 else 0)for r in range(8)for f in range(8)],[300+(6-abs(2*f-7)-abs(2*r-7))*4 for r in range(8)for f in range(8)]))
def sh(x,s,m):return((x&~m)<<s if s>0 else(x&~m)>>-s)&D
def ev(X,Y,K,c):
 e=2
 for Z,s,cc in((X,1,c),(Y,-1,c^1)):
  while Z:b=Z&-Z;Z^=b;e+=s*P[cc][b&K>0][b.bit_length()-1]
 return e
def capv(cap,K,c):
 v=0
 while cap:b=cap&-cap;cap^=b;v+=P[c][b&K>0][b.bit_length()-1]
 return v
def caps(p,X,Y,K,c,path,cap,out):
 E=D^(X|Y)
 for s,m in(KD if p&K else FD[c]):
  mid=sh(p,s,m)&Y
  if mid:
   land=sh(mid,s,m)&E
   if land:
    np=path+[land.bit_length()-1];nc=cap|mid
    if not p&K and land&PROM[c]:out.append((path[0],np[-1],nc,tuple(np)))
    else:
     X2=X^p^land;Y2=Y^mid;K2=K&~mid
     if p&K:K2^=p^land
     n=len(out);caps(land,X2,Y2,K2,c,np,nc,out);len(out)==n and out.append((path[0],np[-1],nc,tuple(np)))
def gen(X,Y,K,c):
 out=[];own=X
 while own:p=own&-own;own^=p;caps(p,X,Y,K,c,[p.bit_length()-1],0,out)
 if out:return out
 E=D^(X|Y);own=X
 while own:
  p=own&-own;own^=p;f=p.bit_length()-1
  for s,m in(KD if p&K else FD[c]):
   t=sh(p,s,m)&E
   while t:b=t&-t;t^=b;out.append((f,b.bit_length()-1,0,(f,b.bit_length()-1)))
 return out
def apply(X,Y,K,c,mv):
 f,t,cap,path=mv;fb=1<<f;tb=1<<t;X2=X^fb^tb;Y2=Y&~cap;K2=K&~cap
 if fb&K:K2^=fb^tb
 elif tb&PROM[c]:K2|=tb
 return X2,Y2,K2
def order(ms,K,c,bm):ms.sort(key=lambda m:(m[:3]==bm,capv(m[2],K,c^1)*8+P[c][(1<<m[1])&K>0][m[1]]-P[c][(1<<m[0])&K>0][m[0]]+80*((1<<m[1])&PROM[c]>0)),reverse=1)
class Stop(Exception):pass
N=0;LIM=32000;TT={};Z=0
def qs(X,Y,K,c,a,b,nc):
 global N
 if nc>=40:return 0
 N+=1
 if N>LIM:raise Stop
 ms=gen(X,Y,K,c)
 if not ms:return-30000
 if not ms[0][2]:return ev(X,Y,K,c)
 order(ms,K,c,None);best=-10**6
 for mv in ms:
  X2,Y2,K2=apply(X,Y,K,c,mv);v=-qs(Y2,X2,K2,c^1,-b,-a,0);best=max(best,v);a=max(a,v)
  if a>=b:break
 return best
def search(X,Y,K,c,d,a,b,nc):
 global N
 if nc>=40:return 0
 if d<=0:return qs(X,Y,K,c,a,b,nc)
 N+=1
 if N>LIM:raise Stop
 key=(X,Y,K,c);ent=TT.get(key);bm=None
 if ent:
  bm=ent[3]
  if ent[0]>=d:
   v=ent[1];fl=ent[2]
   if fl==0 or(fl>0 and v>=b)or(fl<0 and v<=a):return v
 ms=gen(X,Y,K,c)
 if not ms:return-30000-d
 order(ms,K,c,bm);a0=a;best=-10**6;bmv=ms[0]
 for mv in ms:
  X2,Y2,K2=apply(X,Y,K,c,mv);v=-search(Y2,X2,K2,c^1,d-1,-b,-a,0 if mv[2]else nc+1)
  if v>best:best=v;bmv=mv
  a=max(a,v)
  if a>=b:break
 TT[key]=(d,best,(best>=b)-(best<=a0),bmv[:3]);return best
def sig(s):
 q=[ord(s[j])-97+(int(s[j+1])-1)*8 for j in range(0,len(s),2)]
 return q[0],q[-1],sum(1<<(x+y)//2 for x,y in zip(q,q[1:])if abs(x-y)>9)
def choose(pos,legal):
 global N,LIM,TT,Z
 if len(legal)<2:return legal[0]
 p=pos.split()
 if len(p)<2 or len(p[0])!=32:return max(legal,key=len)
 B=W=K=0
 for i,h in enumerate(p[0]):
  b=1<<((i//4)*8+i%4*2+i//4%2)
  B|=b*(h in'bB');W|=b*(h in'wW');K|=b*(h in'BW')
 c=0 if p[1]=='b'else 1;X,Y=(B,W)if c==0 else(W,B);nc=int(p[2])if len(p)>2 and p[2].isdigit()else 0
 Z+=1;LIM=32000 if Z<261 else max(7000,2163200000//Z//Z);N=0
 if len(TT)>99999:TT={}
 key=(X,Y,K,c);best=None
 try:
  for d in range(1,40):
   v=search(X,Y,K,c,d,-10**6,10**6,nc);best=TT[key][3]
   if N>LIM//3 or abs(v)>29000:break
 except Stop:pass
 if best:
  for s in legal:
   if sig(s)==best:return s
 return max(legal,key=len)
def post(p,d):return json.load(U.urlopen(U.Request(os.environ['MAKEFUN_ENV_URL'].rstrip('/')+p,json.dumps(d).encode(),{'content-type':'application/json'})))
def main():
 if not os.environ.get('MAKEFUN_ENV_URL'):return
 while 1:
  g=post('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   legal=g['legal_moves']
   try:m=choose(g['position'],legal)
   except Exception:m=max(legal,key=len)
   g=post('/move',{'game':g['game'],'move':m})
if __name__=='__main__':main()
