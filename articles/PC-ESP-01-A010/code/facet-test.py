"""Decide the rational sawtooth cone on one period by exact elimination."""
from fractions import Fraction as F
from math import gcd

def system(columns,b):
    # Return None on inconsistency. Fail explicitly if the columns are dependent.
    w=len(columns)
    rows=[list(map(F,(*row,v))) for row,v in zip(zip(*columns),b)]
    if not columns:
        return None if any(b) else []
    for j in range(w):
        i=next((i for i in range(j,len(rows)) if rows[i][j]),None)
        if i is None:
            raise ArithmeticError("dependent columns")
        rows[j],rows[i]=rows[i],rows[j]
        pivot=rows[j][j]
        rows[j]=[x/pivot for x in rows[j]]
        for i,r in enumerate(rows):
            if i!=j and r[j]:
                rows[i]=[x-r[j]*y for x,y in zip(r,rows[j])]
    return None if any(r[-1] for r in rows[w:]) else [r[-1] for r in rows[:w]]

def saw(a,d,k):
    return F((a*k)%d,d)

def decide(f):
    q=len(f)
    if not q:
        raise ValueError("empty period")
    g=[F(f[0])-F(v) for v in f]
    den=[d for d in range(2,q+1) if q%d==0]
    pairs=[(d,a) for d in den for a in range(1,(d+1)//2) if gcd(a,d)==1]
    tot=system([[int(k%d!=0) for k in range(q)] for d in den],
               [g[k]+g[-k] for k in range(q)])
    if tot is None:
        return None
    b=system([[saw(a,d,k)-saw(-a,d,k) for k in range(q)] for d,a in pairs],
             [g[k]-g[-k] for k in range(q)])
    if b is None:
        return None
    weights={}
    for d,total in zip(den,tot):
        for (h,a),x in zip(pairs,b):
            if h==d:
                weights[d,a]=max(F(0),x)
                weights[d,d-a]=max(F(0),-x)
                total-=abs(x)
        if total<0:
            return None
        if d==2:
            weights[2,1]=total
        else:
            weights[d,1]+=total/2
            weights[d,d-1]+=total/2
    if any(sum(x*saw(a,d,k) for (d,a),x in weights.items())!=v for k,v in enumerate(g)):
        raise ArithmeticError("reconstruction")
    return {k:v for k,v in weights.items() if v}

def test():
    for q in range(1,49):
        f=[7-sum(F((a*a+3*a+2)%11,13)*saw(a,q,k) for a in range(1,q))
           for k in range(q)]
        if decide(f) is None:
            raise ArithmeticError(q)
        if q>1 and decide([saw(1,q,k) for k in range(q)]) is not None:
            raise ArithmeticError("wrong sign")
    f=[-saw(1,5,k)+F(1,5)*saw(4,5,k) for k in range(5)]
    if max(f)!=0 or decide(f) is not None:
        raise ArithmeticError("odd constraint")
    print("valid periods 48, sign exclusions 47, odd obstruction",*[str(t) for t in f])
    print("period 12",decide([3-saw(1,3,k)-2*saw(5,12,k) for k in range(12)]))

if __name__=="__main__":
    test()
