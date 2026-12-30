"""Independent binary recursion at the new tail bound."""
import json,runpy
from math import isqrt
from fractions import Fraction as F
from pathlib import Path
if not __debug__:
    raise RuntimeError('Use Python without -O')
root=Path(__file__).parent
values=json.loads((root/'rank1475.cjs.stdout.txt').read_text(encoding='ascii'))
env=runpy.run_path(str(root/'212-digits.py'))
S=sum(q*q for q in range(100001,101474))
m=isqrt(S+101473**2)-101473
R,H=S-m*m,S+m*m
assert m==3766146 and 5*H>R>2*m*101473
assert R*R+4*m*m*S==H*H
cost=F(R+2*m*sum(range(100001,101474)),25*H)
assert cost<F(1536,1000) and cost==F(values['tTimesTailSum'])
num=env['evaluate'](11,1475,2*m*101475,-2*m,5*H,R)
p=F(num,(26*H*H)**4)
assert p==F(values['purity'])
print(json.dumps(dict(rank=1475,matched=True,purity=str(p),tailProduct=str(cost)),indent=2))
