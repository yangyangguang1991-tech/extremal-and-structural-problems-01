"""Integer certificate for an upper bound on the flat-spectrum purity ratio."""
import json
def need(x):
    if not x:raise ArithmeticError("certificate failure")
def cubes(r):
    # Read the cutoff. The five counts describe how many vertices are tight.
    a,b,c,d,e=0,0,0,0,1
    for bit in bin(r-1)[2:]:
        if bit=="0":
            a,b,c,d,e=16*a,8*b,4*c,2*d,e
        else:
            a,b,c,d,e=16*a+8*b+4*c+2*d+e,8*b+8*c,4*c+12*d,2*d+14*e,e
    return a+b+c+d+e
p,q=172435161,100000000
pending=[(1,1,0)]
leaves=depth=plateau=0
while pending:
    scale,a,k=pending.pop()
    b=a+1
    need(scale<=a<b<=2*scale and k<=36)
    depth=max(depth,k)
    # Larger of scale/a and b/(2*scale)
    num,den=(scale,a) if 2*scale**2>=a*b else (b,2*scale)
    u,v=(2*num-den)**2,den**2
    if 2*u<=v:u,v=1,2
    if q*b**4*(v*v-u*(v-u))<=p*v*v*cubes(a):
        leaves+=1
        plateau+=int(2*u==v)
    else:
        pending.extend(((2*scale,2*a,k+1),(2*scale,2*a+1,k+1)))
need((leaves,depth,plateau)==(39283,29,39277))
r=179844069
L=1<<(r.bit_length()-1)
need(2*(2*L-r)**2<=r*r and 2*(r-L)**2<=L*L)
need(3*q*r**4>4*(p-1)*cubes(r))
need(3*q*r**4<=4*p*cubes(r))
print(json.dumps(dict(numerator=p,denominator=q,leaves=leaves,depth=depth,
                      plateau=plateau,obstruction_rank=r,obstruction_count=cubes(r)),sort_keys=True))
