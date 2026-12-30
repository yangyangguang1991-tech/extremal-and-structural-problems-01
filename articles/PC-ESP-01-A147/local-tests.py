from itertools import product,combinations_with_replacement as bags
def triple(a):
    x,y,z=a
    return -x*y*z,x*y+y*z+x*z,-x-y-z
out=set()
for a in bags(range(0,27,3),3):
    if len({v%9 for v in a})==1: continue
    for b in bags(range(1,27,3),3):
        if len({v%9 for v in b})==1:continue
        out.add(tuple((v-w)%27 for v,w in zip(triple(a),triple(b))))
hyp={(v,w,t)for v,w,t in product(range(1,27,3),range(0,27,3),range(0,27,9)) if (v-w)%9==4}
# The target is the inverse of an outside unit series.
# Its quadratic coefficient must be divisible by nine.
out={v for v in out if v[2]%9==0}
assert out==hyp
print('ordinary oriented cubic targets modulo 27',len(out))
cases=0
for sign in [-1,1]:
    for A,B,D in product(range(9),repeat=3):
        W0=4*sign+9*A
        def W(z):return W0+9*B*z+9*D*z*z
        opts=[]
        for t in range(3):
            x=sign+3*t
            if (W(-x)-2*W0+4*x**3)%27:continue
            opts.append(x)
            M=(-x+(W0-W(-x))*pow(2*x*x,-1,81))%81
            P=(-W0*pow(2*x,-1,81))%81
            assert (2*x*P+W0)%81==0
            assert (2*x*(x*x+x*M+P)+W(-x))%81==0
            assert (M-2*x)%3==0 and ((M-2*x)//3+x)%3==0
            assert (x*x-x*M+P)%27==0
            assert (P+x*M+3*x*x)%9==0
        assert len(opts)==1
        cases+=1
print('symmetric triple tests',cases)
