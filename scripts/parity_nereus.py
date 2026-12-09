"""Compare live capture vs built page: visible text, links, images (src+alt), headings, title, meta.
usage: python3 -I parity_nereus.py <capture.html> <built.html>"""
import sys, re, json
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.text=[]; s.links=[]; s.imgs=[]; s.heads=[]; s.skip=0; s.h=None; s.title=''; s.intitle=False; s.meta={}
    def handle_starttag(s,t,a):
        a=dict(a)
        if t in('script','style'): s.skip+=1
        if t=='title': s.intitle=True
        if t=='a': s.links.append(a.get('href'))
        if t=='img': s.imgs.append((a.get('src'),a.get('alt')))
        if t in('h1','h2','h3','h4'): s.h=[t,'']
        if t=='meta' and (a.get('name') or a.get('property')): s.meta[a.get('name') or a.get('property')]=a.get('content')
    def handle_endtag(s,t):
        if t in('script','style'): s.skip-=1
        if t=='title': s.intitle=False
        if s.h and t==s.h[0]: s.heads.append((s.h[0],' '.join(s.h[1].split()))); s.h=None
    def handle_data(s,d):
        if s.intitle: s.title+=d
        if s.skip: return
        if d.strip(): s.text.append(' '.join(d.split()))
        if s.h: s.h[1]+=d
def parse(f):
    p=P(); p.feed(open(f,encoding='utf-8').read()); return p
a,b=parse(sys.argv[1]),parse(sys.argv[2])
norm=lambda h: (h or '').replace('https://nereusllc.com/#','#')
img_name=lambda u: (u or '').rsplit('/',1)[-1]
res={
 'title': ' '.join(a.title.split())==' '.join(b.title.split()),
 'text': ' '.join(a.text).split()==' '.join(b.text).split(),
 'headings': a.heads==b.heads,
 'links': [norm(x) for x in a.links]==b.links,
 'images': [(img_name(s),al) for s,al in a.imgs]==[(img_name(s),al) for s,al in b.imgs],
 'meta_text': all(a.meta.get(k)==b.meta.get(k) for k in a.meta if not k.startswith('base44') and 'image' not in k),
}
print(json.dumps(res)); print('words live/built:', len(' '.join(a.text).split()), len(' '.join(b.text).split()), 'links', len(a.links), len(b.links), 'imgs', len(a.imgs), len(b.imgs), 'headings', len(a.heads))
if not res['text']:
    import difflib; print('\n'.join(difflib.unified_diff(a.text,b.text,lineterm='')))
sys.exit(0 if all(res.values()) else 1)
