"""A finite check for the band limit estimate. Standard library, Python 3.10+."""
from fractions import Fraction as F
from pathlib import Path
from math import factorial
from height import ceil9, integral

unit = 10**15

def exponential(t):
    if not 0 < t < 6:
        raise ValueError("outside the range of the remainder")
    low = sum(t**k/factorial(k) for k in range(42))
    high = low + 2*t**42/factorial(42)
    return low, high

def floor_power(x, r):
    """Largest n on the unit grid with (n/unit)^den <= x^num."""
    a, b = r.numerator, r.denominator
    if x <= 0 or r <= 0:
        raise ValueError("positive inputs required")
    c = x.numerator**a * unit**b
    d = x.denominator**a
    lo, hi = 0, unit
    while hi**b*d <= c:
        hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**b*d <= c:
            lo = mid
        else:
            hi = mid
    return F(lo, unit)

def lower_target(l, h):
    # Lower t uses a lower bound for pi. The analytic proof gives
    # monotonicity in t and p at a fixed prefactor on each row.
    t = F(4,5)*F(314159,100000)
    b = 1+min((2-h)/10,(l-1)/5)
    x = 1-1/exponential(l*t)[0]
    a = floor_power(2*t,4/l-2)
    s = (l-1)*b*b*a/exponential(2*t)[1]
    return x*floor_power(1+s,l/2)

def extra():
    # Each tuple gives the trial's displaced positive zeros.
    return [
      ('1.10',('1.367','2.383','3.398','4.399','5.406','6.414'),True),
      ('1.16',('1.355','2.38','3.39'),True),
      ('1.24',('1.29','2.32','3.34'),True),
      ('1.35',('1.23','2.25','3.26'),True),
      ('1.40',('1.21','2.23','3.24'),True),
      ('1.50',('1.14','2.15','3.16','4.17'),False)]

def verify():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    table = Path(__file__).with_name('height.txt').read_text(encoding='ascii')
    costs = {F(row.split()[1]): int(row.split()[3]) for row in table.splitlines()}
    if sorted(costs) != list(map(F,('1.30','1.60','1.80','1.93','1.963'))):
        raise ValueError("Unexpected reference endpoints")
    for p, roots, cosine in extra():
        h = F(p)
        costs[h] = ceil9(h * integral(h,roots,cosine))
    l = F('1.06')
    for h, cost in sorted(costs.items()):
        target = lower_target(l,h)*10**9//1
        if target <= cost:
            raise ArithmeticError((l,h,cost,target))
        print(l,h,cost,target,target-cost,flush=True)
        l = h

if __name__=='__main__':
    verify()
