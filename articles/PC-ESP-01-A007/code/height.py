"""Exact arithmetic for the oscillatory estimate and all height ranges."""
from fractions import Fraction as Q
from math import factorial
import json

def require(test, claim):
    if not test:
        raise ArithmeticError(claim)

def positive(x, n):
    return sum(x**j/factorial(j) for j in range(n+1))

def verify():
    pi_low, pi_high = Q('3.14'), Q(22, 7)
    require(3*Q('1.4')**2 < pi_low**2, 'initial cosine integral')
    require(1/(2*pi_low*Q('.4')*positive(Q(1), 5)**2) < Q('.055'), 'variation')
    r = Q('.45')
    require(r*positive(Q('.8'), 9) > 1, 'height ratio')
    moment = ((1+r*r)*pi_high**2/12 + 2*r*Q('.055'))/(1-r*r)
    require(moment < Q('1.304') < Q('1.142')**2, 'first moment bound')
    require(r*r/(2*(1-r*r)) < Q('.357')**2, 'second term')
    require(Q('1.142')+Q('.357') < Q('1.5'), 'sum of norms')
    tilt = Q('1.031')
    a = (Q('.88')+tilt*Q('2.25'))/198
    b = (Q('.88')+tilt*Q('3.36'))/198
    require(a < Q('.0162') and b < Q('.021941'), 'Taylor remainder')
    coefficient = Q(1, 50)
    margins = []
    for h, d, u, budget in [('1.6','.02237','.5','.0162'),
                            ('2','.0306','.7','.0162'),
                            ('2.8','.0457','1','.021941')]:
        h, d, u, budget = map(Q, (h, d, u, budget))
        numerator = Q(3,40)*(h+h*h/2)-(h**3/6+h**4/24)/120
        den = positive(h,12)-1
        require(numerator>0 and Q(3,40)-numerator/den>d, 'height integral')
        margin = d-budget-coefficient*u*u
        require(margin>0, 'scaled deficit')
        margins.append(str(margin))
    require(Q('.023')/Q('1.12')>coefficient, 'small-height conversion')
    return dict(intervals=len(margins), constant=str(coefficient),
                surplus_lower_bounds=margins)

if __name__ == '__main__':
    print(json.dumps(verify(), indent=2))
