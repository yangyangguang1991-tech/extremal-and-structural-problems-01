from itertools import product
def k(n):
    if n<=1:return 0
    j=(n-1).bit_length()-1
    return (n-1)-(n-1).bit_count()+j-int(j>=2 and n<=5*(1<<(j-2)))
s={0:0,2:0}
for n in range(4,2002,2):
    def bound(c):
        b=n-c
        h=max(c+s[c],3*(b//2)+k(b//2))
        return h+int(c==2 and h==3)
    s[n]=min(bound(c) for c in range(0,n,2))
    assert s[n]==k(n)+1+int((n//(n&-n)) in (1,5))
print('tested 999 even sizes',list(s.values())[2:11])
# Check the Hermite conditions by multiplying the quadratic by w^2.
ct=0
for a,b,c,d in product(range(1,32,4),range(2,32,4),range(4,32,8),range(0,32,8)):
    for e in [0,16]:
        coeff=(a,b,c,d,e)
        choices=[]
        for r in [0,2]:
            x=-1-2*r
            z=r+x
            y=pow(x,-1,32)
            val=sum(t*z**i for i,t in enumerate(coeff))
            der=sum(i*t*z**(i-1) for i,t in enumerate(coeff) if i)
            L=(2*x-der*y*y+2*val*y**3)%32
            K=(x*x+3*val*y*y-der*y)%32
            assert L%4==2
            assert (x**4-L*x**3+K*x*x-val)%32==0
            assert (4*x**3-3*L*x*x+2*K*x-der)%32==0
            if K%8==0:
                choices.append(r)
                assert {u%2 for u in range(8) if (u*u-(L//2)*u+K//4)%8==0}=={0,1}
        assert len(choices)==1
        ct+=1
print('all admissible target series modulo 32',ct)
