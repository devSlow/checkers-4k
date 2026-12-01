import os,json,urllib.request as u
U=os.environ.get('MAKEFUN_ENV_URL','')
NM=['abcdefgh'[(i%4)*2+((i//4)&1)]+str(i//4+1) for i in range(32)]
S=[[] for _ in range(32)];J=[[] for _ in range(32)]
for i in range(32):
 r=i//4;c=(i%4)*2+(r&1)
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  x,y=r+a,c+b
  if 0<=x<8 and 0<=y<8:S[i].append(x*4+y//2)
  x,y=r+2*a,c+2*b
  if 0<=x<8 and 0<=y<8:J[i].append(((r+a)*4+(c+b)//2,x*4+y//2))
P=[0]*32;K=[0]*32
for i in range(32):
 r=i//4;c=(i%4)*2+(r&1);P[i]=6*r+(6 if r==0 else 0);K[i]=4-abs(3.5-c)-abs(3.5-r)
def g(b,s):
 cp=[];qu=[]
 for i,p in enumerate(b):
  if not p or (p>2)!=s:continue
  k=p%2==0;t=[(i,(i,),(),0)]
  while t:
   cur,pa,cc,z=t.pop();e=0
   if not z:
    for m,d in J[cur]:
     v=b[m]
     if v and (v>2)!=s and (not b[d] or d in cc) and m not in cc:
      if not k and ((s==0)!=(d//4>cur//4)):continue
      e=1;w=(not k) and ((s==0 and d//4==7) or (s==1 and d//4==0))
      t.append((d,pa+(d,),cc+(m,),w))
   if not e and cc:cp.append((pa,cc))
  if not cp:
   for d in S[i]:
    if b[d]:continue
    if not k and ((s==0)!=(d//4>i//4)):continue
    qu.append(((i,d),()))
 return cp or qu
def ap(b,m):
 pa,cc=m;p=b[pa[0]];b[pa[0]]=0
 for c in cc:b[c]=0
 e=pa[-1]
 if p==1 and e//4==7:p=2
 if p==3 and e//4==0:p=4
 b[e]=p
def un(b,m,p0,pc):
 pa,cc=m;b[pa[-1]]=0;b[pa[0]]=p0
 for c,v in zip(cc,pc):b[c]=v
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+P[i]
  elif p==2:s+=200+K[i]
  elif p==3:s-=100+P[31-i]
  elif p==4:s-=200+K[i]
 return s
N=[0];B=20000;T={};H=[[0]*32 for _ in range(32)];KL=[[0,0] for _ in range(64)]
def sr(b,s,d,a,be,pl,ex):
 N[0]+=1
 if N[0]>B:raise TimeoutError
 mv=g(b,s)
 if not mv:return-100000+pl
 if d<=0:
  if mv[0][1] and ex<10:
   r=-10**9
   for m in mv:
    p0=b[m[0][0]];pc=[b[c] for c in m[1]];ap(b,m)
    v=-sr(b,1-s,0,-be,-a,pl+1,ex+1);un(b,m,p0,pc)
    r=max(r,v);a=max(a,v)
    if a>=be:break
   return r
  v=ev(b)
  return v if s==0 else -v
 k=(bytes(b),s);t=T.get(k)
 if t and t[0]>=d:
  if t[1]==0:return t[2]
  if t[1]>0 and t[2]>=be:return t[2]
  if t[1]<0 and t[2]<=a:return t[2]
 ao=a;tt=t[3] if t else -1
 if len(mv)>1:mv.sort(key=lambda m:(m!=tt,m not in KL[pl],-len(m[1]),-H[m[0][0]][m[0][-1]]))
 r=-10**9;bm=mv[0]
 for j,m in enumerate(mv):
  p0=b[m[0][0]];pc=[b[c] for c in m[1]];ap(b,m)
  v=-sr(b,1-s,d-1-(j>2 and d>2 and not m[1]),-be,-a,pl+1,ex);un(b,m,p0,pc)
  if v>r:r=v;bm=m
  if r>a:a=r
  if a>=be:
   if not m[1]:
    H[m[0][0]][m[0][-1]]+=d*d
    if m!=KL[pl][0]:KL[pl][1]=KL[pl][0];KL[pl][0]=m
   break
 T[k]=(d,1 if r>=be else -1 if r<=ao else 0,r,bm)
 return r
def bm(b,s):
 global N
 N=[0];r=None
 for d in range(1,12):
  try:
   mv=g(b,s)
   if len(mv)==1:return mv[0]
   if r:mv.sort(key=lambda m:m!=r)
   a=-10**9;bb=None
   for m in mv:
    p0=b[m[0][0]];pc=[b[c] for c in m[1]];ap(b,m)
    v=-sr(b,1-s,d-1,-10**9,-a,1,0);un(b,m,p0,pc)
    if v>a:a=v;bb=m
    if N[0]>B:break
   if bb:r=bb
  except TimeoutError:break
 return r
def po(p,o):
 q=u.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 with u.urlopen(q,timeout=9) as w:return json.load(w)
def main():
 while True:
  g=po('/game',{})
  if g.get('status')=='done':break
  n=g['game'];s=0 if g.get('colour')=='black' else 1
  while g.get('status')=='your_move':
   b=bytearray(32)
   for i,ch in enumerate(g['position'][:32]):b[i]='.bBwW'.find(ch)
   m=bm(b,s);ms=''.join(NM[x] for x in m[0])
   if g.get('legal_moves') and ms not in g['legal_moves']:ms=g['legal_moves'][0]
   g=po('/move',{'game':n,'move':ms})
main()
