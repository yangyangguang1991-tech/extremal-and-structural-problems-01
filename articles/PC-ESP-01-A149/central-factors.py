"""A direct six-root test for the two exterior factors in the central equations."""

def lift(fun, residue, exponent):
    value, modulus = residue, 5
    assert fun(value) % 5 == 0
    for _ in range(1, exponent):
        values = [x for d in range(5) if fun(x := value + d*modulus) % (5*modulus) == 0]
        assert len(values) == 1
        value, modulus = values[0], modulus*5
    return value

def polynomial(roots, modulus):
    v = [1]
    for a in roots:
        v = [(y-a*x) % modulus for x,y in zip(v+[0], [0]+v)]
    return v

def check(k):
    q = 5**k
    p = lambda x: x*(x-1)*(x-4)
    s = lift(lambda x: x*(25*x-1)*(25*x-4)-4, 1, k)
    b = lift(lambda x: p(x)-100, 1, k)
    c = lift(lambda x: p(x)-100, 4, k)
    # Lift square roots in the three indicated residue classes.
    a0 = 5*lift(lambda x: x*x-s, 1, k)
    a1 = lift(lambda x: x*x-b, 1, k)
    a2 = lift(lambda x: x*x-c, 2, k)
    F = polynomial([0,0,1,-1,2,-2],q)
    G = polynomial([a0,-a0,a1,-a1,a2,-a2],q)
    assert [(x-y)%q for x,y in zip(F,G)] == [100]+[0]*6
    U, V = 4, (b*c) % q
    assert (V-U)%5 == 0
    assert (V*s-4)%q == 0
    assert (U*s-4)%125 == 0 and (U*s-4)%625 != 0
    return (U*s-4)%625

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    residues={check(k) for k in range(4,65)}
    assert len(residues)==1
    print("Verified all seven coefficients at 61 precisions from 5^4 through 5^64.")
    print("Correct central residual 0 at every precision.")
    print("Residual using the first exterior factor twice modulo 625",residues.pop())
