"""Build rational witnesses for the rank-eight secant argument.
Discovery only. The separate Node verifier uses integer arithmetic and no LP solver.
Python 3.12, numpy, highspy 1.16.1. The proof checker has no such dependencies.
"""
import sys, json, functools, math
from fractions import Fraction
from pathlib import Path
from itertools import combinations as comb
from math import comb as C
import numpy as np
import highspy as hp
V=list(range(8))
F=list(comb(V,4))
P=np.array([functools.reduce(int.__xor__,f)==0 for f in F])
perp=[F.index(tuple(sorted(set(V)-set(f)))) for f in F]
R={}
for t in comb(V,3):
    R['T'+''.join(map(str,t))]=[set(t)<=set(f) for f in F],1
    R['F'+''.join(map(str,t))]=[set(t).isdisjoint(f) for f in F],1
for h in comb(V,6):
    for i in h:
        R['H'+''.join(map(str,h))+'.'+str(i)]=[i in f and set(f)<=set(h) for f in F],2
M=np.array([r[0] for r in R.values()],dtype=np.int64)
b=np.array([r[1] for r in R.values()],dtype=np.int64)
assert (M@P==b).all()
S=np.array([[i in f for f in F] for i in V],dtype=np.int64)
S=np.vstack((S,1-S))
def structure(n):
    tags=list(R)+['S'+str(j)+'.'+str(i) for j in range(1,n) for i in range(16)]
    h=np.r_[b,np.zeros(16*(n-1),dtype=np.int64)]
    L0=np.c_[np.tile(M,n),np.zeros((len(M),n-1),dtype=np.int64)]
    L1=np.c_[np.zeros((16*(n-1),70),dtype=np.int64),np.kron(np.eye(n-1,dtype=np.int64),S),-np.repeat(np.eye(n-1,dtype=np.int64),16,axis=0)]
    return np.vstack((L0,L1)),h,tags
def solve(A,y):
    # Exact sparse elimination on the square transposed basis.
    n=len(y)
    eq=[{int(j):Fraction(int(row[j])) for j in row.nonzero()[0]} for row in A]
    d=[Fraction(int(w)) for w in y]
    active=set(range(n)); piv=[]
    while active:
        i=min(active,key=lambda i:(len(eq[i]),i)); active.remove(i)
        assert eq[i]
        k=min(eq[i],key=lambda j:(abs(eq[i][j])!=1,j))
        t=eq[i].pop(k)
        p={j:v/t for j,v in eq[i].items()}
        u=d[i]/t
        piv.append((k,p,u))
        for l in active:
            if k not in eq[l]:continue
            a=eq[l].pop(k)
            for j,v in p.items():
                r=eq[l].get(j,0)-a*v
                if r:eq[l][j]=r
                else:eq[l].pop(j,None)
            d[l]-=a*u
    x=[0]*n
    for k,p,u in reversed(piv):
        x[k]=u-sum(x[j]*v for j,v in p.items())
    return x
def basis(L,h,w,c,mult):
    opt=hp.Highs()
    opt.setOptionValue("output_flag",False)
    opt.setOptionValue("threads",1)
    opt.setOptionValue("primal_feasibility_tolerance",1e-8)
    opt.setOptionValue("dual_feasibility_tolerance",1e-8)
    opt.setOptionValue("solver","simplex")
    opt.addVars(len(w),np.zeros(len(w)),np.full(len(w),hp.kHighsInf))
    opt.changeColsCost(len(w),np.arange(len(w)),w.astype(float)*(mult/float(c)))
    opt.setMaximize()
    ix,jx=np.nonzero(L)
    q=np.cumsum(np.bincount(ix,minlength=len(h)))
    opt.addRows(len(h),np.full(len(h),-hp.kHighsInf),h,len(jx),np.r_[0,q],jx,L[ix,jx])
    opt.run()
    if opt.getModelStatus()!=hp.HighsModelStatus.kOptimal:raise ValueError(str(opt.getModelStatus()))
    O=opt.getBasis(); status=hp.HighsBasisStatus.kBasic
    rr=[i for i,x in enumerate(O.row_status) if x!=status]
    cc=[i for i,x in enumerate(O.col_status) if x==status]
    assert len(rr)==len(cc)
    v=solve(L[rr,:][:,cc].T,w[cc])
    if min(v,default=0)<0:raise ValueError("negative")
    den=math.lcm(*(t.denominator for t in v))
    Y={i:int(t*den) for i,t in zip(rr,v) if t}
    if sum(x*int(h[i]) for i,x in Y.items())!=den*int(c):raise ValueError("objective ratio "+str(opt.getObjectiveValue()/mult))
    got=[0]*len(w)
    for i,x in Y.items():
        for j in np.nonzero(L[i])[0]:
            got[j]+=int(L[i,j])*x
    if min((a-int(b)*den for a,b in zip(got,w)),default=0)<0:raise ValueError("row")
    return den,Y
def witness(L,h,tags,w,c):
    why=None
    for mult in (100,10000,1,1000000,10,1000,100000):
        try:
            den,Y=basis(L,h,w,c,mult)
            return [str(den),[[tags[i],str(x)] for i,x in Y.items()]]
        except ValueError as e:why=e
    raise ValueError(why)
def model(ar,order,mid):
    # Generate the polynomials in ascending powers.
    pairs=(ar+ar[perp])[P][:7]
    t=[ar[0]*0]+[pairs[j] for j in order]
    if mid:t.insert(1,t[1]//2)
    W=np.array([4*np.convolve(l+u,v)+3*np.convolve(v,v) for l,u in zip(t,t[1:]) for v in ar]+[-4*np.convolve(l,u) for l,u in zip(t[1:],t[2:])])
    C0=4*sum(np.convolve(v,v) for v in pairs)+3*sum(np.convolve(v,v) for v in ar[P])
    return structure(len(t)-1),W,C0
def families():
    pi=[7-i for i in V]
    def line(x,y):
        return np.array([functools.reduce(np.convolve,[[x[j],y[j]] for j in f]) for f in F],dtype=np.int64)
    def power(x):
        p=[sum(x[j] for j in f) for f in F]
        return np.array([[C(e,j) for j in range(max(p)+1)] for e in p],dtype=np.int64)
    yield 'A0',model(line(pi,[2*x+1 for x in pi]),[6,5,4,3,2,1,0],False)
    yield 'Am',model(line([2*x+1 for x in pi],[x+1 for x in pi]),[6,5,4,2,3,1,0],False)
    yield 'A1',model(line([x+1 for x in pi],[1]*8),[6,5,4,2,3,1,0],False)
    yield 'G',model(2*power(pi),[2,3,1,0],True)
    yield 'B',model(power([2,2,1,1,1,1,0,0]),[2,0],False)
def make():
    out={}
    for name,((L,h,tags),W,c) in families():
        out[name]=[]
        for k,v in enumerate(c):
            w=W[:,k].copy()
            if '--gap' in sys.argv:
                if k!=(1 if name=='A0' else 0):continue
                K=(len(w)+1)//71
                w[:70*K]-=1
                v-=14
            out[name].append(witness(L,h,tags,w,int(v)))
        print(name,len(c),sum(len(r[1]) for r in out[name]),flush=True)
    return out
if __name__=='__main__':
    file=Path(__file__).with_name('189-gap.json' if '--gap' in sys.argv else '189-dual.json')
    data=make()
    if '--save' in sys.argv:
        with file.open('x',encoding='utf-8',newline='\n') as f:
            f.write(json.dumps(data,separators=(',',':'))+'\n')
    else:
        ref=json.loads(file.read_text(encoding='utf-8'))
        print("Same rational witnesses as archive:",ref==data)
        print("A different LP basis can yield other valid witnesses.")
