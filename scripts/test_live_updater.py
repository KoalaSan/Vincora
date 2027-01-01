#!/usr/bin/env python3
"""Exercise the real app and real public release using a disposable Android emulator."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import time
import xml.etree.ElementTree as ET

PACKAGE = "es.koalasan.vincora"
TAG = "v0.1.0"
BASE = f"https://github.com/KoalaSan/Vincora/releases/download/{TAG}/"
REPORT = Path("live-updater-report.json")


def preflight(directory):
    release = json.loads((directory / "release.json").read_text())
    manifest = json.loads((directory / "update.json").read_text())
    assert release["tag_name"] == TAG and not release["draft"] and not release["prerelease"]
    assert manifest["packageName"] == PACKAGE
    assert manifest["versionCode"] == 6 and manifest["versionName"] == "0.1.0"
    assert manifest["apkName"] == "Vincora-0.1.0.apk"
    assert re.fullmatch(r"[a-f0-9]{64}", manifest["sha256"])
    assets = release["assets"]
    for name in ("update.json", manifest["apkName"]):
        matches = [a for a in assets if a["name"] == name and a["state"] == "uploaded"]
        assert len(matches) == 1
        assert matches[0]["browser_download_url"] == BASE + name
        if name == manifest["apkName"]:
            assert matches[0]["digest"] == "sha256:" + manifest["sha256"]
    return manifest


def adb(*args, timeout=30):
    # No raw UI, diagnostics or logcat are output or uploaded.
    return subprocess.check_output(["adb", *args], stderr=subprocess.STDOUT, text=True, timeout=timeout)


def wait_until(fn, timeout, context):
    until = time.monotonic() + timeout
    while time.monotonic() < until:
        try:
            result = fn()
            if result:
                return result
        except (ET.ParseError, subprocess.SubprocessError):
            pass
        time.sleep(2)
    raise RuntimeError(f"Timed out: {context}")


def nodes():
    adb("shell", "uiautomator", "dump", "/sdcard/vincora-ui.xml", timeout=20)
    return list(ET.fromstring(adb("shell", "cat", "/sdcard/vincora-ui.xml")).iter("node"))


def find_text(strings):
    return next((n for n in nodes() if n.get("text", "").strip().casefold() in
                 {s.casefold() for s in strings} and n.get("enabled") == "true"), None)


def tap(node):
    x1, y1, x2, y2 = map(int, re.findall(r"\d+", node["bounds"] if isinstance(node, dict) else node.attrib["bounds"]))
    assert x2 > x1 and y2 > y1
    adb("shell", "input", "tap", str((x1+x2)//2), str((y1+y2)//2))


def expect(*strings, timeout=90):
    return wait_until(lambda: find_text(strings), timeout, strings[0])


def version_is(code):
    output = adb("shell", "dumpsys", "package", PACKAGE)
    return bool(re.search(rf"\bversionCode={code}\b", output))


def device(directory, build_tools):
    report = {"test": "production-real-github-update", "package": PACKAGE,
              "fromVersion": 5, "toVersion": 6, "result": "failed", "steps": []}
    def progress(step):
        report["steps"].append(step)
        REPORT.write_text(json.dumps(report, indent=2) + "\n")
        print(step, flush=True)

    try:
        manifest = preflight(directory)
        progress("published release metadata and HTTPS asset identity verified")
        assert "Success" in adb("install", "-g", str(directory / "previous" / "Vincora-0.0.9.apk"), timeout=120)
        assert version_is(5)
        progress("older non-debuggable production APK installed")
        # Simulate the owner's explicit per-source permission in Android Settings on this disposable emulator.
        # Do not use appops set, replace package installer, root or bypass signature validation.
        adb("shell", "am", "start", "-a", "android.settings.MANAGE_UNKNOWN_APP_SOURCES",
            "-d", f"package:{PACKAGE}")
        tap(expect("Allow from this source", "Autorizar de esta fuente", "Permitir desde esta fuente"))
        def permission_granted():
            result = adb("shell", "appops", "get", PACKAGE, "REQUEST_INSTALL_PACKAGES")
            return bool(re.search(r"REQUEST_INSTALL_PACKAGES:\s*allow\b", result))
        wait_until(permission_granted, 30, "per-source install permission")
        progress("Android per-source installation consent granted through Settings")
        adb("shell", "input", "keyevent", "3")
        adb("shell", "am", "start", "-a", "android.intent.action.MAIN",
            "-c", "android.intent.category.LAUNCHER", "-n", f"{PACKAGE}/sh.hnet.contacts.MainActivity")
        expect("Update available", "Nueva actualización", timeout=120)
        progress("actual application recognized newer GitHub version and prompted")
        tap(expect("Download", "Descargar"))
        expect("Update verified", "Actualización verificada", timeout=180)
        progress("actual app downloaded and verified size, SHA-256, package, version and signer")
        tap(expect("Install", "Instalar"))
        # Expect Android's package installer, and explicitly click its own update confirmation.
        def installer_confirmation():
            for n in nodes():
                package = n.get("package", "")
                if ("packageinstaller" in package or "permissioncontroller" in package) and n.get("enabled") == "true":
                    if n.get("text", "").strip().casefold() in {"update", "install", "actualizar", "instalar"}:
                        return n
            return None
        tap(wait_until(installer_confirmation, 90, "Android package installer confirmation"))
        wait_until(lambda: version_is(6), 120, "updated installed package")
        progress("Android package installer completed in-place update to versionCode 6")
        path = adb("shell", "pm", "path", PACKAGE).strip().splitlines()
        assert len(path) == 1 and path[0].startswith("package:")
        installed = directory / "installed.apk"
        adb("pull", path[0].removeprefix("package:"), str(installed), timeout=90)
        digest = hashlib.sha256(installed.read_bytes()).hexdigest()
        assert digest == manifest["sha256"], "Installed APK is not the published release asset"
        pin = os.environ["SIGNER_PIN"].replace(":", "").lower()
        assert re.fullmatch(r"[a-f0-9]{64}", pin)
        cert = subprocess.check_output([str(build_tools / "apksigner"), "verify", "--print-certs", str(installed)], text=True)
        assert {s.lower() for s in re.findall(r"certificate SHA-256 digest:\s*([0-9a-fA-F]{64})", cert)} == {pin}
        report["installedSha256"] = digest
        progress("installed base APK matches GitHub asset SHA-256 and persistent signing identity")
        report["result"] = "passed"
    finally:
        REPORT.write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("preflight", "device"))
    parser.add_argument("directory", type=Path)
    parser.add_argument("--build-tools", type=Path)
    args = parser.parse_args()
    if args.phase == "preflight":
        preflight(args.directory)
        print("Exact public stable release verified")
    else:
        assert args.build_tools is not None
        device(args.directory, args.build_tools)
