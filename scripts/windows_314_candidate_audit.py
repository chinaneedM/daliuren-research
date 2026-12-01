"""Pre-promotion candidate inventory, not a final license/SBOM certification."""
import argparse
import hashlib
import json
import shutil
import ssl
import sys
import tkinter
from pathlib import Path
from scripts.windows_bundle_audit import is_microsoft_runtime, digest

SOURCE = Path(__file__).resolve().parents[1] / "docs" / "third-party" / "windows-314-candidate"
TCLTK_DLLS = {"tcl90.dll","tcl9tk90.dll","libtommath.dll","zlib1.dll"}
KNOWN = TCLTK_DLLS | {"python314.dll","libcrypto-3.dll","libssl-3.dll"}
# Exact native filename set observed in the successful 0037 candidate.
KNOWN_PYD = {"_bz2.pyd","_decimal.pyd","_hashlib.pyd","_lzma.pyd","_socket.pyd",
             "_ssl.pyd","_tkinter.pyd","_zoneinfo.pyd","_zstd.pyd","select.pyd",
             "unicodedata.pyd"}
REQUIRED = KNOWN | KNOWN_PYD | {"daliuren-r1.exe"}


def git_blob_id(path):
    data = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data,
                        usedforsecurity=False).hexdigest()


def tcltk_binary_check(bundle, origin):
    rows = []
    for name, expected in sorted(origin.items()):
        matches = [p for p in bundle.rglob("*") if p.is_file() and p.name.lower() == name]
        if len(matches) != 1:
            raise ValueError("Expected exactly one Tcl/Tk binary: " + name)
        path = matches[0]
        actual = git_blob_id(path)
        rows.append({"path":path.relative_to(bundle).as_posix(),"actual_git_blob":actual,
                     "expected_git_blob":expected["git_blob"],
                     "matches_upstream":actual == expected["git_blob"] and
                         path.stat().st_size == expected["bytes"]})
    return rows


def prepare(bundle, *, research_build=False):
    if sys.platform != "win32" or sys.version_info[:3] != (3,14,10):
        raise ValueError("Unexpected runtime version")
    tcl = tkinter.Tcl().eval("info patchlevel")
    if tcl != "9.0.4" or not ssl.OPENSSL_VERSION.startswith("OpenSSL 3.5.9 "):
        raise ValueError("Unexpected Tcl/OpenSSL versions: " + tcl + "/" + ssl.OPENSSL_VERSION)
    removed, native, unknown = [], [], []
    for p in sorted(bundle.rglob("*")):
        if not p.is_file() or p.suffix.lower() not in {".dll",".pyd",".exe"}:
            continue
        row = {"path":p.relative_to(bundle).as_posix(),"sha256":digest(p),"bytes":p.stat().st_size}
        if is_microsoft_runtime(p.name):
            removed.append(row)
            p.unlink()
            continue
        native.append(row)
        if (p.suffix.lower() == ".dll" and p.name.lower() not in KNOWN or
                p.suffix.lower() == ".pyd" and p.name.lower() not in KNOWN_PYD or
                p.suffix.lower() == ".exe" and p.name.lower() != "daliuren-r1.exe"):
            unknown.append(row)
    names = {Path(r["path"]).name.lower() for r in native}
    print("DLR_CANDIDATE_NATIVE_NAMES", json.dumps(sorted(names)))
    if REQUIRED - names or len(names) != len(native):
        raise ValueError("Missing or duplicate native runtime: " + repr(sorted(REQUIRED - names)))
    origin = json.loads((SOURCE / "SOURCES.json").read_text(encoding="utf-8"))
    tcltk_identity = tcltk_binary_check(bundle, origin["tcltk_binary_origin"]["files"])
    print("DLR_CANDIDATE_TCLTK_IDENTITY", json.dumps(tcltk_identity))
    if not all(row["matches_upstream"] for row in tcltk_identity):
        raise ValueError("Tcl/Tk binary identity does not match the licensed upstream build")
    if unknown:
        raise ValueError("Unreviewed candidate native dependencies: " + repr(unknown))
    target = bundle / "THIRD-PARTY"
    shutil.copytree(SOURCE,target)
    # Exact binary-distribution notices, not a Tk 8-specific data path.
    for name in ("Tcl-binary-license.terms", "Tk-binary-license.terms"):
        row = next(item for item in origin["sources"] if item["file"] == name)
        if git_blob_id(target/name) != row["git_blob"]:
            raise ValueError("Binary-distribution notice identity mismatch: " + name)
    installed = next((p for p in (Path(sys.base_prefix)/"LICENSE.txt",
                     Path(sys.base_prefix)/"LICENSE") if p.is_file()),None)
    if installed is None:
        raise ValueError("Missing installed CPython license")
    shutil.copy2(installed,target/"CPython-installed-license.txt")
    internal = bundle/"_internal"
    # Tk 9 packaging may exclude demos/ and their license copy. The original
    # amd64 distribution notices above are mandatory and exact; copy an installed
    # notice when present as supplementary evidence only.
    tk = internal/"_tk_data"/"license.terms"
    if tk.is_file():
        shutil.copy2(tk,target/"Tk-installed-license.terms")
    tz = internal/"tzdata-2025.2.dist-info"/"licenses"
    for rel,name in (("LICENSE","tzdata-LICENSE.txt"),
                     ("licenses/LICENSE_APACHE","tzdata-LICENSE_APACHE.txt")):
        shutil.copy2(tz/rel,target/name)
    for resource in (internal/"daliuren"/"data"/"naoj_solar_terms_2024_2027.csv",
                     internal/"tzdata"/"zoneinfo"/"Asia"/"Shanghai"):
        if not resource.is_file():
            raise ValueError("Missing required data resource: " + str(resource))
    report={"schema":("DLR_WINDOWS_314_RESEARCH_INVENTORY_R1" if research_build else
                      "DLR_WINDOWS_314_CANDIDATE_INVENTORY_R1"),
            "build_kind":"SELF_USE_RESEARCH" if research_build else "CANDIDATE",
            "promotion_allowed":False,"python":sys.version.split()[0],"tcl":tcl,
            "openssl":ssl.OPENSSL_VERSION,"removed_microsoft_runtime":removed,
            "native_files":native,"unreviewed_native_files":unknown,
            "tcltk_binary_identity":tcltk_identity,
            "notices":[{"path":p.relative_to(bundle).as_posix(),"sha256":digest(p)}
                       for p in sorted(target.rglob("*")) if p.is_file()]}
    (bundle/"NATIVE-INVENTORY.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",
                                                encoding="utf-8")
    print("DLR_CANDIDATE_INVENTORY",len(native),len(removed),len(unknown))
    # Candidate evidence remains separate from a public software package.
    # All identity/unknown-DLL gates must pass before frozen execution.


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--bundle",required=True,type=Path)
    prepare(p.parse_args().bundle)
