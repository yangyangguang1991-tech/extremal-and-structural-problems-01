"""Recheck smaller heights from the directed half-line cost table. Pure rational arithmetic."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path

rows = (Path(__file__).resolve().parent/'height.txt').read_text(encoding='utf-8').splitlines()
starts = ['1.06','1.30','1.60','1.80','1.93','1.963']
assert len(rows)==5
for j,(row,y) in enumerate(zip(rows,('0.480','0.468','0.447','0.485','0.494'))):
    left,right,key,upper,*other=row.split()
    assert key=='upper' and [left,right]==starts[j:j+2]
    q=2*Q('3.14159')*Q(left)*Q(y)
    lower=1-1/sum(q**i/factorial(i) for i in range(25))
    margin=lower-Q(int(upper),10**9)
    assert margin>0 and Q(y)<=Q('0.494')
    print(left,right,'height',y,'gap in billionths',margin*10**9//1)
