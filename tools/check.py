"""Opens every page at seven screen sizes, then tries every link inside the site.
A clean run prints only the number checked and 'broken links set()'."""
from playwright.sync_api import sync_playwright
import os, threading, functools, http.server
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
S=http.server.ThreadingHTTPServer(('localhost',0),functools.partial(H,directory=R)); threading.Thread(target=S.serve_forever,daemon=True).start(); L=f'localhost:{S.server_port}/'
P=['','about/']+['services/'+s+'/' for s in os.listdir(R+'services')]+['blog/']+['blog/'+s+'/' for s in os.listdir(R+'blog') if s!='index.html']
with sync_playwright() as p:
    b=p.chromium.launch(); n=0; prob=[]
    for w,h in((320,640),(390,844),(768,1024),(1024,768),(1181,800),(1470,683),(1920,1080)):
        for u in P:
            g=b.new_page(viewport={'width':w,'height':h}); g.on('pageerror',lambda e:prob.append((w,u,str(e)))); g.on('response',lambda r:prob.append((w,u,r.status,r.url)) if r.status>=400 else None)
            g.goto('http://'+L+u); g.evaluate("document.querySelectorAll('[loading=lazy]').forEach(i=>i.loading='eager')"); g.wait_for_timeout(500)
            r=g.evaluate("""()=>({o:document.documentElement.scrollWidth-innerWidth,img:[...document.images].filter(i=>i.complete&&!i.naturalWidth).map(i=>i.src),clip:[...document.querySelectorAll('.btn,h1,h2,h3,.pt a,.tabs button,.sn')].filter(e=>e.offsetWidth&&e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).display!='inline').map(e=>e.textContent||e.id),out:[...document.querySelectorAll('h1 span,h2,p,.btn,.tabs button')].filter(e=>e.offsetWidth&&e.getBoundingClientRect().right>innerWidth+1).map(e=>e.textContent.slice(0,40))})""")
            if r['o']>0 or r['img'] or r['clip'] or r['out']: prob.append((w,u,r))
            n+=1; g.close()
    print(n,'checked'); [print(x) for x in prob]
    # links
    g=b.new_page(); miss=set()
    for u in P:
        g.goto('http://'+L+u)
        for l in g.evaluate("[...document.querySelectorAll('a[href]')].map(a=>a.href)"):
            if L in l:
                f=l.split(L)[1]; path,_,frag=f.partition('#'); path=path.split('?')[0]; q=R+path+('index.html' if path=='' or path.endswith('/') else '')
                if not os.path.exists(q) or (frag and f'id="{frag}"' not in open(q).read()): miss.add((u,l))
    print('broken links',miss)
