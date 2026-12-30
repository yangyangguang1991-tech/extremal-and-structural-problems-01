from fractions import Fraction as F
# Update integer count masses by convolution at the four parameter values.
W=(2,4,8,1)
D=(3,5,9,1)
rows=[[1] for j in range(4)]
previous=F(0)
for n in range(1,1025):
    for j,(a,b) in enumerate(zip(W,D)):
        row=rows[j]
        rows[j]=[(b-a)*x+a*y for x,y in zip(row+[0],[0]+row)]
    if n&(n-1):continue
    common=45**n
    coef=[s*(45//b)**n for s,b in zip((1,-1,-1,1),D)]
    vals=[sum(x*y for x,y in zip(c,coef)) for c in zip(*rows)]
    assert sum(vals)==0
    v=F(sum(max(x,0) for x in vals),4*common)
    assert previous<=v<=F(1,2)
    previous=v
    print(n,"%.10f"%float(v))
assert round(10**10*v)==4999997224
