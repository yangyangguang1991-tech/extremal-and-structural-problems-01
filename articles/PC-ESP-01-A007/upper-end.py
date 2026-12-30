"""Rational arithmetic for A007 and the four clipped real-axis estimates."""
from fractions import Fraction as F
from math import factorial
one=F(1)
def check(p):
    if not p:
        raise ArithmeticError('Inequality failed')
def elo(x,n=32):
    return sum(x**j/factorial(j) for j in range(n+1))
def ehi(x):
    return elo(x)+x**33/factorial(33)/(1-x/34)
for limit,derivative,center,integral,tail,cap in [
    ('.01','11.1','0','.88','.02','.96'),('.015','12','.42','.874','.02','.856'),
    ('.02','12.3','.42','.926','.021','.888'),('.026','13','.42','.992','.022','.927')]:
    e,L,c,U,T,M=map(F,(limit,derivative,center,integral,tail,cap))
    p=2-e
    rho=one/2-e/p
    check(10*ehi(10*e)<L)
    check(F('3.2')/p**2/elo(10*p*rho)*(2/rho**2+2*e/p/rho**3)<T**2)
    coef={F('.01'):1,F('.015'):F('1.014'),F('.02'):F('1.02'),F('.026'):F('1.025')}[e]
    check(U-2*c*F('.422')+c*c*coef<(M-T)**2)
    constant=ehi(c*e)
    goal={F('.01'):F('.97'),F('.015'):F('.88'),F('.02'):F('.925'),F('.026'):F(1)}[e]
    check((constant*M)**2<goal**2*(1-(constant*L*e)**2))
    print('Clipped estimate at',p,'norm coefficient below',goal)
pi=F('3.14160')
r=F('.45')
check(elo(F('.8'))*r>1)
check(F(29,11)*pi**2/12<F('1.4726')**2 and r**2/(2*(1-r**2))<F('.3564')**2)
check(F('1.83')**2<F('3.36') and ehi(F('2.90')/99)<F('1.031'))
loss=(F('.88')+F('1.031')*F('3.36'))/198
check(loss<F('.021941'))
check(F(1,1)/(F('3.14')*F('.8')*elo(one,8)**2)<F('.0545'))
m2=((1+r*r)*pi**2/12+2*r*F('.0545'))/(1-r*r)
check(m2<F('1.142')**2)
check(F('1.142')+F('.3564')<F('1.5'))
near=(F('.88')+F('1.031')*F('1.5')**2)/198
for k,right,cap in [('1.6','.5','.02237'),('2','.7','.0306'),('2.8','1','.0457')]:
    loss=near if k!='2.8' else (F('.88')+F('1.031')*F('3.36'))/198
    h=F(k)
    num=F('.075')*(h+h*h/2)-(h**3/6+h**4/24)/120
    d=F('.075')-num/(elo(h,12)-1)
    check(num>0 and d>F(cap)>loss+F('.02')*F(right)**2)
    print('Height threshold',h/4,'surplus, billionths',int((d-loss-F('.02')*F(right)**2)*10**9))
check(F('.88')*F('.76')+2*F('.45')*F('.75')+F('1.006')*F('2.7')+F('.03')*F('.70')<F('4.10'))
check((F('1.006')*F('1.001')*F('.82'))**4*F('.8')**3<F('.70')**4)
check(F('6.5')*F('.97')**2<F('2.5')**2)
check((F('.139375')-F('4.55')/99-F('.0241'))**2>F('.70')**2*F('.97')/99)
check(F('.023')/F('1.12')>F('.02'))
print('Both height regimes passed.')
