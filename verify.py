"""Check an extracted volume or a single entry. Optional replays run local programs."""
from pathlib import Path, PurePosixPath
import tempfile, os, zipfile, io
import argparse, hashlib, json, re, shutil, subprocess, sys, unicodedata
from urllib.parse import unquote

root=Path(__file__).resolve().parent
def require(condition,detail):
    if not condition:
        raise ValueError(detail)
def load(name):
    return json.loads((root/name).read_text(encoding="utf-8"))
def sha(b):
    return hashlib.sha256(b).hexdigest()

def graph(v,c,files):
    fields={"entry_ids":"entries","article_ids":"articles","family_ids":"families","object_ids":"objects"}
    ids={item["id"]:k for k in fields.values() for item in c[k]}
    require(len({k.lower() for k in ids})==sum(len(c[k]) for k in fields.values()),"duplicate id")
    require(len(c["entries"])==v["entries"],"volume count")
    for field in ("catalog","entry_index","guide"):
        if field in v:
            require(v[field] in files,field)
    covered=set()
    for kind in fields.values():
        for item in c[kind]:
            i=item["id"]
            letter={"entries":"","families":"F","objects":"O","articles":"A"}[kind]
            require(re.fullmatch("PC-"+v["identifier"]+"-"+letter+"[0-9]{3,}",i) and item["title"],i)
            for f in ("path","code","pdf","tex","proof","article","references_path"):
                if f in item:
                    require(item[f] in files and ".." not in item[f].split("/") and not item[f].startswith("/"),(i,f))
            for field,link in item.get("extension",{}).items():
                require(link in files and ".." not in link.split("/"),(i,field))
            for f,k in fields.items():
                for x in item.get(f,[]):
                    require(ids.get(x)==k and x!=i,(i,x))
            if kind=="articles":
                require(item.get("contributions"),i)
                for x in item["contributions"]:
                    require(ids.get(x["entry_id"])=="entries" and x["result"],i)
                    covered.add(x["entry_id"])
            for s in item.get("sources",[]):
                require(s.get("url","").startswith("https://") and s.get("name"),i)
    require(covered=={i["id"] for i in c["entries"]},"entry without article")
    return len(ids)

def chars(t,name):
    bad=re.search(r"[\u2e80-\u2fff\u3000-\u303f\u3100-\u312f\u31c0-\u31ef\u3400-\u9fff\uf900-\ufaff\uff01-\uff60\U00020000-\U000323af\ufffd]",t)
    require(not bad,(name,"unexpected character",hex(ord(bad.group())) if bad else ""))
def links(name,txt,files):
    import posixpath
    n=0
    for x in re.findall(r"\[[^\]\n]*\]\(([^()\s]+)\)",txt):
        if x.startswith(("https://","http://","mailto:","#")):
            continue
        x=unquote(x).split("#")[0]
        path=posixpath.normpath(posixpath.join(posixpath.dirname(name),x))
        require(path in files,(name,x))
        n+=1
    return n
def replay_path(job, path):
    p = PurePosixPath(path)
    if not re.fullmatch(r"[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*", path) or any(x in {"", ".", ".."} for x in path.split("/")):
        raise ValueError("Invalid input path")
    if "input_root" not in job:
        require(p.parent == PurePosixPath(job["script"]).parent, path)
        return p.name
    base = PurePosixPath(job["input_root"])
    require(base == PurePosixPath(job["script"]).parent.parent and base.parent == PurePosixPath("articles"), path)
    require(p.is_relative_to(base) and p != base, path)
    return p.relative_to(base).as_posix()


def extra_checks(files,jobs):
    paths=set(files)
    for eid,arr in jobs.items():
        for j in arr:
            script=j["script"]
            require(script in paths and script.endswith((".cjs",".js",".py")),script)
            for key in ("expected","stdout_file","stderr_file"):
                if key in j:require(j[key] in paths,j[key])
            for p in j.get("inputs",[]):
                require(p in paths and replay_path(j,p),p)
            require(any(k in j for k in ("expected","sha256","stderr_sha256")),script)
def local():
    paths={}
    seen=set()
    for line in (root/"SHA256SUMS").read_text("ascii").splitlines():
        require(re.fullmatch("[0-9a-f]{64}  [A-Za-z0-9._/-]+",line),"invalid record")
        path=line[66:]
        require(path.casefold() not in seen and not {"",".",".."}.intersection(path.split("/")),path)
        paths[path]=line[:64]
        seen.add(path.casefold())
    require("sha256sums" not in seen,"recursive manifest")
    count=0
    for path,expected in paths.items():
        require(re.fullmatch("[A-Za-z0-9_./-]+",path) and ".." not in path.split("/") and not path.startswith("/"),path)
        source=(root/path).read_bytes()
        require(sha(source)==expected,path+" changed")
        if path.endswith(".pdf"):
            continue
        t=source.decode("utf-8-sig")
        chars(t,path)
        if path.endswith(".json"):
            json.loads(t)
        if path.endswith(".md"):
            count+=links(path,t,set(paths)|{"SHA256SUMS"})
    catalog=load("catalog.json")
    jobs=load("checks.json")
    records=graph(load("volume.json"),catalog,paths)
    require(set(jobs)=={e["id"] for e in catalog["entries"]},"replay register")
    extra_checks(paths,jobs)
    for kind,basename in (("entries","ENTRY"),("articles","ARTICLE"),("families","FAMILY"),("objects","OBJECT")):
        for item in catalog[kind]:
            name=kind+"/"+item["id"]+"/"+basename+".json"
            require(load(name)==item,name+" does not match catalog")
    for group in jobs.values():
        for job in group:
            if "script_sha256" in job:require(paths[job["script"]]==job["script_sha256"],job["script"])
            for f,key in (("stdout_file","sha256"),("stderr_file","stderr_sha256")):
                if f in job and key in job:require(paths[job[f]]==job[key],job[f])
    
    print("Verified",len(paths),"files,",records,"catalog records and",count,"local links.")
    print("These checks cover packaging and metadata. They do not certify mathematical claims.")

def replay(selected,only=None,each=False):
    jobs=load("checks.json")
    require(sys.flags.optimize==0,"Run Python with assertions enabled")
    require(selected=="all" or selected in jobs,"unknown entry")
    done=set()
    for eid,tests in jobs.items():
        if selected not in ("all",eid):continue
        for job in tests:
            f=root/job["script"]
            if only and f.name!=only:continue
            key=(sha(f.read_bytes()),tuple(job.get("args",[])),job.get("sha256"),job.get("stderr_sha256"),job.get("expected"),job.get("generated_file"),job.get("generated_sha256"),f.suffix,tuple((replay_path(job,p),sha((root/p).read_bytes())) for p in job.get("inputs",[])))
            if each:key=(eid,len(done),key)
            if key in done:continue
            done.add(key)
            if len({replay_path(job,p).casefold() for p in [job["script"]]+job.get("inputs",[])})!=1+len(job.get("inputs",[])):
                raise ValueError("Conflicting input names for "+f.name)
            cmd=([sys.executable,"-B"] if f.suffix==".py" else ["node","--v8-pool-size=1"])+[replay_path(job,job["script"])]+job.get("args",[])
            print(eid," ".join(cmd),flush=True)
            with tempfile.TemporaryDirectory() as tmp:
                work=Path(tmp)
                for p in [job["script"]]+job.get("inputs",[]):
                    target=work/replay_path(job,p)
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(root/p,target)
                r=subprocess.run(cmd,cwd=work,stdin=subprocess.DEVNULL,capture_output=True,env={**os.environ,"PYTHONUTF8":"1","PYTHONOPTIMIZE":"0","UV_THREADPOOL_SIZE":"1","TEMP":tmp,"TMP":tmp})
                if not r.returncode and "generated_file" in job:
                    outname=job["generated_file"]
                    require(Path(outname).name==outname and outname not in (".",".."),"Invalid name")
                    require(sha((work/outname).read_bytes().replace(b"\r\n",b"\n"))==job["generated_sha256"],f.name+" proof tree mismatch")
            if r.returncode:
                print(r.stderr.decode("utf8","replace")[:1500])
                raise RuntimeError(f.name+" exited with code "+str(r.returncode))
            if "expected" in job:
                require(json.loads(r.stdout)==load(job["expected"]),f.name+" JSON mismatch")
            if "sha256" in job:
                require(sha(r.stdout.replace(b"\r\n",b"\n"))==job["sha256"],f.name+" stdout mismatch")
            if "stderr_sha256" in job:
                require(sha(r.stderr.replace(b"\r\n",b"\n"))==job["stderr_sha256"],f.name+" stderr mismatch")
            print("  Matched",job.get("comparison","recorded output"),flush=True)
    if only and not done:raise ValueError("program unavailable in this selection")
    if not done:print("No replay is registered for this selection. See the paper and the local computation notes.")
    print(len(done),"occurrences checked." if each else "distinct checks completed.")
if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--replay",metavar="ENTRY",help="use a full entry ID or all")
    ap.add_argument("--program",help="restrict a replay to one exact script filename")
    ap.add_argument("--each",action="store_true",help="run repeated jobs independently")
    args=ap.parse_args()
    if args.each and not args.replay:ap.error("--each requires --replay")
    local()
    if args.program and not args.replay:ap.error("--program requires --replay")
    if args.replay:replay(args.replay,args.program,args.each)

