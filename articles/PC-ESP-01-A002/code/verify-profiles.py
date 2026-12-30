"""Additional exact checks. Run this file inside its article code directory."""
from itertools import product,combinations,combinations_with_replacement
from collections import Counter, deque
from pathlib import Path
import json,re
here=Path(__file__).resolve().parent
if not __debug__:raise ValueError('Enable assertions')

def profiles():
    options=[x for m in range(3,7) for x in combinations_with_replacement(range(1,9),m)
             if sum(x)==8 and max(Counter(x).values())<=4]
    assert [sum(len(x)==m for x in options) for m in range(3,7)]==[5,5,3,1]
    cubes={i**3%13 for i in range(13)}
    ok=[]
    for a,b in combinations_with_replacement(options,2):
        if len(a+b)<9 or sum(t*t for t in a+b)%13:continue
        ok.append((a,b))
        assert (sum(t**3 for t in a)-sum(t**3 for t in b))%13 not in cubes
    assert len(ok)==1 and set(ok[0])=={(1,1,1,1,2,2),(1,1,2,2,2)}
    print('Profiles',len(options),'pairs after square test',len(ok),'pairs after cube test',0)

profiles()
