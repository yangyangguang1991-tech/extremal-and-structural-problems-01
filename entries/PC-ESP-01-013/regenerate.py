"""Rebuild selected rational witnesses in an empty directory. Requires highspy and numpy."""
from pathlib import Path
import argparse, hashlib, json, os, shutil, subprocess, sys, tempfile

here = Path(__file__).resolve().parent
def digest(data):
    return hashlib.sha256(data).hexdigest()

def check(yes, message):
    if not yes:
        raise ValueError(message)

def simple(s):
    check(s and Path(s).name == s and s not in (".", ".."), "Invalid filename")
    return s

def run(rec):
    out = simple(rec["file"])
    script = simple(rec["name"])
    check(script in rec["inputs"] and out not in rec["inputs"], "Unexpected dependency")
    ref = (here / "evidence" / out).read_bytes()
    check(digest(ref) == rec["reference_sha256"], out + " reference hash")
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        for name, sha in rec["inputs"].items():
            src = here / "evidence" / simple(name)
            check(digest(src.read_bytes()) == sha, name + " input hash")
            shutil.copyfile(src, work / name)
        env = dict(os.environ, TEMP=tmp, TMP=tmp, OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", OMP_NUM_THREADS="1")
        print("Generating", out, flush=True)
        subprocess.run([sys.executable, "-B", "-X", "utf8", script, *rec["arguments"]],
                       cwd=work, env=env, stdin=subprocess.DEVNULL, check=True)
        got = json.loads((work / out).read_bytes())
        check(got == json.loads(ref), out + " differs. Check the solver version and chosen basis.")
        canonical = json.dumps(got, sort_keys=True, separators=(",", ":")).encode()
        check(digest(canonical) == rec["reference_canonical"], out + " canonical hash")
        print("Matched", out, flush=True)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", help="one JSON filename, otherwise run all")
    opts = parser.parse_args()
    rows = json.loads((here / "regeneration.json").read_text(encoding="utf-8"))
    selected = [r for r in rows if not opts.file or opts.file == r["file"]]
    if not selected:
        parser.error("No matching certificate")
    for rec in selected:
        run(rec)
