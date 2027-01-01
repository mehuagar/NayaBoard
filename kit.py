"""Phataphat slide kit. Import this, build slides with pg(), street(), shot(), foot(), then call render().
Example: render({"wk1-tue":[pg(I,W,"<h1 style=font-size:120px>Hello</h1>"+foot(W,O))]}, "/tmp/out")"""
import json,re,sys
from playwright.sync_api import sync_playwright
import os
K=os.path.dirname(os.path.abspath(__file__))+'/'  # this folder
R=os.environ.get('SITE','/home/claude/phataphat/').rstrip('/')+'/'  # a clone of the main branch, for website screenshots in img/
L=json.load(open(K+'assets/logo.json'))['logo']
def logo(c1,c2,h,st=''): return L.replace('#3a0716','@1').replace('#ff4a1c','@2').replace('@1',c1).replace('@2',c2).replace('<svg ',f'<svg style="height:{h}px;display:block;{st}" ',1)
MK=open(K+'assets/mark.svg').read()
I,O,W,B,S='#1b0f4d','#ff5527','#ffffff','#f4f1fc','#5b5377'
css=f'''<!doctype html><meta charset=utf-8><style>@font-face{{font-family:M;src:url(file://{K}assets/mona-sans.woff2);font-weight:200 900;font-stretch:75% 125%}}@font-face{{font-family:F;src:url(file://{K}assets/figtree.woff2);font-weight:300 900}}@font-face{{font-family:D;src:url(file://{K}assets/mukta-devanagari-800-normal.woff2)}}@font-face{{font-family:An;src:url(file://{K}assets/anybody.woff2);font-weight:100 900;font-stretch:50% 150%}}
*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1350px;overflow:hidden;font-family:F;color:{I};-webkit-font-smoothing:antialiased;position:relative}}.p{{position:absolute;inset:0;padding:84px 90px;overflow:hidden}}h1{{font-family:M;font-weight:800;font-stretch:104%;letter-spacing:-.042em;line-height:.98;text-wrap:balance}}p{{font-size:42px;line-height:1.42;text-wrap:pretty}}.r{{display:flex;align-items:center}}.ft{{position:absolute;left:90px;right:90px;bottom:80px;display:flex;justify-content:space-between;align-items:center;font-size:32px;font-weight:600}}</style>'''
foot=lambda c,c2,t='':f'<div class="ft" style="color:{c}">{logo(c,c2,54)}<span>{t}</span></div>'
pg=lambda bg,c,x:f'<div class="p" style="background:{bg};color:{c}">{x}</div>'
def street(on,top,site='elara-long',sign='Your shop',win=None,bottom=''):
    o='open' if on else 'shut'; s=f'<img src="file://{K}assets/shop-{o}.jpg" style="position:absolute;inset:0;width:1080px;height:1350px">'
    if on:
        inner=win or f'<img src="{R}img/{site}.webp" style="width:100%;display:block">'
        s+=f'<div style="position:absolute;left:11.44%;top:36.333%;width:77.121%;height:37.065%;overflow:hidden;background:#fff">{inner}<i style="position:absolute;inset:0;box-shadow:inset 0 0 60px #ffb27a59"></i></div><div style="position:absolute;left:7.45%;top:25.58%;width:85.1%;height:7.2%;display:grid;place-items:center;color:#fff;font-family:M;font-weight:800;font-stretch:115%;font-size:{min(62,62*17/max(len(sign),1)):.0f}px;letter-spacing:-.015em;text-shadow:0 0 6px #fff,0 0 26px #ff8fc0,0 0 66px #ff4f9a">{sign}</div>'
    return s+f'<div style="position:absolute;left:84px;right:84px;top:70px;color:#fff">{top}</div>{bottom}'
def shot(img,w,h,url,st=''): return f'<div style="width:{w}px;background:#fff;border-radius:22px;overflow:hidden;box-shadow:0 50px 90px -30px #0009;{st}"><div class="r" style="height:58px;background:#f3f1f6;padding:0 24px;gap:12px;font-size:24px;color:#5b5560"><i style="width:16px;height:16px;border-radius:50%;background:#d3cdd8"></i><i style="width:16px;height:16px;border-radius:50%;background:#d3cdd8"></i><i style="width:16px;height:16px;border-radius:50%;background:#d3cdd8;margin-right:14px"></i>{url}</div><div style="height:{h}px;overflow:hidden"><img src="{R}img/{img}.webp" style="width:100%;display:block"></div></div>'

# ---- stories: 1080x1920. Keep words out of the top 250 px and bottom 260 px, where Instagram puts its own buttons.
def story(bg,c,x,t='',c2=O):
    """Plain coloured story frame with the logo and an optional short note t at the foot."""
    return f'<div class="p" style="background:{bg};color:{c};padding:270px 90px 290px">{x}<div class="ft" style="bottom:270px;color:{c}">{logo(c,c2,58)}<span style="font-size:38px">{t}</span></div></div>'
def sstreet(on,top,sign='',win='',shut='',bottom=''):
    """The 3D shop at story height. top: headline. win: what is inside the open window. shut: what is over the closed shutter."""
    o='open' if on else 'shut'; s=f'<img src="file://{K}assets/story-shop-{o}.jpg" style="position:absolute;inset:0;width:1080px;height:1920px">'
    if on: s+=f'<div style="position:absolute;left:11.44%;top:40.39%;width:77.121%;height:26.061%;overflow:hidden;background:#fff6ee">{win}<i style="position:absolute;inset:0;box-shadow:inset 0 0 60px #ffb27a59"></i></div><div style="position:absolute;left:7.45%;top:32.83%;width:85.1%;height:5.06%;display:grid;place-items:center;color:#fff;font-family:M;font-weight:800;font-stretch:115%;font-size:{min(62,62*17/max(len(sign),1)):.0f}px;letter-spacing:-.015em;text-shadow:0 0 6px #fff,0 0 26px #ff8fc0,0 0 66px #ff4f9a">{sign}</div>'
    else: s+=f'<div style="position:absolute;left:11.44%;top:40.39%;width:77.121%;height:26.061%">{shut}</div>'
    return s+f'<div style="position:absolute;left:84px;right:84px;top:265px;color:#fff">{top}</div><div style="position:absolute;left:84px;right:84px;bottom:290px;text-align:center">{bottom}</div>'
def render(posts, out, h=1350):
    """posts: {name: [slide html, ...]}. Writes out/name-1.jpg ... at 1080x1350; pass h=1920 for stories. Prints any slide whose text runs off the page."""
    os.makedirs(out,exist_ok=True)
    with sync_playwright() as p:
        b=p.chromium.launch()
        for k,sl in posts.items():
            for i,x in enumerate(sl,1):
                t=os.path.join(out,'_p.html'); open(t,'w').write(css.replace('height:1350px',f'height:{h}px')+x)
                g=b.new_page(viewport={'width':1080,'height':h}); g.goto('file://'+t); g.wait_for_timeout(300)
                bad=g.evaluate("[...document.querySelectorAll('h1,p,span')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&(r.right>1040||r.left<40||r.bottom>H-40)}).map(e=>e.textContent.slice(0,40))".replace('H-40',str(h-40)))
                if bad: print('CHECK',k,i,bad)
                g.screenshot(path=f'{out}/{k}-{i}.jpg',type='jpeg',quality=92); g.close()
        b.close(); os.remove(t)
