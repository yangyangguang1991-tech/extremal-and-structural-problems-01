"""Independent finite exclusion using populations indexed by absolute value."""
from math import gcd,isqrt
from itertools import product
from sys import setrecursionlimit
setrecursionlimit(2500)
if not __debug__:
    raise RuntimeError('Do not disable assertions.')

def possible_pairs():
    for D in range(1,167):
        for P in range(4*D+1,830):
            if P<5*D:
                if 8*P*P-31*P*D-17*D*D<0: continue
                if 8*P*P-31*P*D-17*D*D-35*P+70*D-35>0: continue
            elif (7*D-5)*P>31*D*D-10*D+5: continue
            yield D,P

def check(D,P,counts):
    C=2*(P-D)
    B=(D+1)*P+(D-1)**2
    a,b=((10*P+20*D,P+9*D) if P<5*D else (70*D,14*D))
    E=2450*B-140*a*P+140*b*C+a*a+2*sum((a-b*t)**2 for t in range(1,5))
    counts[0]+=1
    def finish(v,S,Q,M,F):
        counts[1]+=1
        u=C-S
        even=P*F-M*M
        assert even>0
        # The signed sum differs from S by a multiple of two.
        # Cauchy applied to orientation differences bounds its size.
        V=min(S,isqrt((B-Q)*sum(t*t for t in range(1,len(v)) if v[t])))
        for m in range(S%2,V+1,2):
            if m+u<=P and m>u: continue
            G=gcd(even,P*M-m*m)
            if G<=P: continue
            counts[2]+=1
            for k in range(1,G//P+1):
                modulus=k*P+1
                if modulus%2==0 or G%modulus: continue
                counts[3]+=1
                c=(-k*m)%modulus
                if 2*c>modulus:c-=modulus
                if abs(c)>k*u:continue
                counts[4]+=1
                choices=[]
                for j in range(1,len(v)):
                    bound=min(v[j],2*D-v[j],isqrt(B-Q))
                    if v[j]:
                        choices.append([(j,d) for d in range(-bound,bound+1) if (d-v[j])%2==0])
                for sol in product(*choices):
                    if sum(j*d for j,d in sol)!=m:continue
                    if Q+sum(d*d for j,d in sol)>B:continue
                    if (P*sum(j**3*d for j,d in sol)-m*M)%modulus:continue
                    occ=v[0] if not c else 0
                    if c and abs(c)<len(v):
                        occ=(v[abs(c)]+(1 if c>0 else -1)*dict(sol).get(abs(c),0))//2
                    if k*(B-Q-sum(d*d for j,d in sol))<4*occ:continue
                    counts[5]+=1
                    raise AssertionError((D,P,k,c,v,sol))
    def branch(t,left,S,Q,M,F,rem,v):
        if S+left*t>C or Q>B or rem<0:return
        if left==0:
            finish(v,S,Q,M,F)
            return
        h=a-b*t
        # If t>0, twice the sum of the two squared counts equals
        # population squared plus orientation difference squared.
        if t and h<0 and 2450-140*h>rem:return
        rad=isqrt(2*rem)
        if t:
            low=max(0,(2*max(h,0)-rad+69)//70,left*(t+1)+S-C)
            top=min(2*D,left,(2*max(h,0)+rad)//70)
        else:
            low=max(0,(a-isqrt(rem)+69)//70)
            top=min(D,left,(a+isqrt(rem))//70)
        for w in range(low,top+1):
            val=(70*w-h)**2 if not t else ((70*w-2*h)**2-4*min(h,0)**2)//2
            if val>rem:continue
            q=Q+2*w*w if not t else Q+w*w
            branch(t+1,left-w,S+w*t,q,M+w*t*t,F+w*t**4,rem-val,v+[w])
    if E>=0:branch(0,P,0,0,0,0,E,[])

if __name__=='__main__':
    rows=[[0]*6 for i in range(3)]
    for d,p in possible_pairs():
        check(d,p,rows[0 if 8*p>=35*d else (1 if d<=64 else 2)])
    print('Pairs, absolute distributions, gcd tests, odd divisors, centers, survivors')
    for label,row in zip(('Main','Boundary','Overlap'),rows):
        print(label,*row)
    assert rows[0][0]==202 and rows[1][0]==22 and rows[2][0]==146
    assert not any(r[-1] for r in rows)
