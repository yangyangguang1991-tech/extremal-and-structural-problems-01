from math import factorial, prod
def v(a,p):
    assert a
    r=0
    while a%p==0:
        r+=1
        a//=p
    return r
def phi(n,p):
    l=0
    while p**(l+1)<n:
        l+=1
    return v(factorial(n-1),p)+l+1
def sym(n,p):
    return phi(n,p)+(p==2)*(1+int(n&(n-1)==0))
def limit(A,p):
    def test(t):
        w=[v(t-x,p) for x in A if x!=t]
        return sum(w)+max(w)+1
    assert len({a%p for a in A})>=2
    return max(map(test,A))
for n in range(3,101):
    for p in [2,3,5,7,11,13,17,19,23,29]:
        assert limit(range(n),p)==phi(n,p)
        m=n//2
        A=range(-m,m+1) if n%2 else (list(range(-m,0))+list(range(1,m+1)) if p==2 else range(1-n,n,2))
        assert limit(A,p)+(n%2)*v(2,p)<=sym(n,p)
    if n<13:
        C=prod(p**sym(n,p) for p in (2,3,5))
        print(n,C)
        if n==11:
            assert C==11197440000
print('980 sets of local thresholds verified')
