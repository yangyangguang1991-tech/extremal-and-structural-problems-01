"""Optional search for 190 certificates. See 189-generate.py for dependencies.
The checker runs without this script and without an optimizer.
"""
import runpy
from pathlib import Path
from itertools import product
from math import comb
from time import monotonic
from collections import defaultdict
import sys,math,json, numpy as np
helper=runpy.run_path(str(Path(__file__).with_name('189-generate.py')))
hp,F,P,perp,structure,witness,basis,solve=[helper[k] for k in ('hp','F','P','perp','structure','witness','basis','solve')]

def reduced(K):
    L,h,tags=structure(K)
    types={}
    for i,f in enumerate(F):
        key=tuple(sum(k//2==j for k in f) for j in range(4))
        types.setdefault(key,[]).append(i)
    groups=list(types.values())
    assert len(groups)==19
    pro=np.zeros((70,19),dtype=np.int64)
    for j,g in enumerate(groups):pro[g,j]=1
    R=np.c_[np.hstack([L[:,70*j:70*(j+1)]@pro for j in range(K)]),L[:,70*K:]]
    keep={}
    for i,v in enumerate(R):
        key=(v.tobytes(),int(h[i]))
        if key not in keep:keep[key]=i
    rr=list(keep.values())
    return R[rr],h[rr],[tags[i] for i in rr],pro
def raw(e,points):
    # Entries are products of (1+t_j) raised to these nonnegative powers.
    w=np.array([[sum(row[j//2] for j in f) for row in e] for f in F])
    pairs=[(i,perp[i]) for i in np.where(P)[0][:7]]
    nodes=[[]]+[list(pairs[i]) for i in [4,2,1,0]]
    steps=[[]]
    for k in range(4):
        if k in points:steps.append(nodes[k]+nodes[k+1])
        steps.append(nodes[k+1]*2)
    K=len(steps)-1
    L,h,tags,pro=reduced(K)
    shape=tuple(2*w.max(axis=0)+1)
    indices=np.array(list(product(*(range(i) for i in shape))))
    # Binomial expansion of products of two four-set weights.
    table=1
    for i,d in enumerate(shape):
        coeff=np.array([[comb(t,k) for t in range(d)] for k in range(d)],dtype=np.int64)
        table=table*coeff[indices[:,i,None,None],w[:,i,None]+w[:,i]]
    z=np.arange(70)
    base=table[:,z,z]
    q=[table[:,node,:].sum(axis=1) for node in steps]
    W=np.hstack([(8*(q[j]+q[j+1])+12*base)@pro for j in range(K)]+[-4*q[j][:,steps[j+1]].sum(axis=1)[:,None] for j in range(1,K)])
    B=16*table[:,z,perp][:,P].sum(axis=1)+28*base[:,P].sum(axis=1)
    return np.c_[W,B].reshape(shape+(-1,)),L,h,tags
class Solver:
    def __init__(self,L,h,tags):
        self.L,self.h,self.tags=L,h,tags
        opt=hp.Highs()
        opt.setOptionValue('output_flag',False)
        opt.setOptionValue('threads',1)
        opt.setOptionValue('presolve','off')
        opt.setOptionValue('primal_feasibility_tolerance',1e-9)
        opt.setOptionValue('dual_feasibility_tolerance',1e-9)
        opt.setOptionValue('solver','simplex')
        opt.setOptionValue('simplex_strategy',4)
        self.opt=opt
        self.ids=np.arange(L.shape[1])
        opt.addVars(len(self.ids),np.zeros(len(self.ids)),np.full(len(self.ids),hp.kHighsInf))
        ix,jx=np.nonzero(L);q=np.cumsum(np.bincount(ix,minlength=len(h)))
        opt.addRows(len(h),np.full(len(h),-hp.kHighsInf),h,len(jx),np.r_[0,q],jx,L[ix,jx])
    def generate(self,row):
        w=row[:-1];c=int(row[-1]);opt=self.opt
        assert c>0
        opt.changeColsCost(len(w),self.ids,-w*(100/float(c)))
        opt.run()
        assert opt.getModelStatus()==hp.HighsModelStatus.kOptimal
        O=opt.getBasis();status=hp.HighsBasisStatus.kBasic
        rr=[i for i,x in enumerate(O.row_status) if x!=status]
        cc=[i for i,x in enumerate(O.col_status) if x==status]
        assert len(rr)==len(cc)
        sub=self.L[rr,:][:,cc].T
        x=solve(sub,w[cc])
        den=math.lcm(*(z.denominator for z in x))
        vals=[int(z*den) for z in x]
        if all(z>=0 for z in vals) and sum(y*int(self.h[i]) for i,y in zip(rr,vals))==den*c:
            got=np.array(vals,dtype=object)@self.L[rr,:].astype(object)
            if all(got>=w.astype(object)*den):
                return [str(den),[[self.tags[i],str(y)] for i,y in zip(rr,vals) if y]]
        return witness(self.L,self.h,self.tags,w,c)

settings=[
 ('L',[[1,0,0,0],[1,1,0,0],[2,1,1,0]],(2,1,0)),
 ('R',[[1,1,1,0],[1,1,0,0],[2,1,1,0]],(0,1,0))
]

def generate():
    inst={}
    start=monotonic()
    for name,par,powers in settings:
        D,L,h,tags=raw(par,range(4))
        for axis,degree in enumerate(powers):
            for _ in range(degree):
                a=[(0,0)]*4
                a[axis]=(1,0)
                u=np.pad(D,a)
                a[axis]=(0,1)
                D=u+np.pad(D,a)
        print(name,D.shape,int(D.max()),flush=True)
        solver=Solver(L,h,tags)
        wit=[]
        for i,r in enumerate(D.reshape(-1,D.shape[-1])):
            try:
                wit.append(solver.generate(r))
            except Exception:
                print('Failed at',name,i,np.unravel_index(i,D.shape[:-1]),flush=True)
                raise
            if len(wit)%400==0:print(name,len(wit),round(monotonic()-start,1),flush=True)
        inst[name]=wit
        print(name,len(wit),sum(len(z[1]) for z in wit),round(monotonic()-start,1),flush=True)
    return inst

if __name__=='__main__':
    file=Path(__file__).with_name('190-dual.json')
    data=generate()
    if '--save' in sys.argv:
        with file.open('x',encoding='utf-8',newline='\n') as f:
            f.write(json.dumps(data,separators=(',',':'))+'\n')
    else:
        print('Same rational witnesses as archive:',data==json.loads(file.read_text(encoding='utf-8')))
        print('Different bases can yield different valid dual solutions.')
