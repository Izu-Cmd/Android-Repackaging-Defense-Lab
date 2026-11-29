from pathlib import Path
import zipfile
from apk_guard.core import inspect_archive, compare_manifests


def test_inspect_zip_fixture(tmp_path: Path):
    apk = tmp_path / "fixture.apk"
    with zipfile.ZipFile(apk, "w") as z:
        z.writestr("AndroidManifest.xml", "fixture")
        z.writestr("classes.dex", "fixture")
    report = inspect_archive(apk)
    assert report["zip_valid"] is True
    assert report["has_manifest"] is True
    assert report["has_dex"] is True


def test_manifest_permission_diff(tmp_path: Path):
    original = tmp_path / "original.xml"
    modified = tmp_path / "modified.xml"
    original.write_text('<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="demo.app"><uses-permission android:name="android.permission.INTERNET"/></manifest>', encoding="utf-8")
    modified.write_text('<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="demo.app"><uses-permission android:name="android.permission.INTERNET"/><uses-permission android:name="android.permission.RECORD_AUDIO"/></manifest>', encoding="utf-8")
    report = compare_manifests(original, modified)
    assert report["permissions_added"] == ["android.permission.RECORD_AUDIO"]
    assert report["package_changed"] is False
