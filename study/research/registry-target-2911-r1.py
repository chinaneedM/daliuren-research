"""Read-only targeted registry replay; output only requested witness and candidate sources."""
import json
from pathlib import Path
from scripts.registry_compat import load_workspace
ROOT=Path(__file__).resolve().parents[2]
def inspect(root=ROOT):
    reg=load_workspace(root)
    ws=[w for w in reg["external_witnesses"] if w["id"]=="DLR-WIT-2838"]
    assert len(ws)==1
    sources={s["id"]:s for s in reg["entries"]}
    w=ws[0]
    return {"schema":"DLR-TARGET-BINDING-2911","witness":w,"sources":[
        {"id":i,"title":sources[i]["work_title"],"url":sources[i]["online_location"]}
        for i in dict.fromkeys((w["related_source"],"DLR-SRC-0019","DLR-SRC-0750"))]}
if __name__=="__main__":
    print(json.dumps(inspect(),ensure_ascii=False,separators=(",",":")))
