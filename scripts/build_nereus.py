"""Build a static copy of nereusllc.com from the rendered capture.
usage: python3 -I build_nereus.py <capture_dir> <out_dir>"""
import sys, re, os, json, shutil
cap, out = sys.argv[1], sys.argv[2]
B = "https://media.base44.com/images/public/69daa258e9aff30f68ca942e/"
LOGO = "84b88aa03_logo.png"
IMG = {  # original url -> local path
  B+LOGO+"/v1/fit/w_180,h_180/"+LOGO: "images/logo-180.png",
  B+LOGO+"/v1/fill/w_1200,h_630/"+LOGO: "images/logo-og-1200x630.png",
  B+LOGO+"/v1/fit/w_192,h_192/"+LOGO: "images/logo-192.png",
  B+LOGO+"/v1/fit/w_512,h_512/"+LOGO: "images/logo-512.png",
  B+LOGO: "images/"+LOGO,
}
for n in ["1a958c543_generated_801f1c9f.png","757fbc401_generated_892f1691.png","95f2dc772_generated_1d570192.png",
          "16edd4033_generated_9db5a0b5.png","b1c56b02e_generated_ee0a96d2.png","15c7d390a_generated_599082fa.png"]:
    IMG[B+n] = "images/"+n
SITE = "https://nereusllc.com"

def clean_head(head, title, canonical_path):
    head = re.sub(r'<script\b.*?</script>\s*', '', head, flags=re.S)       # base44 runtime, analytics, tracking
    head = re.sub(r'<meta content="on"[^>]*name="base44-[^"]*">\s*', '', head)
    head = re.sub(r'<link crossorigin="" href="[^"]*index-[^"]*\.css" rel="stylesheet">', '<link href="/assets/site.css" rel="stylesheet">', head)
    head = head.replace('href="https://nereusllc.com/manifest.json"', 'href="/manifest.json"')
    head = head.replace('type="image/svg+xml"', 'type="image/png"')  # file is a PNG
    return head

def localise(html):
    for u in sorted(IMG, key=len, reverse=True):
        html = html.replace(u, "/"+IMG[u] if False else IMG[u])
    return html

h = open(os.path.join(cap, "root.raw.html"), encoding="utf-8").read()
i = h.find("<body")
head, body = h[:i], h[i:]
head = clean_head(head, None, "/")
# images: favicon/og keep absolute URL form for og (crawlers need absolute) -> point at same domain
for u, p in IMG.items():
    head = head.replace(u, SITE + "/" + p if 'logo-og-' in p else "/" + p)
body = body.replace('href="https://nereusllc.com/#', 'href="#')
for u, p in IMG.items():
    body = body.replace('src="'+u+'"', 'src="/'+p+'"')

# motion elements, in DOM order, with the settings from the app bundle (framer-motion)
anims = [  # (mode, from-transform, duration, delay)
  ("load","translateY(20px)",.6,0),("load","translateY(30px)",.7,.15),("load","translateY(20px)",.6,.3),
  ("load","translateY(20px)",.6,.45),("load","none",.6,1),
  ("view","translateX(-30px)",.7,0),("view","translateX(30px)",.7,.15),("view","translateY(20px)",.6,0),
  ("view","translateY(30px)",.5,0),("view","translateY(30px)",.5,.1),("view","translateY(30px)",.5,.2),("view","translateY(30px)",.5,.3),
  ("view","translateY(20px)",.6,0),("view","translateY(20px)",.6,.15),
]
k = 0
def sub(m):
    global k
    mode, tf, d, dl = anims[k]; k += 1
    return 'style="opacity: 0; transform: %s;" data-anim="%s" data-dur="%s" data-delay="%s"' % (tf, mode, d, dl)
body = re.sub(r'style="opacity: 0;(?: transform: [^"]*;)?"', sub, body)
assert k == len(anims), k
# year is written by script like the original (new Date().getFullYear())
body = body.replace('<p class="font-body text-white/30 text-xs">© 2026 Nereus LLC.', '<p class="font-body text-white/30 text-xs">© <span data-year>2026</span> Nereus LLC.')
body = body.replace('<button class="md:hidden text-white">', '<button class="md:hidden text-white" aria-label="Menu" data-menu-toggle>')
body = body.replace('\n</body>', '<script src="/assets/site.js"></script>\n</body>')
body = re.sub(r'</div>\s*\n \n\n</body>', '</div>\n<script src="/assets/site.js"></script>\n</body>', body)
assert 'assets/site.js' in body
assert 'nereusllc.com' not in body.replace('@nereusllc.com','')
os.makedirs(out, exist_ok=True)
idx = (head+body).replace('href="/images/','href="images/').replace('src="/images/','src="images/').replace('"/assets/','"assets/').replace('href="/manifest.json"','href="manifest.json"')
open(os.path.join(out,"index.html"),"w",encoding="utf-8").write(idx)

# 404: the live site answers any other path with this page (HTTP 200, Base44 "Page Not Found")
nf_head = head.replace('<link href="https://nereusllc.com/" rel="canonical">', '')
nf_head = re.sub(r'<title>\s*Nereus LLC\s*</title>', '<title>\n   Nereus LLC\n  </title>', nf_head)
nf = nf_head + '''<body>
  <div id="root"><div class="min-h-screen flex items-center justify-center p-6 bg-slate-50"><div class="max-w-md w-full"><div class="text-center space-y-6"><div class="space-y-2"><h1 class="text-7xl font-light text-slate-300">404</h1><div class="h-0.5 w-16 bg-slate-200 mx-auto"></div></div><div class="space-y-3"><h2 class="text-2xl font-medium text-slate-800">Page Not Found</h2><p class="text-slate-600 leading-relaxed">The page <span class="font-medium text-slate-700" data-missing-page>""</span> could not be found in this application.</p></div><div class="pt-6"><button class="inline-flex items-center px-4 py-2 text-sm font-medium text-slate-700 bg-white border border-slate-200 rounded-lg hover:bg-slate-50 hover:border-slate-300 transition-colors duration-200 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-slate-500" data-go-home><svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6"></path></svg>Go Home</button></div></div></div></div></div>
<script src="/assets/site.js"></script>
</body></html>
'''
open(os.path.join(out,"404.html"),"w",encoding="utf-8").write(nf)

os.makedirs(os.path.join(out,"assets"), exist_ok=True)
shutil.copyfile(os.path.join(cap,"site.css.raw"), os.path.join(out,"assets","site.css"))
man = json.load(open(os.path.join(cap,"manifest.json")))
for ic in man["icons"]:
    ic["src"] = "/" + IMG[ic["src"]]
json.dump(man, open(os.path.join(out,"manifest.json"),"w"), indent=2)
json.dump([{"source": u, "path": p} for u, p in IMG.items()], open(os.path.join(out,"assets-manifest.json"),"w"), indent=2)
print("built", out)
for f in ("robots.txt", "sitemap.xml"):  # served unchanged, as on the live site
    if os.path.exists(os.path.join(cap, f)):
        shutil.copyfile(os.path.join(cap, f), os.path.join(out, f))
