"""Exact rational certificate search for the degree-eight perturbation test.
Uses the same optional dependencies as 189. No optimizer is used by 191-check.cjs.
"""
import sys,runpy,math,itertools,json
from pathlib import Path
import numpy as np
g=runpy.run_path(str(Path(__file__).with_name("189-generate.py")))
F,P,perp,structure,witness=[g[n] for n in ("F","P","perp","structure","witness")]
L,h,tags=structure(7)
def generate(a,N,ray):
    weights=[math.prod(a[i] for i in f) for f in F]
    refs=sorted((int(j) for j in np.where(P)[0][:7]),key=lambda j:weights[j]+weights[perp[j]])
    end=[[]]+[[j,perp[j]] for j in refs]
    assert F[refs[-1]]==(0,1,2,3)
    out=[]
    for power in range(3 if ray else 1):
        for i in [-1]+list(range(8)):
            # Scale all coefficients by N^8.
            D=N**8
            remainder=(N+1)**8-D-8*N**7
            def B(u,v,bonus=False):
                z=int(0 in F[u])+int(0 in F[v])
                d=int(i in F[u])+int(i in F[v])
                mult=D+d*8*N**7+int(bonus)*remainder
                return weights[u]*weights[v]*mult*math.comb(z,power)
            w=[]
            for s in range(7):
                active=end[s]+end[s+1]
                for u in range(70):
                    inflate=u not in active
                    value=3*B(u,u,inflate)+4*sum(B(u,v,inflate) for v in active)
                    w.append(value-(D if power==0 else 0))
            for s in range(1,7):
                w.append(-4*sum(B(u,v) for u in end[s] for v in end[s+1]))
            cost=7*sum(B(u,u) for u in np.where(P)[0])+56*B(0,perp[0])-(14*D if power==0 else 0)
            try:
                out.append(witness(L,h,tags,np.array(w,dtype=object),cost))
            except ValueError:
                print(a,N,ray,power,i,flush=True)
                raise
    return out

chosen=[["A",[8,7,6,5,4,3,2,1],800,0],["B",[31,20,12,7,6,4,3,1],800,0],["C",[50,40,31,22,9,6,4,1],400,0],["D",[50,7,6,5,4,3,2,1],400,1],["E",[100,13,11,10,9,6,4,2],400,1],["F",[100,11,9,8,7,6,4,3],400,1]]
if __name__=='__main__':
    cert={}
    for name,a,N,ray in chosen:
        cert[name]=generate(a,N,ray)
        print(name,len(cert[name]),flush=True)
    target=Path(__file__).with_name('191-dual.json')
    if '--save' in sys.argv:
        with target.open('x',encoding='utf-8',newline='\n') as f:f.write(json.dumps(cert,separators=(',',':'))+'\n')
    else:
        print('Same rational witnesses as archive:',cert==json.loads(target.read_text(encoding='utf-8')))
        print('Different bases can yield different valid dual solutions.')
