"""Exact interpolation and row coverage independently of the quadrature functions."""
from fractions import Fraction as F
import json,re
from pathlib import Path
base=Path(__file__).resolve().parent
d=base
def read(path):return path.read_text(encoding='utf-8')
rows=json.loads(read(d/'kernels.json'))
def tab(name):
    ans=[]
    for x,y,z in re.findall(r'^\| (\d+\.\d+) to (\d+\.\d+) \| (\d+\.\d+) \|',read(d/name),re.M):
        ans.append(tuple(map(F,(x,y,z))))
    return ans
small=tab('stationarity.md')
large=tab('matrix.md')
for line in read(d/'quadratic.md').splitlines():
    if re.match(r'^\| \d+ \| \d+ \|',line):
        a,b,*_,v=map(int,line.strip('|').split('|'))
        small.append((max(F(6,5),1+F(a,1024)),1+F(b,1024),F(v,1000)))
small=[t for t in small if t[0]<=t[1]]
assert len(large)==14 and len(small)>10
grid={F(53,50),F(1963,1000)}
def margins(line):
    return list(map(int,line.split()))
source=[margins(l)for l in read(d/'bridge.txt').splitlines() if l[:1].isdigit()]
ind=[margins(l)for l in read(d/'bridge-cross.txt').splitlines() if l[:1].isdigit()]
assert len(source)==len(rows)==len(ind)==38
import sys
if not __debug__:raise RuntimeError("Enable assertions.")
if sys.argv[1:] not in ([],['--recompute']):raise SystemExit('Usage: python -B margins.py [--recompute]')
captured=[margins(l)for l in read(d/'margins.txt').splitlines()]
assert len(captured)==38
if sys.argv[1:]:
    from flint import arb
    import bridge
    for row,cert in zip(rows,captured):
        a,b,H,entries=row
        scale,n,L=(2,384,256) if a>=1906 else (H,256,224)
        costs=bridge.trial(a,b,n,L)
        left,right=arb(a)/1000,arb(b)/1000
        q1,q2=left/(left-1),right/(right-1)
        assert cert[:2]==[a,b] and len(cert)==2+len(entries)
        for point,lower in zip(entries,cert[2:]):
            v=2*arb.pi()*point[0]/1000
            cv=[arb(i)/10**11 for i in point[1:]]
            main=bridge.near(v,cv,H,q1,q2,scale)
            exterior=bridge.far(v,cv,H,q1,q2,scale)
            penalty=right*(v*(b-a)/a)**2/96
            for p,ip,f,g in zip((left,right),costs,main,exterior):
                assert ip>0 and f>0 and g>0
                # The logarithm of the ratio of the normalized functional to the two test norms.
                t=(1-(-p*v).exp())/(p*v)
                lower_score=(t.log()-ip.log()-(p-1)*(f+g).log())/p-penalty
                assert lower_score>arb(lower)/10**9,(a,b,point[0])
        print("Recomputed",a,b,flush=True)
def atan_partial(x,k):return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(k))
# Machin's identity with alternating upper and lower truncations.
assert 16*atan_partial(F(1,5),7)-4*atan_partial(F(1,239),2)<F(355,113)
pi=F(355,113)
def vertex(x,y,c):
    # q(t)=x+(y-x-c)t+c t^2
    assert c>0
    t=min(F(1),max(F(0),(c+x-y)/(2*c)))
    return (1-t)*x+t*y-c*t*(1-t)
def chord(x,y,c):
    # Independent discriminant test at a given lower bound
    if x<0 or y<0:return False
    return c<=x+y or 4*x*y>=(c-x-y)**2
def asnum(x):return F(x,1000)
res=[]
previous=1060
for (a,b,H,nodes),r,t,(left,right,*W) in zip(rows,source,ind,captured):
    assert a==previous==left<b==right and a>1000 and b<2000
    assert H>=1 and (a<1906 or H<=2)
    previous=b
    assert all(len(v)==19+16*H and all(type(c)==int for c in v)for v in nodes)
    y=[v[0]for v in nodes]
    assert len(y)==len(W)>=2 and min(W)>0
    assert r[:6]==t[:6]==[a,b,H,y[0],y[-1],len(y)]
    assert min(W)==r[6] and min(t[6:])>0
    lo,hi=asnum(y[0]),asnum(y[-1])
    aa,bb=asnum(a),asnum(b)
    cuts={aa,bb}|{v for table in [small,large] for u,w,_ in table for v in (u,w) if aa<v<bb}
    x=sorted(cuts)
    grid.update(cuts)
    for point in x+[(s+r)/2 for s,r in zip(x,x[1:])]:
        assert lo<=max(upper for l,u,upper in small if l<=point<=u),(point,'low')
        assert hi>=min(lower for l,u,lower in large if l<=point<=u),(point,'high')
    for i,(s,e) in enumerate(zip(y,y[1:])):
        assert 0<s<e
        x,z=F(W[i],10**9),F(W[i+1],10**9)
        C=bb*(2*pi*asnum(e-s))**2/24
        m=vertex(x,z,C)
        assert m>0 and chord(x-m,z-m,C)
        assert not chord(x-m-F(1,10**16),z-m-F(1,10**16),C)
        res.append((m,aa*m,a,b,s,e))
assert len(res)==192 and previous==1963
assert min(t[1]for t in res)>F(119,1000000)
print("All 38 rows, 230 nodes and 192 height intervals covered.")
print("Rational exponent breakpoints",len(grid))
for i in (0,1):
    val=min(res,key=lambda k:k[i])
    print("Lowest certified bound",i,val[i],val[i].numerator*10**12//val[i].denominator,"trillionths",val[2:])
print("The quantitative claim applies on the tabulated height intervals only.")
