from math import isqrt
from fractions import Fraction as F

scale=1<<112
for w in [[1],[1,1],[1,3],[1,2,6,9],[1,1,1,99,17],[1,1,2,3,5,8,13,21]]:
    d=len(w)
    total=sum(w)
    for n in [2,3,10,33,100]:
        h=0
        for a in w:
            p=[1]
            for i in range(n):
                p=[x*(total-a)+a*y for x,y in zip(p+[0],[0]+p)]
            assert sum(p)==total**n
            R=sum(m*isqrt(a*k*scale**2//(n*total)) for k,m in enumerate(p))
            h+=2*F(a,total)-2*F(R,scale*total**n)
        u=sum(min(F(2*a,total),F(total-a,total*n)) for a in w)
        assert h<=u<=F(d-1,n)
    for N in range(1,401):
        nums=[a*d+total for a in w]
        k=[N*q//(2*d*total) for q in nums]
        s=max(0,((N-1)//d).bit_length())
        assert sum(k)<=N and (d<<s)>=N and (not s or d<<(s-1)<N)
        assert 2*sum(min(F(2*a,total),F(q*q,d*total**2*(v+1))) for a,q,v in zip(w,nums,k))<=F(8*d,N)
    print(d,total,"empirical",5,"allocations",400)
