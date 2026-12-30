"""Exact majorants from the inverse radius, without rounding intermediate derivatives."""
from fractions import Fraction as F
one=F(1)
eps=one/50000
rad=one/1000
pi=F(22,7)
inv=1/(1-2*rad)
i1,i2,i3=[2*j*inv**(j+1) for j in range(1,4)]
J=F(2,3)
def less(label,x,y):
    assert x<y,(label,x,y)
    print(label, 'below',y,'with positive margin in millionths',int((y-x)*10**6))
A=(2*rad*(inv**2+3*inv**3)+rad**2*(i2+3*i3))/3
E=2*rad*i1+2*(inv-1)+4*rad*J*inv+2*rad**2*i1*J
f=E+A
a=(f+inv+rad*i1)/3
bounds={'auxiliary derivative':(A,F(28,10000)),'time change':(E,F(11,1000)),
        'axis forcing':(f,F(14,1000)),'raw velocity':(a,F(34,100)),
        'normalized velocity':(a*(2+2*rad*J),F(681,1000)),
        'gradient':(F(2,3)*(2*rad*inv**2+rad**2*i2),F(14,10000)),
        'axis derivative':(f+A,F(17,1000)),'weighted mixed derivative':((2+E)/4,F(503,1000))}
for key,pair in bounds.items():
    less(key,*pair)
lip=max(bounds[k][0] for k in list(bounds)[4:])
less('radius',4*pi*eps+lip*rad,rad)
less('solution divided by amplitude',4*pi/(1-lip),44)
h=44*eps
less('time divided by amplitude',88*J,59)
less('position divided by amplitude',88*(1+h*J)+44*J,118)
less('primitive divided by squared amplitude',F(4,3)*44**2*inv**2,2700)
less('physical error constant',2700+2*pi*(59+236),4600)
less('mode loss',4600*eps,F(1,2))
less('momentum displacement',2*rad/(F(149,100)-1-rad),F(5,1000))
# Coefficients of cos(r-s) after replacing products by sum and difference.
assert 2*F(1,2)+2*F(1,2)==2
assert -2*2*F(1,2)==-2
print('Difference harmonics in the potential and kinetic terms',2,-2)
