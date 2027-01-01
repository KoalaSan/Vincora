#!/usr/bin/env python3
"""Verify a persistent-key signed Vincora candidate and emit update.json; never publish."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

parser = argparse.ArgumentParser()
parser.add_argument("--apk", required=True, type=Path)
parser.add_argument("--build-tools", required=True, type=Path)
parser.add_argument("--tag", required=True)
parser.add_argument("--version-code", type=int, required=True)
parser.add_argument("--signer-sha256", required=True)
args = parser.parse_args()
assert re.fullmatch(r"v\d+(?:\.\d+){1,3}", args.tag), "Expected a stable version tag"
assert args.version_code > 0, "Invalid version code"
pin = args.signer_sha256.replace(":", "").lower()
assert re.fullmatch(r"[a-f0-9]{64}", pin), "Configure the persistent release certificate SHA-256 pin"
expected_name = args.tag[1:]
assert args.apk.name == f"Vincora-{expected_name}.apk", "Unexpected APK filename"
tools = args.build_tools

def run(name, *values):
    return subprocess.check_output([str(tools / name), *map(str, values)], text=True)

badging = run("aapt2", "dump", "badging", args.apk)
match = re.search(r"^package: name='([^']+)' versionCode='([^']+)' versionName='([^']+)'", badging, re.M)
assert match, "APK missing Android package metadata"
package, code, name = match.groups()
assert package == "es.koalasan.vincora", "Only the stable Vincora package can become a release candidate"
assert int(code) == args.version_code and name == expected_name, "Tag or version code does not match APK"
assert not re.search(r"^application-debuggable(?:\s|$)", badging, re.M), "Debuggable APK is not a release candidate"
assert re.search(r"^minSdkVersion:'34'$", badging, re.M), "Unexpected minimum SDK"
assert re.search(r"^targetSdkVersion:'37'$", badging, re.M), "Unexpected target SDK"

# The command must succeed and every current APK signer must equal the persistent certificate.
certificate = run("apksigner", "verify", "--print-certs", args.apk)
signers = set(re.findall(r"certificate SHA-256 digest:\s*([0-9a-fA-F]{64})", certificate))
assert {s.lower() for s in signers} == {pin}, "APK does not match the persistent release certificate"
assert "CN=Android Debug" not in certificate, "Default Android debug key cannot sign a candidate"
run("zipalign", "-c", "-P", "16", "4", args.apk)

h = hashlib.sha256()
with args.apk.open("rb") as stream:
    for block in iter(lambda: stream.read(1024 * 1024), b""):
        h.update(block)
manifest = {
    "packageName": package,
    "versionCode": int(code),
    "versionName": name,
    "apkName": args.apk.name,
    "sha256": h.hexdigest()
}
(args.apk.parent / "update.json").write_text(json.dumps(manifest, indent=2) + "\n")
(args.apk.parent / "signer-verification.txt").write_text(certificate)
print(json.dumps(manifest, indent=2))
