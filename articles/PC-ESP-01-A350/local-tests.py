"""A third finite check. Requires Python 3.10 and Node.js with safe integer arithmetic."""
from fractions import Fraction as Q
import subprocess,json
from math import gcd,isqrt
def check(t):
    if not t:raise ArithmeticError
search=r"""
'use strict'
const M=10000000,L=9670000,solutions=[]
let visited=0
function check(t){if(!t)throw Error("bounds")}
function one(q){
  const range=[],inv=[],budget=Math.floor(101*q/100),U=[0,0]
  for(let x=1;x*2<q;x++){
    let a=q,b=x,s=0,t=1
    while(b){
      let r=Math.floor(a/b)
      ;[s,t]=[t,s-r*t]
      ;[a,b]=[b,a-r*b]
    }
    if(a===1){range.push(x);inv.push((s+q)%q)}
    if(x>1){
      let A=2*q*q*x,B=M*(2*q*q+5*x*x)
      let u=Math.ceil(B/A)
      check(u*A>=B && (u-1)*A<B && Number.isSafeInteger(u*A))
      U.push(u)
    }
  }
  const n=range.length
  const rows=[],bound=[],pick=[],need=[]
  // The suffix price envelopes are cached for each row separately.
  function prepare(i){
    if(rows[i])return
    const x=range[i],f=q-x
    let r=rows[i]=new Int32Array(n)
    let a=new Float64Array(n+1),b=new Float64Array(n+1),c=new Float64Array(n+1)
    for(let j=n-1;j>=0;j--){
      let d=(inv[j]*x)%q
      r[j]=U[Math.min(d,q-d)]
      a[j]=a[j+1]+r[j]
      b[j]=b[j+1]+Math.max(0,f*r[j]-M*range[j])
      c[j]=c[j+1]+Math.max(0,2*f*r[j]-M*range[j])
    }
    bound[i]=[a,b,c]
  }
  function descend(begin,room){
    visited++
    let pass=true
    for(let i of pick)if(need[i]>0){pass=false;break}
    if(pass && pick.length>=3)solutions.push([q,pick.map(i=>range[i])])
    // Each extension has a unique least unused point.
    for(let j=begin;j<n && range[j]<=room;j++){
      let ok=true
      for(let i of pick){
        const v=need[i],T=bound[i],f=q-range[i]
        if(v>0 && (v>T[0][j] || f*v>room*M+T[1][j] || 2*f*v>room*M+T[2][j]))return
      }
      prepare(j)
      let deficit=L
      for(let i of pick)deficit-=rows[j][i]
      const rest=room-range[j],g=q-range[j],D=bound[j]
      if(deficit>0 && (deficit>D[0][j+1] || g*deficit>M*rest+D[1][j+1] || 2*g*deficit>M*rest+D[2][j+1]))continue
      if(pick.length && deficit>0){
        const i=pick[0], f=q-range[i],v=need[i]-rows[i][j]
        if(v>0){
          // Sum the two rows and pay a common unit price.
          let missing=2*f*v+2*g*deficit-3*M*rest
          if(missing>0){
            for(let l=j+1;l<n && range[l]<=rest && missing>0;l++)
              missing-=Math.max(0,2*f*rows[i][l]+2*g*rows[j][l]-3*M*range[l])
            if(missing>0)continue
          }
        }
      }
      for(let i of pick)need[i]-=rows[i][j]
      need[j]=deficit
      pick.push(j)
      descend(j+1,rest)
      pick.pop()
      for(let i of pick)need[i]+=rows[i][j]
    }
  }
  descend(0,budget)
}
for(let q=7;q<=2047;q++)one(q)
console.log(JSON.stringify({solutions,visited}))
"""
# Use the alternating Machin series, then enclose each sine by rationals.
def atan(q):
    s=sum(Q((-1)**j,(2*j+1)*q**(2*j+1))for j in range(30))
    return s,s+Q(1,61*q**61)
a,b=atan(5)
c,d=atan(239)
lo,hi=16*a-4*d,16*b-4*c
den=10**32
pi0=Q(int(lo*den),den)
pi1=Q(int(hi*den)+1,den)
def sine(x,k):
    v=x
    y=v
    for i in range(1,k+1):
        v*=-x*x/((2*i)*(2*i+1))
        y+=v
    return y
def small():
    rec=json.loads(subprocess.check_output(['node','-'],input=search.encode()))
    check(len(rec['solutions'])<=80)
    valid=set()
    scale=10**27
    for q,A in rec['solutions']:
        check(sum(A)*100<=101*q and len(A)==len(set(A))>=3)
        check(all(gcd(v,q)==1 and 1<=v<q/2 for v in A))
        top=sine(pi0/q,17),sine(pi1/q,18)
        bounds={}
        for x in A:
            left=right=0
            for y in A:
                if x==y:continue
                r=x*pow(y,-1,q)%q
                r=min(r,q-r)
                if r not in bounds:
                    check(pi1*r/q<pi0/2)
                    bounds[r]=(int(scale*top[0]/sine(pi1*r/q,18)),int(scale*top[1]/sine(pi0*r/q,17))+1)
                l,h=bounds[r]
                left+=l
                right+=h
            if right*1000<967*scale:break
            check(left*1000>=967*scale)
        else:valid.add((q,tuple(A)))
    expected={(11,(1,2,3,4)),(11,(1,2,3,5))}
    for n in range(3,12):
        for q in [2**n-1,2**n+1]:
            if q>2047 or q in (9,17):continue
            expected.add((q,tuple(sorted(min(2**j,q-2**j)for j in range(n)))))
    check(valid==expected and len(valid)==17)
    print('Small moduli',2041,'search nodes',rec['visited'],'survivors',len(valid))
def middle():
    # Sum the first exceptional upper bound on every allowed pair.
    N=65536
    divisors=[[] for i in range(N+1)]
    for a in range(2,N//2):
        for k in range(2*a,N+1,a):divisors[k].append(a)
    scale=10**9
    def up(x,y):return (x*scale+y-1)//y
    count=0
    peak=(0,0,0)
    for q in range(2048,N):
        m=(isqrt(1+4*(101*q//50))-1)//2-1
        div={b for b in divisors[q-1]+divisors[q+1] if 2*b<q}
        for y in div:
            if not y&(y-1) or 2*y==q-1:continue
            count+=1
            # Full rational baseline is rounded separately in four terms.
            t=up(2,3)+up(1,100*y)+up(43*q+1250*m,500*(q-y))+up(5*m,4*q)
            for b in div:
                if (b<y and not b&(b-1) and y%b) or (b>y and 2*((q+1)//b)*y>q):
                    v=y*pow(b,-1,q)%q
                    t+=up(1,min(v,q-v))
            if t>peak[0]:peak=(t,q,y)
    check(count==997666 and peak[0]<967000000)
    print("Middle pairs",count,"largest upper bound in billionths",peak)
if __name__=='__main__':
    small()
    middle()

# Optional 0.999 run. It uses an upper bound, so its records need a separate decision.
def optional():
    from pathlib import Path
    raw=[(7,[1,2,3]),(11,[1,2,3,4]),(11,[1,2,3,5])]
    for n in range(4,11):
        raw.append((2**n-1,[2**i for i in range(n-1)]+[2**(n-1)-1]))
        if 5<=n<=9:raw.append((2**n+1,[2**i for i in range(n)]))
    src=Path(__file__).resolve().parent/'code'/'173-loose.jsonl'
    if src.is_file():
        data=[json.loads(y)for y in src.read_text('utf-8-sig').splitlines()]
        check([d['q']for d in data]==list(range(7,1024)))
        check([(d['q'],a)for d in data for a in d['hits']]==raw)
    fail=[]
    for q,S in raw:
        a,b=sine(pi0/q,17),sine(pi1/q,18)
        L,U=[],[]
        for x in S:
            left=right=0
            for y in S:
                if y!=x:
                    c=x*pow(y,-1,q)%q
                    r=min(c,q-c)
                    check(pi1*r/q<pi0/2)
                    left+=a/sine(pi1*r/q,18)
                    right+=b/sine(pi0*r/q,17)
            L.append(left)
            U.append(right)
        if 1000*min(U)<999:fail.append(q)
        else:check(1000*min(L)>=999)
    check(len(raw)==15 and fail==[11,11,33,65])
    print('Threshold 0.999, raw candidates',len(raw),'excluded moduli',fail,'passing lists',len(raw)-len(fail))
if __name__=='__main__':optional()
