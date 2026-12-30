"""Recalculate the six rank-16^j+2 values and check them against the mask sum."""
from pathlib import Path
from fractions import Fraction
import json,runpy
here=Path(__file__).parent
env=runpy.run_path(str(here/'212-digits.py'))
evaluate=env['evaluate']
data=json.loads((here/'214-check.json').read_text('utf8'))
assert [e['j'] for e in data['examples']]==list(range(3,9))
verified=[]
for e in data['examples']:
    j=e['j']
    M=16**j
    L=8**j
    assert e['rank']==M+2 and e['qubits']==4*j+1
    assert Fraction(1,64)+Fraction(M,L**2)<=Fraction(1,32)
    count=evaluate(4*j+1,M+2,1,0,L,L//8)
    pi=Fraction(count,(L**2+(L//8)**2+M)**4)
    assert str(pi)==e['purity']
    verified.append(M+2)
print(json.dumps(dict(verified=verified,allExact=True),indent=2))
