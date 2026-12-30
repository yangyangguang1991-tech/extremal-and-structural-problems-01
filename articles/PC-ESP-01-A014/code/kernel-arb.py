"""Complex ball replay of the rational dual kernels.
Run with assertions enabled, CPython 3.11 and python-flint 0.9.0.
"""
from pathlib import Path
import json
import flint
from flint import arb as R, acb as C, ctx

if not __debug__ or flint.__version__ != "0.9.0":
    raise RuntimeError("Check the package version and enable assertions.")
ctx.prec = 96
data = json.loads(Path(__file__).with_name("149B-kernels.json").read_text("ascii"))
cs = data["cs"]
assert data["den"] == 16 and cs == [1, 3, 8, 25, 80, 300, 1500, 9000]
million = 10**6
def coefficients(row):
    assert len(row) == 7 and all(type(v) is int for v in row)
    return [R(v) / million for v in row + [million - sum(row)]]
def cache_nodes():
    # A separate subdivision, with half mesh in the first interval.
    start = 0
    for level, end in enumerate([8, 32, 128, 512, 2048, 8192]):
        den = 128 if not level else 64 >> level
        tab = []
        for i in range(start * den, end * den + 1):
            iu = C(0, R(i)/den)
            tab.append((iu, (-iu).exp(), [1/(c+iu) for c in cs]))
        yield start, R(1)/den, tab
        start = end
tables = list(cache_nodes())
U = 8192
def verify(a, b, Y, exponents):
    e = (-Y).exp()
    qs = [p/(p-1) for p in exponents]
    sums = [R(0), R(0)]
    for lo, step, table in tables:
        if lo:
            M = R(lo**2+2*lo+4)/lo**3
        else:
            M = R(1)/3
        for c, x, y in zip(cs, a, b):
            r = max(lo, c)
            M += (2*abs(x) + e*abs(y)*(r*r+2*r+2))/r**3
        correction = step*step*M/8
        for idx, (iu, omega, poles) in enumerate(table):
            w = e*omega
            kernel = C(1) if lo == idx == 0 and Y == 0 else (1-w)/(Y+iu)
            kernel += sum(x*p.conjugate() for x, p in zip(a, poles))
            kernel += w*sum(y*p for y, p in zip(b, poles))
            weight = step/2 if idx == 0 or idx+1 == len(table) else step
            top = abs(kernel)+correction
            for j, q in enumerate(qs):
                sums[j] += weight * top**q
    V = sum(abs(x)*(Y+c) + e*abs(y)*abs(c-Y) for c,x,y in zip(cs,a,b))/(U*U)
    for integral, p, q in zip(sums, exponents, qs):
        upper = (integral+U*V**q/(2*q-1))/R.pi()
        target = (1-(-p*Y).exp())/(2*Y) if Y != 0 else p/2
        assert upper**(1/q) < R(3997)/4000 * target**(1/p)
previous = 210
checked = 0
for g in data["gr"]:
    assert previous == g["p"] < g["q"] <= 420
    previous = g["q"]
    assert (len(g["rows"])-1)*g["p"] >= 4800
    exponents = [R(g[k])/100 for k in ["p","q"]]
    for i, row in enumerate(g["rows"]):
        verify(coefficients(row[:7]),coefficients(row[7:]),R(i)/16,exponents)
        checked += 2
    print(g["p"], g["q"], len(g["rows"]), flush=True)
assert previous == 420 and checked == 234
print("All 234 complex ball bounds passed at factor 3997/4000.")
