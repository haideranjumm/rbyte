"""Tell Bing and the other IndexNow search engines which pages changed.

Run by .github/workflows/indexnow.yml after the live site has been updated.
  python tools/indexnow.py                 submit every page in the sitemap
  python tools/indexnow.py --since <sha>   only pages that changed since that commit
  add --dry-run to print the pages without sending anything
"""
import argparse
import json
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
HOST = "xcode.li"
BASE = f"https://{HOST}"
ENDPOINT = "https://api.indexnow.org/indexnow"
UA = {"User-Agent": "indexnow-submit/1.0"}


def find_key():
    keys = [p.stem for p in DIST.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", p.stem)]
    if len(keys) != 1:
        sys.exit(f"expected one IndexNow key file in dist, found {len(keys)}")
    return keys[0]


def sitemap_urls():
    return re.findall(r"<loc>([^<]+)</loc>", (DIST / "sitemap.xml").read_text(encoding="utf-8"))


def changed_urls(since, key):
    """Changed or removed pages; every page on first setup or if the old commit is unknown."""
    r = subprocess.run(["git", "diff", "--name-only", "--no-renames", since, "HEAD", "--", "dist"],
                       cwd=ROOT, capture_output=True, text=True)
    if r.returncode != 0:
        print("previous commit not available, submitting every page")
        return sitemap_urls()
    files = r.stdout.split()
    if f"dist/{key}.txt" in files:
        print("new IndexNow key, submitting every page")
        return sitemap_urls()
    listed = set(sitemap_urls())
    urls = []
    for f in files:
        if not f.endswith("index.html") or f.startswith("dist/work/"):
            continue  # demo pages are noindex
        url = f"{BASE}/" + f[len("dist/"):-len("index.html")]
        if url in listed or not (ROOT / f).exists():
            urls.append(url)
    return urls


def fetch(url):
    """Body of the live page, None if it does not exist."""
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=15) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        return None if e.code == 404 else b""
    except (urllib.error.URLError, TimeoutError):
        return b""


def is_live(url):
    path = url[len(BASE) + 1:]
    f = DIST / (path + "index.html" if url.endswith("/") else path)
    body = fetch(url)
    if not f.exists():
        return body is None
    return body is not None and body.replace(b"\r\n", b"\n") == f.read_bytes().replace(b"\r\n", b"\n")


def wait_until_live(urls):
    """Vercel may still be deploying: wait until the live site serves exactly these files."""
    end = time.monotonic() + 600
    waiting = list(urls)
    while True:
        waiting = [u for u in waiting if not is_live(u)]
        if not waiting:
            print("live site is up to date")
            return
        if time.monotonic() > end:
            sys.exit("not live after 10 minutes, nothing submitted:\n  " + "\n  ".join(waiting))
        time.sleep(10)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--since")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    key = find_key()
    urls = changed_urls(a.since, key) if a.since else sitemap_urls()
    print(f"{len(urls)} page(s)", *urls, sep="\n  ")
    if a.dry_run or not urls:
        return
    wait_until_live([f"{BASE}/{key}.txt", *urls])
    body = json.dumps({"host": HOST, "key": key, "keyLocation": f"{BASE}/{key}.txt", "urlList": urls}).encode()
    req = urllib.request.Request(ENDPOINT, data=body, headers={**UA, "Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"IndexNow accepted the pages (HTTP {r.status})")
    except urllib.error.HTTPError as e:
        sys.exit(f"IndexNow refused: HTTP {e.code} {e.read().decode(errors='replace')[:500]}")


if __name__ == "__main__":
    main()
