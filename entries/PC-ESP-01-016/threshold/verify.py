"""Exact scalar inequalities for the high-degree first-deviation estimate."""
from fractions import Fraction as F

def test(name, *bounds):
    for i, ok in enumerate(bounds, 1):
        if not ok:
            raise ArithmeticError((name, i))
    print(name, len(bounds), 'comparisons passed')

def exponential(x):
    """Upper bound e^x by a rational enclosure and repeated squaring."""
    x = F(x)
    y = abs(x)
    power = 1
    while y > F(1, 2):
        y /= 2
        power *= 2
    term = total = F(1)
    for j in range(1, 17):
        term *= y/j
        total += term
    upper = total+2*term*y/17
    return (upper if x >= 0 else 1/total)**power

def root_bound(upper, radicand):
    return upper >= 0 and upper*upper >= radicand >= 0

N = 10**22
R = 10**11
m = N-1
K = 510000
e0 = F(12, 10**11)
d = F(2, 10**6)
a = F(1, 500)
h = F(1, 600)
PI = F(22, 7)
q = F('1.254')
gauss = 2*(1-F(1, 6)+F(1, 40))+2*exponential(-F(1, 2))-1-F(5, 4)
# The elementary bounds 25/8 < pi < 22/7 suffice.
test("geometry",
     R*R == N, 651*32 < R, exponential(F(1)) < 3,
     exponential(F(104, 1000)**2+1+F(208, 1000)) < 4,
     F(9, 10)*m < F(91, 100)*(m-1),
     F(9, 100)*(m-1) > F(8, 100)*m,
     F(3, R)+2*d*N/(F('0.08')**2*m) < F('0.001'),
     3*exponential(-9) < F('0.001'))
test("products",
     e0**2*m > 121,
     (640**2-100)*100 > 72*640**2,
     (640**2-200)*100 > 44*640**2,
     51*exponential(-99) < F(1, 10**20),
     a*a*F('0.6')*m > d*N,
     F('0.3')-a*a > F('0.25'),
     12 > F('1.4')*8*(1+12*a),
     (13/F('1.4')+1/F('1.4')**2)*exponential(1-12*F('1.4')) < F('0.00001'))
test("local",
     gauss < F('0.70'), root_bound(q, PI/2),
     root_bound(F('1.0102'), F(100, 98)),
     q*F('0.0102')+F(2, 98) < F('0.034'),
     F('0.70')+F('0.034')+F('0.025')/F('0.98') < F('0.77'),
     a+F(1, 6400) < F('0.003'),
     12*a/(1-12*a) < F('0.025'),
     12*a/(3*(1-12*a)) < F('0.009'),
     F('0.77')+F('0.00001')+F(3,R) < F('0.78'))
test("segments",
     640*e0 < F(8,10**8),
     e0*640**3/(3*(1-640*e0)) < F('0.011'),
     640*e0/(1-640*e0) < F(1,10**7),
     F('0.98')*(1+640*e0) < 1, 3*exponential(24) < R,
     F('0.7000001')*exponential(F('.011')) < F('.71'),
     24*F('.49')**2-2*F('.011') > F('5.7'), F('.49')/8>F('.06'),
     2*exponential(-F('5.7'))/F('.06') < F('.12'),
     1-(1+640*e0)/2 > F('.499'),
     F(8,5)*(24-F('.011'))*F('.49')**2 > 9,
     exponential(F('.011')-9*F('.249'))/F('.498') < F('.23'),
     F('.71')+F('.23')+F(3,R) < F('.95'),
     6*640*e0 < F('.05'),
     exponential(e0*100**3/(3*(1-100*e0))) < F('1.002'),
     100*e0/(1-100*e0)<F(1,10**6),
     F(1,640)+e0 < h, 1-2*h*100 >= F(2,3),
     root_bound(F('0.185'),20*h), F(11,R)+F('0.185') < F('0.19'),
     F('1.003')*F(3,20)**2 < F('0.023'),
     F('1.002')*F('0.700001') < F('0.71'))
test("endpoint",
     F(640**2,20) > 22,
     10*11**2 < 1500, 10*F('1.01')**2 < 11,
     11*exponential(1-F(65,11)) < F('0.09'),
     65*N*F('1.01')**2/(640*m) < F('0.104'),
     65*5*N*F('1.01')**2/(640*m) < F('0.52'),
     F('0.023')+F('0.52')+F('0.09')+F(3,R)+F(1,10**20) < F('0.65'),
     1500*exponential(1-F(10**5,1500)) < F(1, 10**20),
     F('102.01')*N < 104*m, 10**5*5*104*1000 < R,
     exponential(-F('0.04')) < F('0.97'),
     1-F('0.97')**2 < F('0.06'),
     F('0.7')*exponential(F('0.34')) < 1,
     F('1.4')*exponential(-F('0.36')) < 1,
     F('2.8')**2 < 9*F('0.97')**2,
     9*F('0.06')+4*F('0.04')/N < F('0.55'),
     F('0.55')*m*m < F('0.8')**2*(m-2)**2,
     F('0.55')**10 * 9 + F(100,m) < F(1,4),
     25*m*m*F('1.4')**2 < 100*(m-2)**2)
W = 2*10**8
delta = F(K*W,N)
g = F(51,10**10)
test("linear",
     K*(d*N-W)>m, K+2+F(N,W)<=g*N,
     exponential(K*delta+2*(K+3)*g)<F('1.02'),
     F('1.02')*(2*K+1)*(g+F(1,N)+F(K+2,2*N))<F('.0054'),
     F('1.02')*K*delta<F('.0054'),
     F(5,6)-F('.8')>F(1,64),
     exponential(-1) < F(3,8),
     2*F(3,8)/3 <= F(1,4), F('.35')/16 > F(1,64),
     F('.8')**2 > 5*F('.35')**2, F(4,6)<F(5,6)**2,
     F(3,2)*F(3,8)<F(5,6)**2,
     1-F(7,8)*F(5,6) == F(13,48),
     F('.7')*PI/4 <= F('.55'), 1-F('.55')**2/6>F('.94'),
     F(13,48)*(F('.94')*F(7,15))**2/(8*F('.35'))>F(1,64),
     d*N>10, exponential(-9)<F('.001'),
     F(1,64)-F('.0054')>F('.0064'))
