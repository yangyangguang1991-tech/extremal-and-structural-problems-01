"""Check the polynomial correction basis and sign reversals over the integers."""
import json
from math import comb

def check(value):
    if not value:
        raise ArithmeticError("polynomial identity failed")

def basis(b,a):
    return [(-1)**(d-a)*comb(b-a,d-a) if d>=a else 0 for d in range(b+1)]

def verify():
    count=0
    for b in range(13):
        for j in range(b+1):
            target = [int(k==j) for k in range(b+1)]
            for a in range(b+1):
                f = target[a]
                target = [c-f*v for c,v in zip(target,basis(b,a))]
            check(not any(target))
            count+=1
    # Two distinct evaluations suffice for the two affine identities.
    for x in (0,1):
        B, H = 3*x-2, 1-2*x
        check(B+2*H==-x and B+H==x-1)
    return count

if __name__ == "__main__":
    print(json.dumps(dict(monomials=verify(),sign_identities=2)))
