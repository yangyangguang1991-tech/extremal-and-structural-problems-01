"""Read-only verification of the five-setting theorem. Run without -O."""
import sys,os
if not __debug__: raise RuntimeError("Enable Python assertions.")
if sys.argv[1:] not in ([],['--int64']): raise SystemExit('Usage: python -B verify.py [--int64]')
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS','NUMEXPR_NUM_THREADS'):
 os.environ[key]='1'
sys.dont_write_bytecode=True
from pathlib import Path
import hashlib,subprocess,runpy
here=Path(__file__).resolve().parent
import positive,rigidity,sharp,identities
from exact import *
import scipy, flint
print('Python',sys.version,'numpy',np.__version__,'scipy',scipy.__version__,'python-flint',flint.__version__,flush=True)
runpy.run_path(str(here.parent/'locality'/'deletion.py'))
x,h,_=root.prove()
identities.isolate(x,h)
identities.direct(x,h)
identities.low()
items=rigidity.nine(x,h)
E=rigidity.measure(items)
rigidity.check(E)
sharp.proof(items)
cols,X=dataset()
keys,A=matrix(cols)
identities.crosscheck(A)
src=[branch(x,i)for i in range(3)]
P=kernels(cols,src)
O=json.loads((here/'omit.json').read_bytes())
assert len(O)==len(set(O))==18 and all(type(q) is int and 0<=q<len(keys)for q in O)
J=np.setdiff1d(np.arange(len(keys)),O)
tangent(src,[keys[k]for k in O])
identities.forward(src,[keys[k]for k in O])
b=target(keys,x,h.v)
d,norm=residual(X,A,P,b)
assert norm<R('4e-15')
bound=positive.certify(A,P,J)
assert (norm**2)<R('4e-12')**2*R(bound.numerator)/bound.denominator
log('PASS exact unrestricted-in-dimension support bound with matching deletion-local attainment.')
log('PASS rank tests for the equality case and behavior stability. Read the paper for the mathematical implications.')
