"""Second exact check using the Fourier sum and a shifted power basis.
Run in the same directory as odd-orders.py. The tail beyond each cutoff is analytic.
"""
from math import comb, factorial
from pathlib import Path
import runpy
import sys

if not __debug__:
    raise RuntimeError("Enable assertions.")

methods=runpy.run_path(str(Path(__file__).with_name("odd-orders.py")))
D=65536

def interval(a,x,y,d):
    # Coefficients of (1+t)^m d^m P((x+y t)/(d(1+t))).
    m=len(a)-1
    u=[a[-1]]
    scale=1
    for k in range(1,m+1):
        scale*=d
        r=a[m-k]*scale
        u=[x*u[0]+r]+[y*u[i-1]+x*u[i]+comb(k,i)*r for i in range(1,k)]+[y*u[-1]+r]
    return u

def check(n):
    # sin(jt)/sin(t) at cos(t) = 2u-1, via the angle addition formula.
    basis=[[0]*n,[1]+[0]*(n-1)]
    for k in range(1,n):
        b,c=basis[-2:]
        basis.append([(4*c[i-1] if i else 0)-2*c[i]-b[i] for i in range(n)])
    weights=[comb(2*n,n-j) for j in range(n+1)]
    a=[0]*(n-1)+[1]
    r=1
    bound=0
    inspected=0
    while 4*n**3*(n-1)**r > n**r:
        raw=[sum(weights[j]*j**r*basis[j][k] for j in range(1,n+1))for k in range(n)]
        assert raw[-1]>0 and all(z*a[-1]==v*raw[-1] for z,v in zip(raw,a))
        bound=methods['safe_tail'](a,bound,D)
        assert all(x>0 for x in interval(raw,bound,D,D))
        if bound:
            # Use direct homogeneous evaluation to compare a genuine sample
            # against a strict polynomial inequality on the complement.
            d=2**43
            q=[0]*(n+1)
            for k,v in enumerate(raw):
                q[k]-=(2*k+1)*v
                q[k+1]+=2*(k+1)*v
            def ev(seq,x):
                v=seq[-1]
                for j,c in enumerate(reversed(seq[:-1]),1):
                    v=v*x+(c<<(43*j))
                return v
            lo=hi=d
            for j in range(1,16*n+1):
                lo=d-(d*j*j)//(16*n)**2
                if ev(q,lo)<=0:
                    break
                hi=lo
            for _ in range(44):
                z=(lo+hi)//2
                if ev(q,z)>0:
                    hi=z
                else:
                    lo=z
            best=max(x*(d-x)*ev(raw,x)**2 for x in (lo,hi))
            assert best>0
            # H(u)=best-d^(2n)*u*(1-u)*P(u)^2.
            h=[best]+[0]*(2*n)
            for i,b in enumerate(raw):
                for j,c in enumerate(raw):
                    v=b*c<<(86*n)
                    h[i+j+1]-=v
                    h[i+j+2]+=v
            # Convert once, then use the substitutions t -> t/(t+2)
            # and t -> 1+2t, clearing positive denominators.
            stack=[(interval(h,0,bound,D),0)]
            m=2*n
            while stack:
                row,depth=stack.pop()
                if min(row)>0:
                    inspected+=1
                    continue
                assert depth<55,(n,r,depth)
                # Equivalent bisection of the projective coordinate interval.
                def shift(seq):
                    b=seq[:]
                    for j in range(m):
                        for i in range(m-1,j-1,-1):
                            b[i]+=b[i+1]
                    return [x<<i for i,x in enumerate(b)]
                stack.extend(((shift(row),depth+1),(shift(row[::-1])[::-1],depth+1)))
        a=methods['advance'](a)
        r+=2
    print(n,(r-1)//2,inspected,sep=",",flush=True)

if __name__=="__main__":
    limit=int(sys.argv[1]) if len(sys.argv)>1 else 24
    assert limit>=2
    print("Degree,Fourier comparisons,Positive intervals")
    for n in range(2,limit+1):
        check(n)
