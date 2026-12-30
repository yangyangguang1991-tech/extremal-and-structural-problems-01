"""Endpoint checks for the rational path comparison. Standard library only."""
from fractions import Fraction as F

def verify(x):
    if not x:
        raise ArithmeticError("strict endpoint check failed")

def bounds(k, c, m):
    verify(k >= 4 and c >= 4 and m >= 160*k**3*c)
    verify(c+2*k*(8*c+1) <= 17*k*c)
    verify(17*k*c+1 <= 18*k*c)
    height = (1+F(1,m))/2 + F(72*k**3*c,m)
    verify(height <= F(96,100))
    return height

# The two positive terms decrease in m for fixed k and c.
verify((1+F(1,160*4**4))/2+F(72,160) <= F(96,100))
verify(2*(9+4*16+16896) <= 34000)
# With ell >= 1 use 14 + 2 ell <= 16 ell^2.
verify((1 << 16) + (512+80)*4*16 < (1 << 20) // 10)
verify(4*192*2**16 <= 3*2**24)
verify(1024-62-8 > 600+14+6)
verify(3**101 < 2**204 and 6**204 <= 2**612)
for b in [1, 2, 3, 4, 7, 8, 17, 128, 1023, 4096]:
    ell=b.bit_length()
    k=2**16*b*b
    h=2**16*b*ell
    p=2**24*b**4
    d=(2*h*k)**(512*ell)
    c=k*(d+1)
    m=160*k**3*c
    bounds(k,c,m)
    verify(h <= k and p<=2**(24*ell))
    verify(m*m < 1 << (34000*ell**2))
    verify(64*b*k*(192*b)**5 <= 2**62*b**8)
    verify(2048*b+1+20+b+2+512*b < 2**16*b)
    if b == 1:
        print("Unit budget, bits of squared parameter", (m*m).bit_length())
print("General comparison and ten endpoint examples passed.")
special=bounds(180,2**52,2**82)
verify(F(1,4)+2*(F(141,10)+20)/(180-8) < F(65,100))
verify(2*82 == 164)
verify(630+7+1600*165 < 2**82)
print("Unit budget with refined chain bounds, relative height at most", special)
print("Exponent for the refined double exponential", 164)
