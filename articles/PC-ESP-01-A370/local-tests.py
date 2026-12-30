"""Arithmetic certificates for the uniform bounds. No external packages."""
from fractions import Fraction as Q
from math import isqrt
def need(t):
    if not t:
        raise ArithmeticError("failed bound")
def uniform():
    # Sum the first ten terms of 2 atanh(1/3) and bound the tail.
    log2=sum(Q(2,3**(2*k+1)*(2*k+1)) for k in range(10))+Q(9,8)*Q(2,3**21*21)
    need(4+40*log2*9<256)
    need(65-271*Q(1,4)+135*Q(1,16)>0)
    need(Q(33,1024)+Q(1,16)+(1+Q(80,512))/8<Q(95,100))
    need(Q(1,16)+Q(4*(512+80),2**16)<Q(1,10))
    need(4*Q(65536*192,2**24)==3)
    need(64*65536*192**5<=2**62)
    need(1024-62-8>600+14+6)
    need(2*(9+4*16+16896)<=34000)
    need(Q(11,4)*(1+96*log2)<192)
    print('Uniform constants verified')
def unit():
    # Each upper bound is a rational with a directed error at each prime.
    n=10**6
    sieve=bytearray(b'\1')*(n+1)
    for i in range(2,isqrt(n)+1):
        if sieve[i]:
            sieve[i*i::i]=bytes((n-i*i)//i+1)
    scale=10**35
    m=scale
    E={}
    nlarge=0
    for p in range(2,n+1):
        if sieve[p]:
            m=(p*m+p-2)//(p-1)
            if 29<=p<=1600:
                nlarge+=1
        if p in (1600,16000,1000000):
            E[p]=Q(m,scale)
    need(nlarge<=250 and E[1600]<Q('13.2'))
    def B(D,t,F=Q('14.1')):
        t=Q(t)
        return t+2*(F+5/t)/(D-2/t)
    for P,j,F,x,f in [(1000000,5000,512,'0.586136',26),(16000,300,26,'0.887602',18)]:
        need(B(j+1,'0.25',F)+j*E[P]/P<=Q(x))
        need(E[P]*(1+Q(j,P))<f)
    need(Q(100,1600)*Q('13.2')+B(3200,'0.056',18)<Q('0.949'))
    need(Q('0.315')+2*(18+5/Q('0.315'))/101<Q('0.986'))
    need(Q('13.2')*(1+Q(100,1600))<Q('14.1'))
    for p,d,t,mx in [(17,2048,'0.070','0.984118'),(19,1024,'0.100','0.969795'),(29,300,'0.180','0.956130')]:
        need(Q('14.1')/p+B(d,t)<=Q(mx))
    C=100+2048+2*1024+250*300
    need(C==79196)
    def product(hi):
        v=Q(1)
        for p in range(2,hi+1):
            if sieve[p]:
                v*=Q(p,p-1)
        return v
    for a,c,D,l,k,mx,new in [(7,13,2600,'0.062',4,'0.985526',617802796),
                             (5,7,560,'0.135',3,'0.988703',692556933756),
                             (3,5,1000,'0.100',5,'0.985329',2770920291954756)]:
        cost=product(c)-product(a)+Q('14.1')*sum(Q(1,p) for p in range(a+1,c+1) if sieve[p])**k+B(D,l)
        need(cost<=Q(mx))
        C+=D*((k-1)*(C-1)+1)
        need(C==new)
        print("Prime cutoff",a,"chain bound",C)
    need(C<2**52 and B(180,'0.25')<Q('0.65'))
    need(160*180**3*2**52<2**82)
    need(614+7+7+1600*165<2**82)
    print('Unit budget constants verified')
def graph():
    need(Q(1,2)+Q(1,2*160)+Q(72,160)<Q('0.96'))
    need(Q(8,3)>2+Q(1,8))
    need(Q(100,96)>1)
    need(3**100*3<2**204)
    print("Path and cycle constants verified")
if __name__=="__main__":
    uniform()
    unit()
    graph()
