"""Symbolic audit of the five-variable system and the Pfaffian degree count."""
from sympy import Poly, Rational, cancel, diff, prod, symbols


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    u, h, v, a, X = x = symbols("u h v a X")
    U, V, M, K = z = symbols("U V M K")
    p = symbols("p")
    nu, r = p - 1, p / 2
    tau = a/(1+a)
    s = u/((u+h)*(1+u*h))
    f = [h*(1-u*U)-U+u,
         (1+a)*v*(u+h)*(1+u*h)-a*u*(1+v)**2,
         M-1,
         (1+2*a)*(1+v)*(1-V)-(1+a)*(1-h*h)*(1-v*V),
         (2*X+1)*(1+a)*K*(1-v*V)-(1+2*a)*(1-v)]
    assert cancel(f[0] / (1-u*U) - (h-(U-u)/(1-u*U))) == 0
    assert cancel(f[1]/((1+a)*(u+h)*(1+u*h)) - (v-tau*s*(1+v)**2)) == 0
    assert cancel(f[3]/((1+a)*(1-v*V)) -
                  ((1+tau)*(1-(V-v)/(1-v*V))-(1-h*h))) == 0
    assert cancel(f[4]/((1+a)*(1-v)) -
                  ((2*X+1)*K*(1-v*V)/(1-v)-(1+tau))) == 0
    # Ordered basis v, h, a, 1+a, 1+v, X, 1+X in the log of the g equation.
    half = Rational(1, 2)
    got = [nu/2, r-1, -nu/2+r-1, nu+nu/2-(r-1), -nu, -r, 1-r]
    want = [nu/2, r-1, -half, nu+half, -nu, -r, 1-r]
    assert all(cancel(a0-b0)==0 for a0,b0 in zip(got, want))
    # Each row records logarithmic partials with respect to u,h,v,a,X.
    J = [[nu/u, 0, 0, 0, 0],
         [0, 0, nu/v, 0, 0],
         [0,(r-1)/h,nu/(2*v)-nu/(1+v),-half/a+(nu+half)/(1+a),-r/X+(1-r)/(1+X)],
         [0,0,-nu/(1+v),nu/(1+a),-p/X]]
    weights = [2]*5 + [1]*4
    def weight(expr):
        poly = Poly(cancel(expr), *(x+z))
        return max(sum(w*d for w,d in zip(weights, powers)) for powers in poly.monoms())
    wf = list(map(weight,f))
    assert wf == [5,10,1,9,8]
    print("Residual weights", wf)
    objective = sum(t*t for t in f)
    degrees = []
    for i, base in enumerate(x):
        derivative = diff(objective,base)
        derivative += sum(diff(objective,zz)*zz*row[i] for zz,row in zip(z,J))
        scale = base if i < 2 else base*(1+base)
        degrees.append(weight(scale*derivative))
    assert degrees == [20,20,22,22,18]
    print("Scaled gradient weights", degrees)
    factors = list(x) + [1+v,1+a,1+X]
    D = prod(factors)
    assert weight(D) == 16
    for row in J:
        for entry in row:
            if entry:
                assert weight(D*entry) <= 14
    alpha = 17
    total = 2**10 * prod(degrees) * (5*alpha+sum(degrees)-5+1)**5
    assert total % 32 == 0 and total//32 == 22886705699300044800
    print("Global bound before sign symmetry", total)
    print("Bound on retained triples", total//32)


if __name__ == "__main__":
    main()
