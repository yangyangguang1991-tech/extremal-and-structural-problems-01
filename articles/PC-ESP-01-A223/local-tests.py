from fractions import Fraction as Q
def e(x):
    v = y = Q(1)
    for k in range(1,41):
        y *= x/k
        v += y
    return v, v+y*x/41/(1-x/42)
assert e(Q(33,5))[0] > 601
assert Q(32,300)+Q(22,1000)<Q(129,1000)
assert Q(22,7)*Q(601,300)*Q(33,31)*e(Q(129,1000))[1] < Q(77,10)
assert e(18*Q(24,1000))[1]<Q(120,77)
assert (1-1/e(Q(1,2))[0])**2*Q(24,1000)>Q(2,33)**2
assert Q(11481785,10**7)*e(Q(300,299))[1]<Q(314,100)
assert Q(33,2)**2 < 300*Q(96,100)**2
print("Verified the constants for the radius 0.04/p through p=1/(300 r^2).")
