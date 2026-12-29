"""Read-only targeted registry replay from exact HEAD; emit only selected records."""
import json
import subprocess
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0,str(ROOT))
from scripts.registry_compat import load_pinned

def inspect(root=ROOT):
    def git(*args):
        return subprocess.check_output(["git","--no-replace-objects","-C",str(root),*args])
    head=git("rev-parse","HEAD").decode("ascii").strip()
    tree=git("rev-parse",head+"^{tree}").decode("ascii").strip()
    manifest, _, reg, bindings=load_pinned(git,head)
    ws=[w for w in reg["external_witnesses"] if w["id"]=="DLR-WIT-2838"]
    assert len(ws)==1
    sources={s["id"]:s for s in reg["entries"]}
    w=ws[0]
    return {"schema":"DLR-TARGET-BINDING-2911","head":head,"tree":tree,
        "chain_tip":manifest["chain_tip"],"bindings":len(bindings),"witness":w,"sources":[
        {"id":i,"title":sources[i]["work_title"],"url":sources[i]["online_location"]}
        for i in dict.fromkeys((w["related_source"],"DLR-SRC-0019","DLR-SRC-0750"))]}
if __name__=="__main__":
    print(json.dumps(inspect(),ensure_ascii=False,separators=(",",":")))
