"""Inverse-index circuit, support equations in batches and independent field rank."""
import numpy as np
from flint import nmod_mat
def wt(y):
    return np.array([int(x).bit_count() for x in y],dtype=np.int64)
for n in [2,*range(4,15)]:
    y=np.arange(1<<n)
    high=1<<(n-1)
    x=(y^(y>>1))%high
    off=(x>>(n-2))%2 if n%2 else y*0
    flag=sum((x>>(i+off))%2 for i in range(1,n-2,2))%2
    for phase in range(4):
        def amp(z):
            return (1j)**np.where(z, (wt(z)-1+phase*(1-flag))%4,0)
        b=amp(x)+(1-2*(y//high))*amp(x+high)
        assert np.all(b.real==np.rint(b.real)) and np.all(b.imag==np.rint(b.imag))
        for i in range(n):
            u,v=b.reshape(-1,2,1<<i).transpose(1,0,2)
            c=np.vdot(u,v)*2
            h=4*(1j**phase).real
            assert c==h*(1+1j*(1 if i<n-1 else -1))
            assert np.vdot(u,u)-np.vdot(v,v)==h
    print("Four phases",n)
for n in range(2,7):
    N=1<<n
    rows=[]
    for i in range(n):
        a=((3<<i)>>1)%(N//2)
        b=a+((i==n-1)*N//2)
        h=N-2**i
        for f,g in [(a,b),(N//2,h),(a+N//2,b^h)]:
            odd=(f&g).bit_count()%2
            rows.append((f,1-2*(wt(np.arange(N)&g)%2),odd))
    J=np.array([np.where(np.arange(N)==f,o-1,o*s) for f,s,o in rows])[:,1:]
    ranks=[nmod_mat(M.tolist(),101).rank() for M in (J,J-J[0])]
    assert ranks=={2:[2,2],3:[7,7]}.get(n,[3*n,3*n-1])
    print("Ranks",n,ranks)
    if n==6:break
    chosen={0:1}
    for f,s,o in rows:assert chosen.setdefault(f,o)==o
    free=sorted(set(range(N))-chosen.keys())
    cnt=0
    for start in range(0,1<<len(free),32768):
        numbers=np.arange(start,min(1<<len(free),start+32768))
        H=np.zeros((len(numbers),N),dtype=np.int16)
        H[:,list(chosen)]=list(chosen.values())
        H[:,free]=(numbers[:,None]>>np.arange(len(free)))%2
        for f,s,o in sorted(rows,key=lambda t:-t[-1]):
            M=H if o else H*(1-H[:,np.arange(N)^f])
            H=H[(M@s)==0]
            if not len(H):break
        cnt+=len(H)
    print("Supports",n,cnt)
    assert cnt==[1,0,3,54][n-2]
