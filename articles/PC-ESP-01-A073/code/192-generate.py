"""Search for the 192 two-parameter rational certificates.
Python 3.12, NumPy 2.3.5, highspy 1.16.1. Requires 189-generate.py
and 190-generate.py beside this file. The Node checker does not run this.
"""
from pathlib import Path
from math import comb
from itertools import product
import json,runpy,sys
import numpy as np
g=runpy.run_path(str(Path(__file__).with_name('190-generate.py')))
F,P,perp,structure,Solver=[g[k] for k in ('F','P','perp','structure','Solver')]

def build():
    axes=[[2,2,1,1,1,1,0,0],[3,2,2,2,1,1,1,0]]
    powers=np.array([[sum(a[i] for i in f) for a in axes] for f in F])
    reps=[F.index(tuple(map(int,s))) for s in ('0167','0246','0145','0123')]
    pairs=[[i,perp[i]] for i in reps]
    q=[[]]
    for j,r in enumerate(pairs):
        q.append((pairs[j-1] if j else [])+r)
        q.append(r+r)
    assert len(q)==9
    solver=Solver(*structure(8))
    dims=tuple(2*powers.max(axis=0)+1)
    assert dims==(13,19)
    z=np.arange(70)
    table=[np.array([[comb(i,j) for i in range(d)] for j in range(d)],dtype=np.int64) for d in dims]
    terms=[p[:,None]+p for p in powers.T]
    dual=[]
    for i,j in product(range(dims[0]),range(dims[1])):
        A=table[0][i,terms[0]]*table[1][j,terms[1]]
        X=A[z,z]
        T=[A[t,:].sum(axis=0) for t in q]
        W=[8*(l+r)+12*X for l,r in zip(T,T[1:])]
        cap=[-4*T[h][q[h+1]].sum() for h in range(1,8)]
        goal=28*X[P].sum()+224*A[0,perp[0]]
        row=np.hstack(W+[cap,[goal]])
        dual.append(solver.generate(row))
    return dual

if __name__=='__main__':
    f=Path(__file__).with_name('192-dual.json')
    bank=build()
    print(len(bank),'systems,',sum(len(a[1]) for a in bank),'nonzero multipliers.')
    if '--save' in sys.argv:
        with f.open('x',encoding='utf-8',newline='\n') as out:
            out.write(json.dumps(bank,separators=(',',':'))+'\n')
    else:
        print('Same rational witnesses as archive:',bank==json.loads(f.read_text(encoding='utf-8')))
        print('Different LP bases can have different valid witnesses.')
