"""Read only. Integer word products and rational endpoints. No optimizer or database needed."""
import sys,json
from collections import Counter
from functools import lru_cache
from itertools import product
from fractions import Fraction as Q
from pathlib import Path
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
floor=Q('0.16466076499634155387586279730499278')
prior=Q(43909597727740300738488702243933836960883269,266666598218431409910255450806782866578796890)
def reduceA(w):
 out=[]
 for x in w:
  if out and (out[-1]^x)<2:
   out[-1]=(x&2)|((x^out[-1])&1)
  else:out.append(x)
 return tuple(out)
def reduceB(w):
 out=[]
 for x in w:
  if out and out[-1]==x:out.pop()
  else:out.append(x)
 return tuple(out)
@lru_cache(80000)
def signed(a,b):
 # Canonicalize over independent changes of label, setting transposition and adjoint.
 images={}
 for i,j in product((0,1),repeat=2):
  B=tuple(v^(i*2+j) if v<4 else 4 for v in b)
  f=(-1)**(i*a.count(1)+j*a.count(3))
  for A,C,s in ((a,B,f),(tuple(x^2 for x in a),tuple((0,2,1,3,4)[v]for v in B),f*(-1)**(len(b)-b.count(4)))):
   for w in ((A,C),(A[::-1],C[::-1])):
    if images.setdefault(w,s)!=s:return ((),()),0
 t=min(images)
 return t,images[t]
