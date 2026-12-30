"""A separate check of the stationary test in real balls."""
from flint import arb as R,ctx
ctx.prec=160
def maximum(u,v):
    if u>v:return u
    if v>u:return v
    return (u+v+abs(u-v))/2

def check(a,b,j):
    l=R(a)/1000
    h=R(b)/1000
    x=R(j)/512
    y=R(j+1)/512
    e=y*y
    assert y<R(55)/100
    ceil=R(1)/3-x*x/45+2*e*e/945
    k=R(0)
    for turn in range(6):
        k=R(1)/3-e/45-((1-k*x)/2)**2
    D=1/(3-e/l)
    assert 0<k<D and D*y<1 and e*ceil<l
    V=e*D/l
    T=V
    for turn in range(5):
        z=maximum(V**2,e*((1+T+e*k/l)*ceil-k)/(2*l))
        if z<T:T=z
    c=R(3)/8
    r=2*c*T.sqrt()
    A=2*c*V/(1-r)
    assert 0<T<1 and 0<r<1 and 0<A<1
    J=T*(1-T/(3*(1+T+V)))
    assert 0<J<T
    for d in [k,D]:
        w=d*e/l
        t=(1-(-2*w/(1+T)).exp())/2
        odd=d*((t+l*t*t/(2*(1+h)))/(w*(1+h))-R(1)/2)
        B=(1+T+w)*ceil-d*(1-maximum(R(0),V-T/(1+V)))
        assert B>0
        angle=c*d/(1-r*r)
        G=c*d/(1+r*r/3+2*c*w)-c*c*B/(2*(1-r*r))-angle**2/(l*(2-A*A))
        assert G>0
        rhs=(ceil-d/(1+T+V))*J/4+d*T/(2*(1+T)**2)
        margin=odd+G*(1/(1+h)-R(78)/1000)-rhs+R(51)*x*x/10000
        n=int(float(margin)*10**9)-1
        assert n>0 and margin>R(n)/10**9
        yield n

if __name__=='__main__':
    for a,b,r in [(1060,1100,145),(1100,1150,130),(1150,1200,109)]:
        n=1+int(float(R.pi())*b*r*512/10**6)
        assert R(n)/512>R.pi()*b*r/10**6
        low,j=min((min(check(a,b,i)),i)for i in range(n))
        print(a,b,r,n,j,low)
