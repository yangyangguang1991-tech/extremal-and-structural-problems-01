from pathlib import Path
from fractions import Fraction as F
import runpy,contextlib,io,subprocess,json
if not __debug__:
    raise RuntimeError("Run without -O")
here=Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    p=runpy.run_path(str(here/'205-independent.py'))
data=json.loads(subprocess.check_output(['node',str(here/'205-check.cjs'),'--grid']))
assert len(data)==567
assert len({(j,T,cap,large,*r) for j,T,cap,large,r,_ in data})==567
n=0
for j,T,cap,large,r,js in data:
    t=F(T,24)
    a,b,c=rr=list(map(F,r))
    ans=p['values'](rr,j,t,cap,large)
    ref=list(map(lambda v:F(int(v),192),js))
    if large: assert ans==ref
    else:
        m=F(13,4)*max(4-11*t,3-3*t) if t<=F(1,12) else 1/t-2
        for i in (0,1):
            u=ans[2*i]+m*(2*b*c-c*c)
            assert u==ans[2*i+1]+m*(2*b*c-(a-b-c)**2/2)
            for k,g in enumerate((2*b*c,b*b,a*(b+c)-a*a/2)):
                assert ref[3*i+k]==u-m*g,(j,T,r,i,k)
        if not cap: assert ans[-1]==ref[-1]
    n+=len(ref)-(1 if cap else 0)
assert n==3402
print(json.dumps({'interpolationPoints':len(data),'branchValues':n},indent=2))
