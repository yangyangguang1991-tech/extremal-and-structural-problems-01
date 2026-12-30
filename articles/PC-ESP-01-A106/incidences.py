"""Verify the large integer certificates by accumulating oriented incidence columns."""
from collections import defaultdict, deque
from hashlib import sha256
from math import gcd
from pathlib import Path
import sys
import json
import re

def check(n,d,label,raw,lo):
    assert label==1 and len(raw)==2*d
    assert all(re.fullmatch(r"-?[0-9]{1,16835}",s) for s in raw)
    vals=list(map(int,raw))
    b=vals[-1]
    x=deque([0]+vals[:d-1]+[vals[d-1]],maxlen=d+1)
    y=deque([0]+vals[d-1:-1],maxlen=d+1)
    S=x[1]+y[1]
    assert S and b>0 and gcd(b,S)==1
    # The two entries are the two row-basis coefficients at a label.
    rows=defaultdict(lambda:[0,0])
    def add(p,q,r,t):
        rows[p%n][0]+=t
        rows[q%n][1]+=t
        rows[r%n][0]-=t
        rows[r%n][1]-=t
    add(0,2,3,b)
    for j in range(1,n):
        if j<=d:
            u,v=x[j],y[j]
        else:
            u=x[1]+y[2]-y[1]
            v=x[0]+y[1]-u
            x.append(u)
            y.append(v)
        assert u and v
        add(j,j+1,j+d+1,u)
        add(j,j+d+1,j+d,v)
        # Future terms have positive offsets at most d+1.
        # Wraparound only reaches labels 0 through d.
        if j>d:
            assert rows.pop(j)==[0,0]
    assert set(rows)==set(range(d+1))
    assert all(v==[0,0] for v in rows.values())
    e=n-1
    assert lo**e < b*10**(6*e) < (lo+1)**e
    print(n,d,2*n-1,"columns",n,"labels",len(str(b)),"digits",str(b)[:16],str(b)[-16:])

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    data=(Path(__file__).resolve().parent/"code"/"cyclic-large.cjs").read_bytes()
    assert sha256(data).hexdigest()=="9b3c534bae300346ade003105e7bf53c6396b60318181e3e77e5dd505eca50c6"
    if hasattr(sys,"set_int_max_str_digits"):
        sys.set_int_max_str_digits(17000)
    records=[json.loads(line[7:line.rindex("]")+1]) for line in data.decode().splitlines() if line.startswith("verify([")]
    assert len(records)==2
    for rec,(n,d,lo) in zip(records,[(20011,67,2634323),(40009,83,2634967)]):
        assert rec[:2]==[n,d]
        check(*rec,lo)
    assert 1381205**3<2634967*10**12
    print("Both incidence sums vanish at every label. Both primitive relations and strict bounds verified.")
