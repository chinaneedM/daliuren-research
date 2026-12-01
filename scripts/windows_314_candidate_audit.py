"""Pre-promotion candidate inventory, not a final license/SBOM certification."""
import argparse
import json
import shutil
import ssl
import sys
import tkinter
from pathlib import Path
from scripts.windows_bundle_audit import is_microsoft_runtime, digest

SOURCE = Path(__file__).resolve().parents[1] / "docs" / "third-party" / "windows-314-candidate"
KNOWN = {"python314.dll","tcl90.dll","tk90.dll","libcrypto-3.dll","libssl-3.dll"}
REQUIRED = {"python314.dll","tcl90.dll","tk90.dll","daliuren-r1.exe"}


def prepare(bundle):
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
                p.suffix.lower() == ".exe" and p.name.lower() != "daliuren-r1.exe"):
            unknown.append(row)
    names = {Path(r["path"]).name.lower() for r in native}
    if REQUIRED - names:
        raise ValueError("Missing candidate runtime: " + repr(sorted(REQUIRED - names)))
    target = bundle / "THIRD-PARTY"
    shutil.copytree(SOURCE,target)
    installed = next((p for p in (Path(sys.base_prefix)/"LICENSE.txt",
                     Path(sys.base_prefix)/"LICENSE") if p.is_file()),None)
    if installed is None:
        raise ValueError("Missing installed CPython license")
    shutil.copy2(installed,target/"CPython-installed-license.txt")
    internal = bundle/"_internal"
    tk = internal/"_tk_data"/"license.terms"
    if not tk.is_file():
        raise ValueError("Missing installed Tk license")
    shutil.copy2(tk,target/"Tk-installed-license.terms")
    tz = internal/"tzdata-2025.2.dist-info"/"licenses"
    for rel,name in (("LICENSE","tzdata-LICENSE.txt"),
                     ("licenses/LICENSE_APACHE","tzdata-LICENSE_APACHE.txt")):
        shutil.copy2(tz/rel,target/name)
    report={"schema":"DLR_WINDOWS_314_CANDIDATE_INVENTORY_R1",
            "promotion_allowed":False,"python":sys.version.split()[0],"tcl":tcl,
            "openssl":ssl.OPENSSL_VERSION,"removed_microsoft_runtime":removed,
            "native_files":native,"unreviewed_native_files":unknown,
            "notices":[{"path":p.relative_to(bundle).as_posix(),"sha256":digest(p)}
                       for p in sorted(target.rglob("*")) if p.is_file()]}
    (bundle/"NATIVE-INVENTORY.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",
                                                encoding="utf-8")
    print("DLR_CANDIDATE_INVENTORY",len(native),len(removed),len(unknown))
    if unknown:
        print("DLR_CANDIDATE_UNREVIEWED",json.dumps(unknown))
    # A candidate is built/tested locally only. Unknown DLLs prohibit promotion,
    # not collection of diagnostic evidence in the private runner directory.


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--bundle",required=True,type=Path)
    prepare(p.parse_args().bundle)
