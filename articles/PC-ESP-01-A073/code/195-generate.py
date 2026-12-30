"""Find 97 replacement dual rows for manuscript 195. Run with --save only to create a new file."""
import json,runpy,sys
from pathlib import Path
import numpy as np

def local(name):
    return Path(__file__).with_name(name)

prior=runpy.run_path(str(local('193-generate.py')))
def generate(key):
    old,dims,row=prior['system'](key)
    F=prior['F']
    steps=(len(old.h)-280)//16+1
    assert steps=={'L':8,'R':10}[key]
    # One extra row, z_(last,0123)+3 z_(last,0124)+sum_{a=5,6,7} z_(last,012a) <= n_last.
    cut=np.zeros(old.L.shape[1],dtype=np.int64)
    for a in range(3,8):
        cut[70*(steps-1)+F.index((0,1,2,a))]=3 if a==4 else 1
    cut[-1]=-1
    solver=prior['Solver'](np.vstack((old.L,cut)),np.r_[old.h,0],old.tags+['Q'])
    price=dict(zip(old.tags,map(int,old.h)))
    data=json.loads(local('193-'+key+'.json').read_text(encoding='utf-8'))
    out=[]
    assert len(data)==np.prod(dims)
    for ix,(d,terms) in zip(np.ndindex(dims),data):
        w,target,_=row(ix)
        spent=sum(price[t]*int(v) for t,v in terms)
        if spent==int(d)*target:
            continue
        assert spent>int(d)*target and ix[0]==0
        proof,gap=prior['exact'](solver,w,target,0,key)
        assert not gap and any(t=='Q' for t,v in proof[1])
        out.append([list(map(int,ix)),proof])
    assert len(out)=={'L':53,'R':44}[key]
    print(key,len(out),'replacements',sum(len(p[1]) for i,p in out),'terms')
    return out

if __name__=='__main__':
    data={k:generate(k) for k in ('L','R')}
    dest=local('195-dual.json')
    if '--save' in sys.argv:
        with dest.open('x',encoding='utf-8',newline='\n') as f:
            f.write(json.dumps(data,separators=(',',':'))+'\n')
    else:
        print('Same witnesses as the archive:',json.loads(dest.read_text(encoding='utf-8'))==data)
        print('A different optimal basis may still be valid. Verify all inequalities separately.')
