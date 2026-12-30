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
def graph():
    need(Q(1,2)+Q(1,2*160)+Q(72,160)<Q('0.96'))
    need(Q(8,3)>2+Q(1,8))
    need(Q(100,96)>1)
    need(3**100*3<2**204)
    print("Path and cycle constants verified")
if __name__=="__main__":
    uniform()
    graph()
