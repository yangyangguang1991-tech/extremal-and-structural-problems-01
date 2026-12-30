"""Recreate the five rank-eight families using the solver of manuscript 189."""
import runpy,sys,json
from math import prod
from pathlib import Path
import numpy as np
g=runpy.run_path(str(Path(__file__).with_name('189-generate.py')))
F,P,perp,structure,witness=[g[k] for k in ('F','P','perp','structure','witness')]
edges=[0,12,18,20,21,24]
def generate():
    L,h,tags=structure(14)
    out=[]
    mul=np.convolve
    for low,high in zip(edges,edges[1:]):
        X=np.array([prod(8-i for i in f if i!=7)*np.array([low,high] if 7 in f else [12,12],dtype=np.int64) for f in F])
        pair=sorted((X+X[perp])[P][:7],key=lambda row:sum(row))
        t=[np.zeros(2,dtype=np.int64)]
        for j,a in enumerate(pair):
            t.extend([a+(pair[j-1] if j else 0),2*a])
        W=np.array([8*mul(l+r,x)+12*mul(x,x) for l,r in zip(t,t[1:]) for x in X]+[-4*mul(l,r) for l,r in zip(t[1:],t[2:])])
        B=16*sum(mul(p,p) for p in pair)+12*sum(mul(x,x) for x in X[P])
        for j,v in enumerate(B):
            w=W[:,j].copy()
            if j==2:
                w[:70*14]-=1
                v-=14
            out.append(witness(L,h,tags,w,int(v)))
        print(low,high,len(out),flush=True)
    return out
if __name__=='__main__':
    bank=generate()
    f=Path(__file__).with_name('194-dual.json')
    if '--save' in sys.argv:
        with f.open('x',encoding='utf-8',newline='\n') as file:
            file.write(json.dumps(bank,separators=(',',':'))+'\n')
    else:
        print('Same rational witnesses as archive:',bank==json.loads(f.read_text(encoding='utf-8')))
        print('Different optimal bases can yield different witnesses.')
