"""Screenshot the live site and this copy at phone and desktop widths and compare them pixel by pixel.
usage: python3 -I scripts/visual_check.py <live_url> <copy_url> <out_dir>"""
import sys, os, json
from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops
live, copy, out = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)
CASES = [("desktop", 1440, 900, False), ("phone", 390, 844, False), ("phone-menu", 390, 844, True)]
def shoot(page, url, path, menu):
    page.goto(url, wait_until="networkidle")
    page.wait_for_timeout(2000)
    h = page.evaluate("document.body.scrollHeight")
    for y in range(0, h, 300):  # trigger the scroll-in animations
        page.evaluate(f"window.scrollTo(0,{y})"); page.wait_for_timeout(120)
    page.evaluate("window.scrollTo(0,0)"); page.wait_for_timeout(1500)
    if menu:
        page.click("nav button"); page.wait_for_timeout(500)
        page.screenshot(path=path); return
    page.screenshot(path=path, full_page=True)
res = {}
with sync_playwright() as p:
    b = p.chromium.launch()
    for name, w, hgt, menu in CASES:
        for tag, url in (("live", live), ("copy", copy)):
            ctx = b.new_context(viewport={"width": w, "height": hgt}, device_scale_factor=1)
            pg = ctx.new_page(); shoot(pg, url, f"{out}/{name}-{tag}.png", menu); ctx.close()
        a, c = Image.open(f"{out}/{name}-live.png").convert("RGB"), Image.open(f"{out}/{name}-copy.png").convert("RGB")
        same_size = a.size == c.size
        if not same_size:
            W, H = max(a.width, c.width), max(a.height, c.height)
            a2 = Image.new("RGB", (W, H)); a2.paste(a); c2 = Image.new("RGB", (W, H)); c2.paste(c); a, c = a2, c2
        d = ImageChops.difference(a, c).convert("L").point(lambda v: 255 if v > 24 else 0)
        diff = sum(d.histogram()[255:]) / (d.width * d.height) * 100
        d.save(f"{out}/{name}-diff.png")
        res[name] = {"live_size": Image.open(f"{out}/{name}-live.png").size, "copy_size": Image.open(f"{out}/{name}-copy.png").size, "pixels_different_pct": round(diff, 3)}
    b.close()
json.dump(res, open(f"{out}/result.json", "w"), indent=2); print(json.dumps(res, indent=2))
