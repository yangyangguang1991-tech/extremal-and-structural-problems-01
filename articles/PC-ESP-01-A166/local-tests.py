from math import factorial
count=0
for r in range(3,82):
    for t in range(1,r-1):
        assert factorial(r)>=4**t
        for u in range(1,t+1):
            sigma=int(u>=2)
            j=u-sigma
            for m in range(j,2*u-sigma+1):
                assert m<=2*j+1 and m-j<=u
                assert m-r<=j-2
                assert 2**m<=factorial(r)
                assert m<=(2*t-1 if t>1 else 2)
                count+=1
print('tested dimension and rank cases',count)
