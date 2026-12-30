"""Certified bound on the Gamma trial family. Python 3.11 and python-flint 0.9.0."""
from math import comb
from flint import arb, ctx
import sys
import flint
if flint.__version__ != "0.9.0":
    raise RuntimeError("Use python-flint 0.9.0 for the recorded run.")
if sys.argv[1:] not in ([], ["--refine"]):
    raise SystemExit("Usage: python gamma-bound.py [--refine]")
refine = bool(sys.argv[1:])

N = 156
M = 192
L = 16
K = 16
WORK = 136
HIGH = 640
if refine:
    N, M, L, K, WORK, HIGH = 176, 128, 20, 18, 180, 760

def require(ok, reason):
    if not ok:
        raise ArithmeticError(reason)

def chebyshev(count, sign):
    # Coefficients of T_k(sign * (2s-1)).
    a, b = [1], [-sign, 2*sign]
    yield a
    for k in range(1, count):
        yield b
        c = [0]*(len(b)+1)
        for i, x in enumerate(b):
            c[i] -= 2*sign*x
            c[i+1] += 4*sign*x
        for i, x in enumerate(a):
            c[i] -= x
        a, b = b, c

def node_table():
    # Tables at two precisions. Build the exponents at high precision.
    ctx.prec = HIGH
    ct = [(arb(j)/(2*N)).cos_pi() for j in range(4*N)]
    exps = [(3+ct[2*j+1])/2 for j in range(N)]
    polys = list(chebyshev(N, 1))
    grid = []
    ctx.prec = WORK
    cosines = [[+ct[((2*j+1)*k)%(4*N)] for k in range(N)] for j in range(N)]
    for j in range(N):
        s = (1+ct[2*j+1])/2
        u = s/2
        # Precompute the two families of Hurwitz zeta values.
        rows = [(t, [arb(k+2).zeta(M+1+t) for k in range(L+1)]) for t in (u, 1-u)]
        grid.append((s, u.sin_pi()/(s*arb.pi()), rows))
    return exps, polys, cosines, grid

def weights(p0, polys, cosines):
    ctx.prec = HIGH
    base = [1/(p0+i+1) for i in range(N)]
    moments = [sum((a*b for a,b in zip(t, base)), arb(0)) for t in polys]
    ctx.prec = WORK
    moments = [2*x for x in moments]
    moments[0] /= 2
    require(all(abs(x)<3 for x in moments), "weighted moments")
    w = [sum((a*b for a,b in zip(moments,c)), arb(0))/N for c in cosines]
    require(sum(map(abs,w))<2*N, "quadrature norm")
    return w

def series(p, r):
    # D(x) = x^2 (Gamma(x)/Gamma(x+r))^p.
    # P(1/x) approximates log D(x) by a telescoping difference.
    a = [arb(0)]
    for n in range(2, L+2):
        target = (-1)**(n+1)*(p*r**n-2)/n
        # P(u) - P(u/(1+u)), term of degree n.
        for i in range(1, n-1):
            target += (-1)**(n-i)*comb(n-1,i-1)*a[i]
        a.append(target/(n-1))
    require(sum(abs(c)/7**k for k,c in enumerate(a)) < 1, "log series bound")
    h = [arb(1)]
    for j in range(1,L+1):
        h.append(sum(i*a[i]*h[j-i] for i in range(1,j+1))/j)
    return h

def tail_bound():
    # On |u|=1/8 the log-difference residual is bounded by 4.
    # The omitted log and exponential terms cost at most B x^(-L-1)
    # for the normalized ratio and hence B x^(-L-3) for the summand.
    q = arb(8)/M
    a = 4*8**(L+2)/(1-q)*(arb(1)/M+arb(1)/(L+1))
    require(a/M**(L+1)<1, "log error")
    B = 9*a+3*8**(L+1)/(1-q)
    return B*(arb(1)/M+arb(1)/(L+2))/M**(L+2)

def sampled(p0, polys, cosines, grid, err):
    w = weights(p0, polys, cosines)
    p = p0 + arb(0)
    r = 2/p
    b = (1+r)/2
    gs = b.gamma()**2
    h = series(p,r)
    total = arb(0)
    for wi, (s, sinc, rows) in zip(w, grid):
        core = b*(gs*b/((b*(2-s)).gamma()*(1+b*s).gamma()))**p
        rest = arb(0)
        for u, zetas in rows:
            t = 1+u
            value = (t.gamma()/(t+r).gamma())**p
            for j in range(M):
                rest += value
                if j+1<M:
                    if refine:
                        value *= (p*(t.log()-(t+r).log())).exp()
                    else:
                        value *= (t/(t+r))**p
                    t += 1
            rest += sum(x*y for x,y in zip(h, zetas)) + arb(0,err)
        total += wi*(2*core+(gs*sinc)**p*rest)
    # Q(p)=(p/2)(1+(EulerGamma-1/2)(2-p)) A(p)-1.
    total += arb(0,arb(8)*10**20/2**N)
    return p/2*(1+(arb.const_euler()-arb(1)/2)*(2-p))*total-1

def finish(values, cosines):
    # Low Chebyshev modes are converted to the Bernstein basis after
    # subtracting the value and tangent at x=1 and dividing by (2-p)^2.
    alias = arb(4)*10**20/2**N
    coeff = [2*sum(v*c[k] for v,c in zip(values,cosines))/N+arb(0,alias)
             for k in range(N)]
    powers = [arb(0) for _ in range(K-1)]
    for k,row in enumerate(chebyshev(K+1,-1)):
        for j in range(2,k+1):
            powers[j-2] += coeff[k]*row[j]
    deg = K-2
    bernstein = [sum(powers[j]*comb(i,j)/comb(deg,j) for j in range(i+1))
                 for i in range(deg+1)]
    tail = 2*sum(k**4*abs(coeff[k]) for k in range(K+1,N))
    tail += arb(12)*10**20*N**4/2**N
    require(tail<arb(1)/10**9, "high modes")
    require(all(x<-arb(251)/100000 for x in bernstein), "Bernstein upper bound")
    require(all(x+tail<-arb(1)/400 for x in bernstein), "final bound")
    print("Nodes, start of series tail, series degree, cutoff:", N, M, L, K)
    print("All", K-1, "Bernstein coefficients below -251/100000.")
    print("Remainder after division below 1/1000000000 in absolute value.")
    print("Certified upper bound -1/400 for the divided residual.")

def main():
    exps,polys,cosines,grid = node_table()
    err = tail_bound()
    require(err<arb("1e-20"), "Gamma sum error")
    values = []
    for j,p in enumerate(exps):
        v = sampled(p,polys,cosines,grid,err)
        require(v.rad()<arb("1e-17"), "sample radius")
        values.append(v)
    finish(values,cosines)

if __name__=="__main__":
    main()
