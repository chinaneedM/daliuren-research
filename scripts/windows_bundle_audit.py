"""Prepare auditable runtime notices, exclude Microsoft system binaries.

Specific to the pinned Windows CPython build. A native inventory is not a
complete SBOM and does not itself prove license compliance.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import ssl
import sys
import tkinter

REPO = Path(__file__).resolve().parents[1]
NOTICE_SOURCE = REPO / "docs" / "third-party" / "windows-r1"
NATIVE_SUFFIXES = {".dll", ".pyd", ".exe"}
KNOWN_DLLS = {"python311.dll", "tcl86t.dll", "tk86t.dll", "libcrypto-3.dll", "libssl-3.dll"}
REQUIRED = {"daliuren-r1.exe", "python311.dll", "tcl86t.dll", "tk86t.dll", "libcrypto-3.dll"}


def is_microsoft_runtime(name):
    name = name.lower()
    return name.endswith(".dll") and (
        name == "ucrtbase.dll" or
        name.startswith(("api-ms-win-", "ext-ms-win-", "vcruntime", "msvcp",
                         "msvcr", "concrt", "vccorlib"))
    )


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def native_inventory(bundle):
    native = []
    for p in sorted(bundle.rglob("*")):
        if not p.is_file() or p.suffix.lower() not in NATIVE_SUFFIXES:
            continue
        name = p.name.lower()
        if is_microsoft_runtime(name):
            raise ValueError("Microsoft runtime must not be shipped: " + name)
        if p.suffix.lower() == ".dll" and name not in KNOWN_DLLS:
            raise ValueError("Unreviewed DLL: " + name)
        if p.suffix.lower() == ".exe" and name != "daliuren-r1.exe":
            raise ValueError("Unreviewed executable: " + name)
        native.append({"path": p.relative_to(bundle).as_posix(), "sha256": digest(p),
                       "bytes": p.stat().st_size})
    names = {Path(row["path"]).name.lower() for row in native}
    if REQUIRED - names:
        raise ValueError("Missing required runtime: " + ", ".join(sorted(REQUIRED - names)))
    return native


def prepare(bundle):
    bundle = Path(bundle).resolve()
    if sys.platform != "win32" or sys.version_info[:3] != (3, 11, 9):
        raise ValueError("This notice set is bound to Windows CPython 3.11.9")
    tcl_version = tkinter.Tcl().eval("info patchlevel")
    if tcl_version != "8.6.12" or not ssl.OPENSSL_VERSION.startswith("OpenSSL 3.0.13 "):
        raise ValueError("Installed Tcl/OpenSSL version differs from pinned notice sources")
    # Only remove recognized runtime DLLs from the just-built bundle.
    removed = []
    for p in sorted(bundle.rglob("*")):
        if p.is_file() and is_microsoft_runtime(p.name):
            removed.append({"path": p.relative_to(bundle).as_posix(), "sha256": digest(p)})
            p.unlink()
    native = native_inventory(bundle)
    target = bundle / "THIRD-PARTY"
    shutil.copytree(NOTICE_SOURCE, target)
    installed = Path(sys.base_prefix) / "LICENSE.txt"
    if not installed.is_file():
        installed = Path(sys.base_prefix) / "LICENSE"
    if not installed.is_file():
        raise ValueError("Installed Python license missing")
    shutil.copy2(installed, target / "CPython-installed-license.txt")
    internal = bundle / "_internal"
    tk = internal / "_tk_data" / "license.terms"
    if not tk.is_file():
        raise ValueError("Installed Tk license missing")
    shutil.copy2(tk, target / "Tk-installed-license.terms")
    tz = internal / "tzdata-2025.2.dist-info" / "licenses"
    for rel, name in (("LICENSE", "tzdata-LICENSE.txt"),
                      ("licenses/LICENSE_APACHE", "tzdata-LICENSE_APACHE.txt")):
        src = tz / rel
        if not src.is_file():
            raise ValueError("Installed tzdata notice missing: " + rel)
        shutil.copy2(src, target / name)
    if not (internal / "daliuren" / "data" / "naoj_solar_terms_2024_2027.csv").is_file():
        raise ValueError("Solar term source data missing")
    report = {"schema": "DLR_WINDOWS_NATIVE_INVENTORY_R1",
              "python": sys.version.split()[0], "tcl": tcl_version,
              "openssl": ssl.OPENSSL_VERSION,
              "removed_microsoft_runtime": removed, "native_files": native,
              "notices": [{"path": p.relative_to(bundle).as_posix(), "sha256": digest(p)}
                          for p in sorted(target.rglob("*")) if p.is_file()]}
    (bundle / "NATIVE-INVENTORY.json").write_text(json.dumps(report, ensure_ascii=False,
        indent=2) + "\n", encoding="utf-8")
    print("DLR_WINDOWS_NOTICE_INVENTORY_OK", len(native), len(removed), len(report["notices"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--bundle", required=True, type=Path)
    prepare(parser.parse_args().bundle)
