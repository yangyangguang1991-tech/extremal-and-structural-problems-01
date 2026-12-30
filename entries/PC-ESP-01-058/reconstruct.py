"""Recreate JSON Lines outputs of the PowerShell/C# front ends in clean scratch directories."""
from pathlib import Path
import os,sys,subprocess,shutil,tempfile,time,json,hashlib
plans={
    "171-wide": "171-wide -Periods (39..3499) -Goal 19 -Jobs 4",
    "171-main": "171-dual -Periods (35..1949) -Goal 17 -Jobs 3",
    "171-rerun": "171-sparse -Mode direct -Lo 17 -Hi 18 -Jobs 2 -Min 35 -Max 1949",
    "171-cycles": "171-sparse -Mode cycles -Lo 19 -Hi 20 -Jobs 2",
    "171-selftest": "171-selftest",
    "171-test": "171-run -Periods (43,89,113,149,181,211,257,331,509,883,1213,1879) -Goal 17 -Jobs 2",
    "171-testDual": "171-dual -Periods (43,89,113,149,181,211,257,331,509,883,1213,1879) -Goal 17 -Jobs 2",
    "171-gap": "171-gap -D 3500 -H 3",
    "173-sharp": "173-margin -Sharp",
    "173-margin": "173-margin",
    "173-loose": "173-margin -Relax",
    "173-reverse": "173-reverse -Lo 7 -Hi 1078",
    "174-desc": "174-desc",
    "175-small": "175-small",
    "178-small": "178-small",
    "180-four": "180-four -Workers 3",
    "180-one": "180-one -Workers 3",
    "180-rest": "180-rest -Workers 2"
}
def input_names(k):
    first=plans[k].split()[0]
    scripts={"171-run":["171-sieve.cs"],"171-selftest":["171-wide.cs","171-dual.cs"],
        "178-small":["176-joint.cs"],"180-rest":["180-one.cs"]}.get(first,[first+".cs"])
    return [first+".ps1"]+scripts+(["171-seeds.jsonl"] if k=="171-cycles" else [])
def target_name(k):
    return k+(".json" if k=="171-gap" else ".jsonl")
def action(k):
    parts=plans[k].split()
    return " ".join(["&","./"+parts[0]+".ps1"]+parts[1:])
def contents(b):
    return [json.loads(r) for r in b.decode("utf-8-sig").splitlines() if r.strip()]
def digest(b):
    return hashlib.sha256(b).hexdigest()
def canonical(b):
    return digest(json.dumps(contents(b),sort_keys=True,separators=(",",":")).encode())
def compute(k,files,scratch,exe):
    if k not in plans:raise ValueError("Unknown test case")
    with tempfile.TemporaryDirectory(prefix=k+"-",dir=scratch) as temp:
        work=Path(temp)
        names=input_names(k)
        for f in names:(work/f).write_bytes(files[f])
        command=action(k)
        now=time.monotonic()
        env=dict(os.environ,TEMP=temp,TMP=temp,TMPDIR=temp,POWERSHELL_TELEMETRY_OPTOUT="1")
        p=subprocess.run([exe,"-NoLogo","-NoProfile","-NonInteractive","-Command",command],stdin=subprocess.DEVNULL,
                         env=env,cwd=temp,capture_output=True,timeout=72000)
        out=p.stdout
        if p.returncode:raise RuntimeError(k+" exit "+str(p.returncode)+" "+p.stderr.decode("utf8","replace")[-850:])
        ref=files[target_name(k)]
        x,y=contents(out),contents(ref)
        if x!=y or canonical(out)!=canonical(ref) or not x:
            diff=next((i for i,(u,v) in enumerate(zip(x,y)) if u!=v),min(len(x),len(y)))
            raise RuntimeError(k+" difference at record "+str(diff+1)+" lengths "+str((len(x),len(y)))+" "+str(x[diff:diff+1])[:180])
        return dict(task=k,name=names[0],command=command,inputs={f:digest(files[f]) for f in names},file=target_name(k),seconds=round(time.monotonic()-now,2),
              count=len(x),exit=0,reference_sha256=digest(ref),generated_sha256=digest(out),canonical=canonical(out),equal=True)
def ps_version(exe):
    return subprocess.check_output([exe,"-NoLogo","-NoProfile","-NonInteractive","-Command","$PSVersionTable.PSVersion.ToString()"],text=True).strip()

if __name__=="__main__":
    root=Path(__file__).resolve().parent
    manifest=json.loads((root/"search-records.json").read_text("utf8"))
    byid={x["task"]:x for x in manifest}
    if sys.argv[1:]==["--list"]:
        for item in manifest:print(item["task"],item["count"],"records",item["seconds"],"seconds on the test machine")
        sys.exit(0)
    if not sys.argv[1:]:sys.exit("Use --list, --all or one or more listed case names.")
    keys=list(byid) if sys.argv[1:]==["--all"] else sys.argv[1:]
    if not set(keys)<=set(byid):sys.exit("Unknown selection. Use --list.")
    exe=shutil.which("pwsh")
    if not exe:sys.exit("Install PowerShell 7.7 with pwsh on PATH first.")
    print("PowerShell",ps_version(exe),flush=True)
    for k in keys:
        expected=byid[k]
        keys0=input_names(k)
        names=keys0+[target_name(k)]
        data={f:(root/"evidence"/f).read_bytes() for f in names}
        for f in keys0:
            if digest(data[f])!=expected["inputs"][f]:raise ValueError(f+" changed")
        if digest(data[names[-1]])!=expected["reference_sha256"]:raise ValueError("Changed reference")
        print(k,action(k),flush=True)
        rec=compute(k,data,None,exe)
        for key in ("count","canonical","command","inputs","reference_sha256","exit","equal"):
            if rec[key]!=expected[key]:raise ValueError(k+" mismatch in "+key)
        print("Matched",rec["count"],"records",flush=True)
