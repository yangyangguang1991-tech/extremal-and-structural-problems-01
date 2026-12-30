"""Run the two enclosures, checking the common prices and all printed bounds."""
from pathlib import Path
import sys, subprocess
from importlib.metadata import version
base=Path(__file__).resolve().parent
def need(ok):
    if not ok:raise ArithmeticError("failed proof check")
def run(name):
    out=subprocess.check_output([sys.executable,"-B",str(base/name)],cwd=base)
    rows=out.decode("ascii").splitlines()
    need(rows==(base/name).with_suffix(".txt").read_text("ascii").splitlines())
    need(len(rows)==31)
    return [list(map(int,row.split())) for row in rows[:30]]
if __name__=='__main__':
    need(version("python-flint")=="0.9.0")
    costs=run("phase-costs.py")
    boxes=run("phase-boxes.py")
    last=1060
    total=0
    heights=[273,270,266]+[251]*5+[255]*3+[248]*2+[245]*2+[242]*4+[235]*3+[221]*3+[217,208,208,185,174]
    need(len(heights)==len(boxes))
    for c,b,y in zip(costs,boxes,heights):
        x,price,upper,diff=c
        lo,hi,h,v,count,gap=b
        need(x==hi and lo==last and hi>lo and price==v)
        need(upper+diff==price and diff>0 and count>0 and gap>=10000 and h==y)
        total+=count
        last=hi
    need(last==1963 and total==7195)
    print("30 real costs, 14 thresholds and",total,"closed rectangles checked")
