"""Independent integer tests for the shape threshold and derivative comparison."""
from fractions import Fraction as Q
from math import comb, factorial
from itertools import product
from decimal import Decimal as D, getcontext

scale = 10**30

def log_low(a,b):
    # All arguments are at least one. Use log(v) = 2 atanh((v-1)/(v+1)).
    assert a >= b > 0
    j = 0
    while a>2*b:
        b *= 2
        j += 1
    num,den = a-b,a+b
    def term(n,d):
        t = n*scale//d
        s = 0
        for i in range(1,70,2):
            s += 2*t//i
            t = t*n*n//(d*d)
        return s
    return term(num,den) + j*term(1,3)

def shape(p,l):
    # p and l are the right and left endpoints in hundredths.
    # Bound psi(p+64) with the integral remainder from the median calculation.
    a = p+6400
    x = 2*l+125
    low = log_low(2*a,x) - (50*scale+a-1)//a - (10000*scale+12*a*a-1)//(12*a*a)
    low -= sum((100*scale+p+100*j-1)//(p+100*j) for j in range(2,64))
    lower = upper = scale
    total = 0
    for k in range(1,301):
        denom = 2*(p+100*k)
        lower = lower*x//denom
        upper = (upper*x+denom-1)//denom
        sign = k*low-scale
        total += (lower if sign>=0 else upper)*sign//scale
        low += 100*scale//(p+100*(k+1))
    # The omitted terms are positive from psi(p+k+1)>log(p+k+1/2).
    assert 2*(p+30100+50) > 2*x
    return total - scale//2

def shape_test():
    pts = list(range(101))+list(range(105,10001,5))
    vals = [shape(p,l) for l,p in zip(pts,pts[1:])]
    assert len(vals)==2080 and min(vals)>scale//10000
    print("Shape intervals",len(vals),"minimum lower bound in billionths",min(vals)//10**21)

def mul(a,b):
    result = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            result[i+j] += x*y
    return result

def add(*arrays):
    r = [0]*max(map(len,arrays))
    for a in arrays:
        for j,x in enumerate(a): r[j] += x
    return r

def evaluate(r,h,l):
    # Direct multiplication in t, already divided by C^2.
    g = r*h
    P = [h*h-g*g/4,-2*h*g,5*g*g/4]
    N = [-2*h-g,2*g,2*h,-4*g]
    M = [0,0,1,0,-1]
    H = [1,0,-l]
    G = [Q(1),-l*g]
    E = 4*(1-l)*(1-l*h)-l*l*g
    J = add(mul([-l*g*g],H),mul([0,2*l*g],G),mul([-1],mul(G,G)))
    f = add(mul(P,mul(H,H)),mul(N,mul(G,H)),mul(M,J))
    d = [sum(f[j]*comb(6-j,i-j) for j in range(i+1)) for i in range(7)]
    last = (1-l)*(h-g)**2 + 3*(l*g*g-g)
    assert d[6]==(1-l)*last
    assert d[0]==(h+g/2)*(h-g/2-2)
    assert d[1]==6*d[0]+2*g*(1+l*(h+g/2)-h)
    return d[2:6]+[last,E]

def transform(block,step,op):
    out = [[] for _ in range(27)]
    for a in range(27):
        if a//step%3: continue
        for line in zip(block[a],block[a+step],block[a+2*step]):
            for i,v in enumerate(op(*line)): out[a+i*step].append(v)
    return out

def polynomial_test():
    grid = [evaluate(Q(5*i,4),Q(j),Q(k,2)) for i,j,k in product(range(3), repeat=3)]
    for step in (1,3,9):
        grid = transform(grid,step,lambda a,b,c:(2*a,4*b-a-c,2*c))
    assert all((x*4096).denominator==1 for row in grid for x in row)
    grid = [[int(x*4096) for x in row] for row in grid]
    todo = [(0,grid)]
    excluded = accepted = deepest = 0
    while todo:
        depth,block = todo.pop()
        deepest = max(deepest,depth)
        cols = list(zip(*block))
        if max(cols[5])<0:
            excluded += 1
        elif all(max(cols[i])<=0 or min(cols[i+1])>0 for i in range(4)):
            accepted += 1
        else:
            assert depth<32
            step = (3,1,9)[depth%3]
            # Four equal subintervals. Evaluate the blossom at both endpoints.
            for j in range(4):
                def split(a,b,c):
                    def pair(s,t):
                        return a*(4-s)*(4-t)+b*(s*(4-t)+t*(4-s))+c*s*t
                    return pair(j,j),pair(j,j+1),pair(j+1,j+1)
                todo.append((depth+1,transform(block,step,split)))
    print("Four-way split. Excluded",excluded,"accepted",accepted,"maximum depth",deepest)

def probability_test():
    # Decimal diagnostic only. Integrate the gamma density from zero.
    getcontext().prec = 58
    pi = D("3.141592653589793238462643383279502884197169399375105820975")
    gam = [D(1),pi.sqrt()/2]
    for k in range(2,201):
        gam.append(gam[k-2]*k/2)
    def score(k,x):
        p = D(k)/2
        t = x**(k//2)*(-x).exp()/gam[k]
        if k%2: t *= x.sqrt()
        v = s = D(1)
        j = 0
        while v>s*D("1e-49"):
            j += 1
            v *= x/(p+j)
            s += v
        return 1-t*s,p.sqrt()*t
    assert score(1,D(".9"))[0]>D(".175")
    low = D(1)
    for i in range(48):
        b = D(32+i)/80
        c = b+D(1)/80
        u = score(1,b+D(".5"))[0]
        for k in range(2,200):
            q = D(k)/2
            w = c/2+(c*(q-D(".5"))+c*c/4).sqrt()
            low = min(low,score(k,q+w)[0]-u)
        left = (c.sqrt()+c/20)**2/2
        low = min(low,(score(1,left)[0]-score(1,D("3.92"))[0])*3/8-u)
    assert low>D(".002")
    print("Tail diagnostics",48*199,"minimum in billionths",int(low*10**9))
    def upper(k,m):
        a,b = D(0),D(24)
        for _ in range(110):
            t = (a+b)/2
            if score(k,t)[0]>m:a=t
            else:b=t
        return score(k,(a+b)/2)[1]
    for k,lo in enumerate((17498466,23227445,26707109,29113082,30903445,
                          32302113,33433488,34372942,35169139,35855079),1):
        for j in (0,1):
            m = D(lo+j)/10**8
            assert (upper(k,m)-upper(k+1,m))*(1-2*j)>0
    print("Ten switch brackets, both endpoints, checked by decimal bisection.")

if __name__=="__main__":
    shape_test()
    polynomial_test()
    probability_test()
