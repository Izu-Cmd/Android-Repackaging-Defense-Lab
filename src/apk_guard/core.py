from __future__ import annotations
import hashlib, zipfile
from pathlib import Path
from typing import Dict, List, Tuple
import xml.etree.ElementTree as ET

def sha256_file(path: str | Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def inspect_archive(path: str | Path) -> Dict[str, object]:
    path = Path(path)
    result: Dict[str, object] = {"file": str(path), "sha256": sha256_file(path)}
    try:
        with zipfile.ZipFile(path) as archive:
            names = archive.namelist()
            result.update(zip_valid=True, entry_count=len(names), has_manifest="AndroidManifest.xml" in names,
                          has_dex=any(name.endswith(".dex") for name in names),
                          has_signature_metadata=any(name.startswith("META-INF/") and name.upper().endswith((".RSA", ".DSA", ".EC")) for name in names), entries=names[:100])
    except (zipfile.BadZipFile, OSError) as exc:
        result.update(zip_valid=False, error=str(exc))
    return result

def _manifest_data(path: str | Path) -> Tuple[str, List[str]]:
    root = ET.parse(path).getroot()
    package_name = root.attrib.get("package", "(missing package attribute)")
    ns = "{http://schemas.android.com/apk/res/android}"
    perms = {e.attrib.get(ns+"name", "") for tag in ("uses-permission", "uses-permission-sdk-23") for e in root.findall(tag)}
    return package_name, sorted(p for p in perms if p)

def compare_manifests(original: str | Path, modified: str | Path) -> Dict[str, object]:
    op, orig = _manifest_data(original); mp, mod = _manifest_data(modified)
    return {"original_package":op,"modified_package":mp,"package_changed":op!=mp,
            "permissions_added":sorted(set(mod)-set(orig)),"permissions_removed":sorted(set(orig)-set(mod)),
            "original_permissions":orig,"modified_permissions":mod}
