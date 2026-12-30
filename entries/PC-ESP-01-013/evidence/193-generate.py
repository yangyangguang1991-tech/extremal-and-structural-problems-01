"""Optional generation of three-pair secant certificates. See 189, 190 for solver setup.
Run python 193-generate.py L, R, A or B. No writes unless --save is supplied.
"""
from pathlib import Path
from math import comb,lcm
import sys,runpy,itertools,json,time
from collections import defaultdict
import numpy as np
g=runpy.run_path(str(Path(__file__).with_name('190-generate.py')))
F,P,perp,structure,Solver,hp,solve=[g[k] for k in ('F','P','perp','structure','Solver','hp','solve')]
M=[1,1,1,1,0,0,0,0]
K=[2,2,1,1,1,1,0,0]
C=[3,2,2,2,1,1,1,0]
B=[4,3,3,2,2,1,1,0]
G=[7,6,5,4,3,2,1,0]
D=[a+b for a,b in zip(C,B)]
params={
 'L':([M,K,B],[1,2,1],['0167','0246','0145','0123']),
 'R':([C,K,B],[0,0,0],['0167','0356','0246','0145','0123']),
 'A':([M,K,G],[1,2,0],['0167','0246','0145','0123']),
 'B':([K,C,D],[0,0,0],['0167','0356','0246','0145','0123'])
}
def system(key):
    axes,extra,labels=params[key]
    p=np.array([[sum(a[i] for i in f) for a in axes] for f in F])
    dim=tuple(map(int,2*p.max(axis=0)+1+extra))
    reps=[F.index(tuple(map(int,s))) for s in labels]
    groups=[[i,perp[i]] for i in reps]
    nodes=[[]]
    for j,r in enumerate(groups):
        nodes.append((groups[j-1] if j else [])+r)
        nodes.append(r+r)
    n=len(nodes)-1
    L,h,tags=structure(n)
    solver=Solver(L,h,tags)
    # Each distinct exponent is evaluated once per multi-index.
    shift=np.array(extra)
    vecs={}
    def at(t):
        return vecs.setdefault(tuple(map(int,t+shift)),len(vecs))
    squares=[at(2*a) for a in p]
    det=at(p[0]+p[perp[0]])
    lin=[[ [at(p[a]+p[i]) for a in v] for i in range(70)] for v in nodes]
    costs=[[at(p[a]+p[b]) for a in v for b in r] for v,r in zip(nodes[1:],nodes[2:])]
    slack=defaultdict(int)
    if key in ('L','R'):
        top=[1,1,2]
        mid=[0,1,1] if key=='L' else [1,1,1]
        low=[0,0,1] if key=='L' else [1,0,1]
        xyz=np.array([top,mid,low])
        for i,j in [(0,1),(0,2),(1,2)]:
            for a,b in itertools.product((i,j),repeat=2):
                for k,l in itertools.product((-2,2),repeat=2):
                    slack[at(4*xyz.sum(axis=0)+k*xyz[a]+l*xyz[b])]+=1 if a==b else -1
    col=list(vecs)
    assert all(0<=v[j]<dim[j] for v in col for j in range(3))
    coeff=[[[comb(e[j],i) for e in col] for i in range(d)] for j,d in enumerate(dim)]
    def row(ix):
        a,b,c=[coeff[j][k] for j,k in enumerate(ix)]
        table=[x*y*z for x,y,z in zip(a,b,c)]
        s=[table[i] for i in squares]
        lt=[[sum(table[t] for t in ls) for ls in node] for node in lin]
        w=[8*(l+r)+12*z for left,right in zip(lt,lt[1:]) for l,r,z in zip(left,right,s)]
        w.extend(-4*sum(table[t] for t in r) for r in costs)
        b0=28*sum(x for x,y in zip(s,P) if y)+224*table[det]
        cap=sum(u*table[i] for i,u in slack.items())
        assert b0>0 and cap>=0
        return w,b0,cap
    return solver,dim,row

def exact(s,w,b0,allow,key):
    # Solve a square subsystem exactly. Every coefficient and inequality is rechecked.
    opt=s.opt
    status=hp.HighsBasisStatus.kBasic
    scales=(128,1,8192,32,65536,4,512,1048576) if key in ('L','R') else (8192,1048576,100000000,128)
    for seq,scale in enumerate(scales):
        if seq:opt.setBasis()
        opt.changeColsCost(len(w),s.ids,-np.array(w,dtype=float)*(scale/b0))
        opt.run()
        if opt.getModelStatus()!=hp.HighsModelStatus.kOptimal:continue
        O=opt.getBasis()
        rr=[i for i,x in enumerate(O.row_status) if x!=status]
        cc=[i for i,x in enumerate(O.col_status) if x==status]
        v=solve(s.L[np.ix_(rr,cc)].T,[w[i] for i in cc])
        den=lcm(*(x.denominator for x in v))
        vals=[int(x*den) for x in v]
        if any(t<0 for t in vals):continue
        price=sum(int(s.h[i])*x for i,x in zip(rr,vals))
        if not b0*den<=price<=(b0+allow)*den:continue
        got=[0]*len(w)
        for i,t in zip(rr,vals):
            if not t:continue
            for j in s.L[i].nonzero()[0]:
                got[j]+=int(s.L[i,j])*t
        if any(x<y*den for x,y in zip(got,w)):continue
        return [str(den),[[s.tags[i],str(t)] for i,t in zip(rr,vals) if t]],price>b0*den
    return repair(s,w,b0,allow)

def repair(s,w,b0,allow):
    from fractions import Fraction
    # Exact simplex pivots for widely separated coefficients. Auxiliary slacks
    # are numbered after all physical columns. Use the least-index pivot rule.
    opt=s.opt
    opt.setBasis()
    opt.changeColsCost(len(w),s.ids,-np.array(w,dtype=float)*(1e8/b0))
    opt.run()
    if opt.getModelStatus()!=hp.HighsModelStatus.kOptimal:
        opt.setBasis()
        opt.changeColsCost(len(w),s.ids,-np.array(w,dtype=float)*(1024/b0))
        opt.run()
    assert opt.getModelStatus()==hp.HighsModelStatus.kOptimal
    start=opt.getBasis()
    status=hp.HighsBasisStatus.kBasic
    L,h=s.L,s.h
    m,n=L.shape
    rows={i for i,x in enumerate(start.row_status) if x!=status}
    cols={j for j,x in enumerate(start.col_status) if x==status}
    for step in range(500):
        r,c=sorted(rows),sorted(cols)
        A=L[np.ix_(r,c)]
        y=solve(A.T,[w[j] for j in c])
        den=lcm(*(x.denominator for x in y))
        ys=[int(x*den) for x in y]
        got=[0]*n
        for i,t in zip(r,ys):
            if t:
                for j in L[i].nonzero()[0]:
                    got[j]+=int(L[i,j])*t
        entering=next((j for j in range(n) if got[j]<w[j]*den),None)
        if entering is None:
            entering=next((n+i for i,t in zip(r,ys) if t<0),None)
        if entering is None:
            price=sum(int(h[i])*t for i,t in zip(r,ys))
            assert b0*den<=price<=(b0+allow)*den,('excess',price-b0*den,allow*den)
            return [str(den),[[s.tags[i],str(t)] for i,t in zip(r,ys) if t]],price>b0*den
        x=solve(A,[int(h[i]) for i in r])
        a=[int(L[i,entering]) if entering<n else int(i==entering-n) for i in range(m)]
        d=solve(A,[a[i] for i in r])
        q=[int(i) for i in h]
        for j,v,t in zip(c,x,d):
            if v or t:
                for i in L[:,j].nonzero()[0]:
                    q[i]-=int(L[i,j])*v
                    a[i]-=int(L[i,j])*t
        assert min(x,default=0)>=0 and min(q)>=0
        ratios=[(Fraction(v,t),j) for j,v,t in zip(c,x,d) if t>0]+[(Fraction(v,t),n+i) for i,(v,t) in enumerate(zip(q,a)) if t>0 and i not in rows]
        leaving=min(ratios)[1]
        if leaving<n:cols.remove(leaving)
        else:rows.add(leaving-n)
        if entering<n:cols.add(entering)
        else:rows.remove(entering-n)
    raise ValueError('Pivot limit reached')

def generate(key):
    solver,dim,row=system(key)
    start=time.monotonic()
    arr=[]
    count=0
    print(key,dim,flush=True)
    for ix in np.ndindex(dim):
        try:
            cert,over=exact(solver,*row(ix),key)
        except Exception:
            print(key,'failure at',ix,flush=True)
            raise
        arr.append(cert)
        count+=int(over)
        if len(arr)%1000==0:print(key,len(arr),count,round(time.monotonic()-start,1),flush=True)
    print(key,len(arr),'positive gaps',count,'terms',sum(len(v[1]) for v in arr),flush=True)
    return arr
if __name__=='__main__':
    for key in sys.argv[1:]:
        if key=='--save':continue
        data=generate(key)
        f=Path(__file__).with_name('193-'+key+'.json')
        if '--save' in sys.argv:
            with f.open('x',encoding='utf-8',newline='\n') as out:
                out.write(json.dumps(data,separators=(',',':'))+'\n')
        else:
            print('Same rational witnesses as archive:',data==json.loads(f.read_text(encoding='utf-8')))
            print('An alternative optimal basis can also be valid.')
