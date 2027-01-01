#!/usr/bin/env python3
"""Inspect release-variant APK, which cannot be distributed until persistently signed."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import zipfile

p = argparse.ArgumentParser()
p.add_argument("--apk", required=True, type=Path)
p.add_argument("--build-tools", required=True, type=Path)
p.add_argument("--output", required=True, type=Path)
a = p.parse_args()
gradle = (Path(__file__).resolve().parents[1] / "app/build.gradle.kts").read_text()
expected_code = int(re.search(r"^\s*versionCode\s*=\s*(\d+)\s*$", gradle, re.M).group(1))
expected_name = re.search(r'^\s*versionName\s*=\s*"([^"]+)"\s*$', gradle, re.M).group(1)
assert a.apk.is_file()
badging = subprocess.check_output([str(a.build_tools / "aapt2"),"dump","badging",str(a.apk)], text=True)
m = re.search(r"^package: name='([^']+)' versionCode='([^']+)' versionName='([^']+)'", badging, re.M)
assert m and m.group(1) == "es.koalasan.vincora", "Wrong production package"
assert int(m.group(2)) == expected_code and m.group(3) == expected_name, "APK version does not match Gradle"
assert not re.search(r"^application-debuggable(?:\s|$)", badging, re.M), "Release is debuggable"
assert re.search(r"^minSdkVersion:'34'$", badging, re.M) and re.search(r"^targetSdkVersion:'37'$", badging, re.M), "Unexpected SDK declarations"
assert "launchable-activity:" in badging, "No launcher entry"
with zipfile.ZipFile(a.apk) as archive:
    assert archive.testzip() is None, "Invalid APK archive"
    names = archive.namelist()
    assert "AndroidManifest.xml" in names and "classes.dex" in names
    assert not any(re.fullmatch(r"META-INF/.+\.(SF|RSA|DSA|EC)", n, re.I) for n in names), "Unexpected v1 signature in unsigned APK"
    with a.apk.open("rb") as fp:
        if archive.start_dir >= 16:
            fp.seek(archive.start_dir - 16)
            assert fp.read(16) != b"APK Sig Block 42", "Unexpected APK signing block"
verify = subprocess.run([str(a.build_tools / "apksigner"),"verify",str(a.apk)], capture_output=True)
assert verify.returncode != 0, "Unsigned build may not carry any active signature"
a.output.mkdir(exist_ok=True, parents=True)
name = f"Vincora-{expected_name}-UNSIGNED.apk"
artifact = a.output / name
shutil.copy2(a.apk, artifact)
with artifact.open("rb") as stream:
    digest = hashlib.file_digest(stream, "sha256").hexdigest()
metadata = {"packageName":m.group(1),"versionCode":expected_code,"versionName":expected_name,"apkName":name,"sha256":digest,"bytes":artifact.stat().st_size,"minSdk":34,"targetSdk":37,"signed":False,"installable":False,"status":"unsigned-production-validation-only"}
(a.output/"unsigned-validation.json").write_text(json.dumps(metadata,indent=2)+"\n")
(a.output/"apk-badging.txt").write_text(badging)
print(json.dumps(metadata,indent=2))
