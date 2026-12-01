"""Validate the actual research ZIP without extracting or running its binaries."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
from zipfile import ZipFile
from scripts.windows_314_candidate_audit import REQUIRED
from scripts.windows_bundle_audit import is_microsoft_runtime

PREFIX = "Daliuren-R1/"
SCHEMA = "DLR_WINDOWS_314_RESEARCH_INVENTORY_R1"


def verify(path, commit):
    path = Path(path)
    with path.open("rb") as stream:
        actual = hashlib.file_digest(stream, "sha256").hexdigest()
    expected = Path(str(path)+".sha256").read_text(encoding="ascii").split()[0]
    if actual != expected:
        raise ValueError("ZIP SHA256 mismatch")
    with ZipFile(path) as archive:
        names = [entry.filename for entry in archive.infolist() if not entry.is_dir()]
        if len(names) != len({n.casefold() for n in names}):
            raise ValueError("Duplicate/case-colliding ZIP members")
        for name in names:
            if (not name.startswith(PREFIX) or "\\" in name or
                    any(part in {"..", "."} for part in name.split("/"))):
                raise ValueError("Unexpected ZIP path: "+name)
        def read(rel):
            return archive.read(PREFIX+rel)
        report = json.loads(read("NATIVE-INVENTORY.json"))
        if (report["schema"] != SCHEMA or report["build_kind"] != "SELF_USE_RESEARCH"
                or report["python"] != "3.14.10" or report["tcl"] != "9.0.4"
                or not report["openssl"].startswith("OpenSSL 3.5.9 ")
                or report["unreviewed_native_files"]):
            raise ValueError("Unexpected build inventory")
        manifest = read("BUILD-MANIFEST.txt").decode("utf-8-sig")
        lines = manifest.splitlines()
        if lines[:4] != ["Git commit:",commit,"Python:","Python 3.14.10"]:
            raise ValueError("Build commit or runtime mismatch")
        if "pyinstaller==6.22.3" not in manifest.lower() or "tzdata==2025.2" not in manifest.lower():
            raise ValueError("Build dependency mismatch")
        native = {n[len(PREFIX):] for n in names if PurePosixPath(n).suffix.lower()
                  in {".dll",".pyd",".exe"}}
        if {PurePosixPath(n).name.lower() for n in native} != REQUIRED or len(native)!=len(REQUIRED):
            raise ValueError("Native file set differs from approved set")
        if any(is_microsoft_runtime(PurePosixPath(n).name) for n in native):
            raise ValueError("Microsoft DLL unexpectedly shipped")
        listed = {row["path"] for row in report["native_files"]}
        notices = {n[len(PREFIX):] for n in names if n.startswith(PREFIX+"THIRD-PARTY/")}
        if listed != native or {row["path"] for row in report["notices"]} != notices:
            raise ValueError("ZIP file inventory differs from audit")
        if len(report["native_files"]) != len(native) or len(report["notices"]) != len(notices):
            raise ValueError("Duplicate inventory paths")
        for row in report["native_files"]+report["notices"]:
            data = read(row["path"])
            if hashlib.sha256(data).hexdigest() != row["sha256"] or (
                    "bytes" in row and row["bytes"] != len(data)):
                raise ValueError("ZIP member digest mismatch: "+row["path"])
        source=json.loads(read("THIRD-PARTY/SOURCES.json"))
        origin=source["tcltk_binary_origin"]["files"]
        rows=report["tcltk_binary_identity"]
        if len(rows)!=len(origin) or {PurePosixPath(r["path"]).name for r in rows}!=set(origin):
            raise ValueError("Incomplete Tcl/Tk origin inventory")
        def blob(data):
            return hashlib.sha1(b"blob "+str(len(data)).encode("ascii")+bytes([0])+data,
                                usedforsecurity=False).hexdigest()
        for row in rows:
            data=read(row["path"])
            expected=origin[PurePosixPath(row["path"]).name]
            if (not row["matches_upstream"] or blob(data)!=expected["git_blob"]
                    or len(data)!=expected["bytes"]):
                raise ValueError("Tcl/Tk binary origin mismatch")
        for name in ("Tcl-binary-license.terms","Tk-binary-license.terms"):
            expected=next(r["git_blob"] for r in source["sources"] if r["file"]==name)
            if blob(read("THIRD-PARTY/"+name))!=expected:
                raise ValueError("Tcl/Tk notice origin mismatch")
        for rel in ("README.txt","_internal/daliuren/data/naoj_solar_terms_2024_2027.csv",
                    "_internal/tzdata/zoneinfo/Asia/Shanghai"):
            if not read(rel):
                raise ValueError("Missing required resource: "+rel)
    result={"sha256":actual,"commit":commit,"native_files":len(native),"notices":len(notices),
            "removed_microsoft_runtime":len(report["removed_microsoft_runtime"])}
    print("DLR_RESEARCH_ZIP_VERIFIED",json.dumps(result,sort_keys=True))
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--zip",required=True,type=Path)
    p.add_argument("--commit",required=True)
    a=p.parse_args()
    verify(a.zip,a.commit)
