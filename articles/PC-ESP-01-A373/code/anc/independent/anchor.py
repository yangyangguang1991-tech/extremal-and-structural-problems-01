"""Tie the displayed data to both implementations. No interval-overlap decisions."""
from isolate import C,R,here,src
from geometry import rows
import re,ast,json
s=(src.parent.parent.parent/'paper.tex').read_text(encoding='utf8')
def between(a,b):return s.split(a,1)[1].split(b,1)[0]
def constant(file,name):
 f=ast.parse(file.read_text(encoding='utf-8-sig'))
 return next(ast.literal_eval(q.value) for q in f.body if isinstance(q,ast.Assign) and any(isinstance(t,ast.Name) and t.id==name for t in q.targets))
def check():
 c=between('read down the first column',r'\end{array}')
 p=re.findall(r'(0\.\d{28})&(0\.\d{28})',c)
 u=list(sum(zip(*p),()))
 assert len(u)==14 and u==constant(src/'identities.py','CENTRE').split()
 assert u==['0.'+x for x in re.findall(r'(?<!\d)\d{28}(?!\d)',(here/'isolate.py').read_text())]
 assert all(R(x).contains(v) for x,v in zip(u,C,strict=True))
 D=between(r'O_0=\{',r'\}.')
 O=[int(i) for i in re.findall(r'\d+',D)]
 assert len(O)==18 and O==json.loads((src/'omit.json').read_text())
 dual=constant(src.parent/'locality'/'deletion.py','dual')
 lis=between(r'&a&1&2&3&4',r'\end{array}')
 for i,(label,v) in enumerate(zip([6,7,10,24],rows)):
  w=next(line for line in lis.splitlines() if line.replace(' ','').startswith(str(label)+'&'))
  a=[int(y) for y in re.findall(r'-?\d+',w)]
  assert a==[label]+v
  assert dual[i]==(v+[0]*25 if i<3 else [0]*25+v)
 cs=between('rounded down with errors',r'\end{array}')
 pr=re.findall(r'(\d+)&(0\.\d{20})&(\d\.\d{10})',cs)
 assert [int(z[0]) for z in pr]==[6,7,10,24]
 test=(here/'isolate.py').read_text()
 for _,a,b in pr:assert "'"+a[2:]+"'" in test and "'"+b+"'" in test
 for x in ['0.16466076499634155387586279730499278','0.16466076499634155387586279730499279']:assert x in s and x in test
 print('PASS printed centers, rows, omitted indices, beta and price tables')
if __name__=='__main__':check()

