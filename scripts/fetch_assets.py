"""Download every original image listed in site/assets-manifest.json into site/.
Fails if any file is missing or is not a real image. usage: python3 -I scripts/fetch_assets.py site"""
import sys, json, os, urllib.request
root = sys.argv[1]
items = json.load(open(os.path.join(root, "assets-manifest.json")))
bad = []
for it in items:
    dest = os.path.join(root, it["path"]); os.makedirs(os.path.dirname(dest), exist_ok=True)
    req = urllib.request.Request(it["source"], headers={"User-Agent": "Mozilla/5.0 (site migration copy)"})
    data = urllib.request.urlopen(req, timeout=60).read()
    kind = "png" if data[:8] == b"\x89PNG\r\n\x1a\n" else "jpeg" if data[:3] == b"\xff\xd8\xff" else "webp" if data[8:12] == b"WEBP" else None
    print(it["path"], len(data), kind)
    if not kind: bad.append(it["path"]); continue
    open(dest, "wb").write(data)
if bad: sys.exit("not an image: " + ", ".join(bad))
