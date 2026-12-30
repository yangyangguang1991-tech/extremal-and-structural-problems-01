"""Rational checks for the continuous comparison, tilt and local estimates of A023.
This file is independent of the repository implementation. All inputs are
literal numbers from the displayed inequalities or bounds proved in the text.
"""
from fractions import Fraction as Q
from math import factorial

def need(ok,name):
    if not ok:
        raise ArithmeticError(name)
def exp_lo(x,n=24):
    need(x>=0,'exp range')
    return sum(x**j/factorial(j) for j in range(n+1))
def floorpower(x,t):
    # x,t are positive rationals. Compute adjacent multiples of 10^(-16).
    A=10**16
    r,s=t.numerator,t.denominator
    L,H=0,3*A
    value=A**s*x**r
    need(H**s>value,'root cap')
    while H-L>1:
        m=(L+H)//2
        if m**s<=value:L=m
        else:H=m
    return Q(L,A),Q(H,A)
one=Q(1)
pi=Q('3.14160')
pi0=Q('3.14159')
# Radius split and entropy. The end of the short branch uses h<=.08.
u,v,s=map(Q,['.34','.88','1.08'])
need(1+(Q('1.07')/Q('2.63'))**2<s*s,'height cap')
need(2/(1-u*u)<Q('2.3') and 4*Q('2.3')**3/(27*Q('.49')**2)<8,'short branch')
need(min(t*(1-t*t/s**2) for t in (u,v))>2*(1-1/s**2),'middle branch')
need(1-v*v/s**2<Q('.34') and Q('1.32')**2+Q('.61')/v**2<Q('2.54'),'long branch')
need(Q('2.64')**2*Q('1.14191')<8 and Q('1.73')*Q('.46')/(8*Q('1.05'))>Q('.08'),'density')
need((1+7*Q('2.64')/4-2/s)/(2*Q('.92'))<Q('2.05'),'Taylor cost')
need(exp_lo(Q('.295'))>1+Q('4.28')*Q('.08'),'log remainder')
need(exp_lo(Q('.077'))>Q('1.08') and exp_lo(Q('2.526'))>Q('12.5'),'outer logs')
need(Q('.335')+2/pi0*(s*Q('.077')+Q('.08')*Q('2.526'))<Q('.53'),'outer mean')
A=Q(1,6)-Q('.11237')
need(A-Q('1.07')**2/180-Q('2.58')*Q('.08')/(Q('2.63')**2*Q('2.08'))>Q(1,30),'profile comparison')
need(Q('1.0075')/(1-1/exp_lo(Q('2.14')))<Q('1.1419'),'Hardy tail')
need(2*pi0/Q('1.14191')>Q('5.5') and 2*pi*Q('1.0075')/Q('1.1419')<Q('5.55'),'mass normalization')
# Integrate a squared polynomial exactly in the monomial basis.
coef=[one,-Q('.390'),Q('.008'),-Q('.037')]
inside=sum(x*y/(1+2*i+2*j) for i,x in enumerate(coef) for j,y in enumerate(coef))/Q('1.047')
need(inside>Q('.731'),'mass polynomial')
need(Q('2.32')/6-Q('2.34')**2/120>one/3,'sine truncation')
need((Q('2.32')/3-Q('.603'))/20>Q('.008'),'fourth coefficient')
# 2*atanh(1/3) is log(2).
logtwo=sum(Q(2,(2*i+1)*3**(2*i+1))for i in range(7))
need(2*Q('.603')/3*(1-logtwo-one/6-one/20)<Q('.037'),'polynomial tail')
p=Q(2,9)
tau=Q('.18')
m=(1+1/tau)*pi**2*p**2/8
need(m<Q('.4'),'logarithm range')
tilt=Q('.269')*tau*(sum(m**j/(j*(2*j+1)) for j in range(1,9))+m**9/(171*(1-m)))/p**2
need(tilt<Q('.1502'),'tilt')
# The optional two-moment estimate uses a rational upper bound on the square root.
V,W,eta=map(Q,['.24675','.3654','.802'])
need(1-pi**2/50>eta and Q('.30')*pi**2/12<V and Q('.30')*pi**4/80<W,'two moments')
need(floorpower(V*W,Q(1,2))[1]/(10*eta)+V/2+3*W/(100*eta)<Q('.175'),'square term')
def height(t):
    return A*t**2-(one/180+Q('2.58')/(4*Q('2.63')**4))*t**4
for a,b in [('1/8','.28'),('1/6','.32'),('2/9','.38')]:
    need(Q('.1502')*Q(a)**2<height(Q(b)),'cutoff')
need(height(Q('1.07'))>Q('.03'),'endpoint')
print('Profile, entropy, mass, analytic moments and height cutoffs passed.')
# Upper exponential bound from the first omitted term and its ratio.
def exp_hi(x,n=25):
    return exp_lo(x,n)+x**(n+1)/factorial(n+1)/(1-x/(n+2))
need(exp_hi(pi+Q('.578')-2)*Q('.178')<1,'division constant')
need(exp_hi(4*Q('.822')/Q('5.45'))/2<Q('.92'),'first division bound')
H,M,k=map(Q,['.28','.92','.04'])
e=M*M*H*H
need(1/M-H>Q('.8') and e<Q('.067'),'first disk')
need(M*M*H*(1+Q('.35')**2)*(1+e/(1-2*e))<Q('.30'),'first odd part')
need(2*(Q('.8')+H)/(Q('.8')-H)<5,'initial slope')
need(2*H*M*k<Q('.021') and H**2*M<Q('.073'),'initial slope coefficients')
z=Q(5)
for m,t in [('7.01','.534'),('.381','.049'),('.305','.044')]:
    U=(one/4+z*z/4+(Q('.6')+3*M*M*H-Q('.49'))*k)/(1-e)
    need(U<Q(m) and Q('.021')+Q('.073')*Q(m)<Q(t),'first updates')
    z=Q(t)
L=one/4+z*z/4+(3*M*M*H-Q('.49'))*k+Q('.067')*Q('.305')/2
need(L<Q('.270') and Q('.135')+M*M/8*(one/9+Q('.067')/Q('.866'))<Q('.156')<Q('.166')<one/6-H*H/180,'first rectangle')
print('First local rectangle passed.')
rows=[
'1/8 1/6 .32 .847 .30 .28 .32 .056 .274 .011 1.067 .492 .559 .19 .29 .045 .264',
'1/6 1/5 .38 .828 .356 .336 .36 .087 .295 .021 1.0543 .485 .553 .230 .321 .068 .276',
'1/5 2/9 .38 .814 .34 .32 .352 .086 .289 .021 1.0543 .47 .553 .221 .312 .068 .274']
a=Q('.55')
for row in rows:
    l,P,H,M,h0,h,m1,v1,L1,delta,mass,A0,b,h2,m2,v2,L2=map(Q,row.split())
    D=4/Q('5.5')*(1/(1+l)-Q('.178')*(1+l/2))
    need((1/(2*M))**l.numerator<(1-l*D)**l.denominator,'M bound')
    e=M*M*H*H
    def angle(w,R2):
        need(H*H<R2 and 2*w*H**2<1,'angle domain')
        return w*H*(1+H*H/R2)*(1+w*H*H/(1-2*w*H*H))
    R2=(M**(-2)-H*H)/(1+2*H*h0)
    need(angle(M*M,(1/M-H)**2)<h0 and R2>1 and angle(M*M,R2)<h,'refined angle')
    k=P*h
    C=3*M*M*H-one/2+k/4
    need(C>0,'slope sign')
    z=2*(1+H)/(1-H)
    for j in range(5):
        U=(one/4+z*z/4+(2*h+C)*k)/(1-e)
        z=2*H*M*k+H**2*M*U
    need(U<m1 and z<v1 and one/4+v1*v1/4+C*k+e*m1/2<L1,'slope updates')
    need((one/6-H**2/180-L1/2-P*M**2*(1+e/(1-2*e)))*H**2>-delta,'origin')
    need(2*a*(1-delta-m1*a*a/2*(one/3+a*a/(10*(1-a*a))))>mass,'interior integral')
    D0=1-mass/Q('5.55')
    need(exp_lo(Q('.21'))>1/M and floorpower(1/M,P)[1]<Q('1.05'),'first curvature')
    need(exp_hi(Q('.8'))*A0*D0<1 and Q('.8')**2*D0/4>Q('.21')**2*Q('1.05'),'second curvature')
    margins=[]
    for t in (l,P):
        first=floorpower(1/M,t)[0]
        second=Q('.2')*floorpower(a,t)[1]/(1+t)
        third=D0*floorpower(1/(A0*D0),t/2)[1]
        margins.append(first-second-third)
    need(min(margins)>Q('.00025'),'Holder endpoints')
    need(angle(A0,one)<h2 and pi0*(1-delta)/Q('5.55')>b>one/2,'new angle and slope')
    k=P*h2
    C=3*M*M*H-b
    need(C>0 and (b*(1-b)+v1*v1/4+(2*h2+C)*k)/(1-e)<m2,'final curvature')
    need(2*H*M*k+H**2*M*m2<v2 and b*(1-b)+v2*v2/4+C*k+e*m2/2<L2,'final slope')
    upper=L2/2+P*A0*(P/(1+P)+A0*H**2/(1-2*A0*H**2))
    need(upper<Q('.165')<one/6-H*H/180,'last comparison')
    print(l,P,'Holder slack in millionths, rounded down',int(min(margins)*10**6),
          'final slack against 0.165 in millionths, rounded down',int((Q('.165')-upper)*10**6))
