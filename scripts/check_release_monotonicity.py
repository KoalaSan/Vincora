#!/usr/bin/env python3
"""Check that the next manually approved stable Vincora release is strictly newer."""
import argparse
import json
import re
import urllib.error
import urllib.parse
import urllib.request

REPO = "KoalaSan/Vincora"
PACKAGE = "es.koalasan.vincora"
API = "https://api.github.com/repos/" + REPO
TAG = re.compile(r"v\d+(?:\.\d+){1,3}")
HOSTS = {"api.github.com", "github.com", "objects.githubusercontent.com", "release-assets.githubusercontent.com"}

class SafeRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        parsed = urllib.parse.urlparse(newurl)
        if parsed.scheme != "https" or parsed.hostname not in HOSTS or parsed.username or parsed.password or parsed.port not in (None, 443):
            raise ValueError("Unexpected release asset redirect")
        return super().redirect_request(req, fp, code, msg, headers, newurl)

def fetch_json(url, *, missing=False):
    req = urllib.request.Request(url, headers={"User-Agent":"KoalaSan-Vincora-Release-Check","Accept":"application/json"})
    try:
        with urllib.request.build_opener(SafeRedirect()).open(req, timeout=30) as res:
            data = res.read(2*1024*1024 + 1)
            if len(data) > 2*1024*1024:
                raise ValueError("Release response too large")
            return json.loads(data)
    except urllib.error.HTTPError as error:
        if missing and error.code == 404:
            return None
        raise

def prior_code(release, metadata):
    current_tag = release["tag_name"]
    if not TAG.fullmatch(current_tag) or release.get("draft") or release.get("prerelease"):
        raise ValueError("Latest release is not a canonical stable version")
    if metadata.get("packageName") != PACKAGE or metadata.get("versionName") != current_tag[1:]:
        raise ValueError("Latest release metadata does not match Vincora/tag")
    code = metadata.get("versionCode")
    if type(code) is not int or code <= 0:
        raise ValueError("Latest release has invalid versionCode")
    name = metadata.get("apkName")
    digest = metadata.get("sha256")
    if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9._-]+\.apk", name) or not isinstance(digest, str) or not re.fullmatch(r"[a-fA-F0-9]{64}", digest):
        raise ValueError("Latest release metadata has invalid asset/hash")
    base = f"https://github.com/{REPO}/releases/download/{current_tag}/"
    for filename in ("update.json", name):
        matches = [a for a in release["assets"] if a.get("name") == filename and a.get("state") == "uploaded"]
        if len(matches) != 1 or matches[0].get("browser_download_url") != base + filename:
            raise ValueError("Latest stable release is missing a canonical asset")
    return code

def verify(tag, version_code, fetch=fetch_json):
    if not TAG.fullmatch(tag) or type(version_code) is not int or version_code <= 0:
        raise ValueError("Invalid stable version/tag")
    if fetch(f"{API}/releases/tags/{tag}", missing=True) is not None:
        raise ValueError("Release tag already exists; choose a fresh version")
    latest = fetch(f"{API}/releases/latest", missing=True)
    if latest is None:
        releases = fetch(f"{API}/releases?per_page=100")
        if not isinstance(releases, list) or any(not r.get("draft") and not r.get("prerelease") for r in releases):
            raise ValueError("Cannot establish the previous stable release")
        return None
    current_tag = latest.get("tag_name", "")
    if not TAG.fullmatch(current_tag):
        raise ValueError("Invalid latest tag")
    metadata_url = f"https://github.com/{REPO}/releases/download/{current_tag}/update.json"
    if not any(a.get("name") == "update.json" and a.get("state") == "uploaded" and a.get("browser_download_url") == metadata_url for a in latest.get("assets", [])):
        raise ValueError("Latest stable release does not have canonical update metadata")
    code = prior_code(latest, fetch(metadata_url))
    if version_code <= code:
        raise ValueError(f"Version code {version_code} must exceed existing stable code {code}")
    return code

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--tag", required=True)
    p.add_argument("--version-code", type=int, required=True)
    args = p.parse_args()
    previous = verify(args.tag, args.version_code)
    print("First stable release: no existing stable release." if previous is None else f"Stable version code increases from {previous} to {args.version_code}.")
