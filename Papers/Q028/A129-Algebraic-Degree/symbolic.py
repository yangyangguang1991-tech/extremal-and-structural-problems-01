"""Independent exact algebra in SymPy. No output of verify.py is read."""
from sympy import Poly, Rational, cancel, resultant, symbols


def same(x, y):
    if cancel(x - y) != 0:
        raise ArithmeticError(f"Failed identity: {x} = {y}")


def main():
    if not __debug__:
        raise RuntimeError("Assertions required.")
    x, X, t, w, b, q, rho, y = symbols("x X t w b q rho y")
    V = x**2 + x + 1
    B = (x**2 + 1) * (x + 1)
    W = V**2 - x**3
    alpha = V / (rho * B)
    beta = alpha * rho**4 * x**3 / V
    for lam in [rho, rho * x]:
        same(alpha + beta / lam**4, 1 / lam)
    same((t - y) * (t - y - 1) + 2 * ((t-y)*y - w) + y**2,
         t * (t - 1) - 2 * w + y)
    same(1 + (x/V)**2 + (x**4 + 1)/(x*V), B**2/(x*V**2))
    same(b**2 * (1 + B**2/(x*V**2*b**2) - (1-(x/V)**2) * (1 + 1/b)),
         (x/V)**2 * (b - B/x) * (b - B/x**2))
    b0 = B / x**2
    tau = x**3 / V**2
    s = V**2 / W
    w0 = s**2 / b0**2
    y0 = (1 - (x/V)**2) * w0
    same(((s - y0)*y0 - w0) / w0, x**2*(x**2+1)*(x**3-x**2-x-1)/W**2)
    G = V**9/(x**3 * W**2 * B**2)
    D = (x+1)**4 * (B + 2*x**2)**2/(16*x**3 * V**3)
    L2 = (s + s/b0)**2/(s + 2*s/b0)
    same(G, (V/B)**4 * s**4 * x * V / w0)
    same(D, G * (1 + tau)**4 / (16*L2**2))
    J = V**3 * (x+1)**2 * (B + 2*x**2) / (x**3 * W * B)
    same(J**2, 16 * D * G)
    f = X**3 - G * (X+1)
    g = (2*X+1)**2 - J * (X+1)
    n = Poly(-cancel(resultant(f, g, X)).as_numer_denom()[0], x)
    if n.LC() < 0:
        n = -n
    assert n.degree() == 38 and n.LC() == 2 and n.TC() == 2
    assert n.count_roots(Rational(3, 2), 7) == 0
    assert n.count_roots(7, 13) == 1
    a, c = cancel(D).as_numer_denom()
    q0 = Poly(resultant(n.as_expr(), a - q*c, x), q).primitive()[1]
    if q0.LC() < 0:
        q0 = -q0
    assert q0.degree() == 38 and q0.LC() == 2**124 and q0.TC() == (53*107)**4
    print("Interpolation, trace and both block equations verified")
    print("Sturm root counts on (3/2,7) and (7,13): 0 and 1")
    for p in [157, 5]:
        poly = Poly(q0.as_expr().subs(q, q**6), q, modulus=p)
        ds = sorted(r.degree() for r, m in poly.factor_list()[1] for _ in range(m))
        print(p, ds)
        assert ds == ([114, 114] if p == 157 else [1,1,2,2,6,6,18,18,18,156])
    return n, q0


if __name__ == "__main__":
    main()
