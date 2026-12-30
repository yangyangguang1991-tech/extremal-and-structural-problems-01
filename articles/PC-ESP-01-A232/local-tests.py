"""Extra interval check of the Gamma bound on a finer grid."""
from flint import arb
import sys, os, zipfile
from pathlib import Path
def verify():
    path = Path(__file__).resolve().parent / "code" / "gamma-bound.py"
    source = (zipfile.ZipFile(os.environ["ESP_REPOSITORY"]).read(
        "articles/PC-ESP-01-A232/code/gamma-bound.py")
        if os.environ.get("ESP_REPOSITORY") else path.read_bytes())
    sys.argv = [str(path), "--refine"]
    namespace = {"__name__": "refined"}
    exec(compile(source, str(path), "exec"), namespace)
    namespace["main"]()
if __name__=="__main__":
    verify()
