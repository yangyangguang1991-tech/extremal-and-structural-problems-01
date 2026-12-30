"""Finite tests for the trace construction and the reflected sequence."""

if not __debug__:
    raise RuntimeError('Enable assertions')

def check(row,m):
    count=[0]*m
    while row:
        for v in row:
            count[v]+=1
        row=[(a+b)%m for a,b in zip(row,row[1:])]
    assert len(set(count))==1
    return count[0]

for p,a in ((29,23),(53,15)):
    values={pow(k,4,p) for k in range(1,p)}
    assert {a,a+1} <= values
    print('Fourth powers',p,a,a+1)
for p in (13,37,73,97,157):
    def mul(x,y):
        a,b=x
        c,d=y
        return ((a*c-b*d)%p,(a*d+b*c-3*b*d)%p)
    group={(1,0)}
    todo=list(group)
    while todo:
        z=todo.pop()
        for y in [(0,1),(1,1)]:
            u=mul(z,y)
            if u not in group:
                todo.append(u)
                group.add(u)
    assert all((2*a-3*b)%p for a,b in group)
    print('Prime, subgroup size, no trace zero',p,len(group))

for m,n in ((13,363),(13,364),(37,2811)):
    a,b=2,-3
    row=[]
    for j in range(n):
        row.append(j*a%m)
        a,b=b,(-3*b-a)%m
    print('Recurrence',m,n,check(row,m))
p=239
n=4062
assert pow(216,17,p)==1 and pow(217,17,p)==p-1
row=[j*pow(216,j,p)%p for j in range(n)]
print('Reflected',p,n,check([(a-b)%p for a,b in zip(row,reversed(row))],p))
print('Finite',41,1434,check([j*[2,14,30,37,37,30,14][j%7]%41 for j in range(1434)],41))
