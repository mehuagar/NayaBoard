import json,re,sys
from playwright.sync_api import sync_playwright
R='/home/claude/phataphat/'; HB='/tmp/hb/out/'
L=json.load(open('/tmp/lg/logo.json'))['logo']
def logo(c1,c2,h,st=''): return L.replace('#3a0716','@1').replace('#ff4a1c','@2').replace('@1',c1).replace('@2',c2).replace('<svg ',f'<svg style="height:{h}px;display:block;{st}" ',1)
MK=open(R+'img/mark.svg').read()
I,O,W,B,S='#1b0f4d','#ff5527','#ffffff','#f4f1fc','#5b5377'
css=f'''<!doctype html><meta charset=utf-8><style>@font-face{{font-family:M;src:url(file://{R}fonts/mona-sans.woff2);font-weight:200 900;font-stretch:75% 125%}}@font-face{{font-family:F;src:url(file://{R}fonts/figtree.woff2);font-weight:300 900}}@font-face{{font-family:D;src:url(/tmp/ig/mukta/package/files/mukta-devanagari-800-normal.woff2)}}@font-face{{font-family:An;src:url(file://{R}fonts/anybody.woff2);font-weight:100 900;font-stretch:50% 150%}}
*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1350px;overflow:hidden;font-family:F;color:{I};-webkit-font-smoothing:antialiased;position:relative}}.p{{position:absolute;inset:0;padding:84px 90px;overflow:hidden}}h1{{font-family:M;font-weight:800;font-stretch:104%;letter-spacing:-.042em;line-height:.98;text-wrap:balance}}p{{font-size:42px;line-height:1.42;text-wrap:pretty}}.r{{display:flex;align-items:center}}.ft{{position:absolute;left:90px;right:90px;bottom:80px;display:flex;justify-content:space-between;align-items:center;font-size:32px;font-weight:600}}</style>'''
foot=lambda c,c2,t='':f'<div class="ft" style="color:{c}">{logo(c,c2,54)}<span>{t}</span></div>'
pg=lambda bg,c,x:f'<div class="p" style="background:{bg};color:{c}">{x}</div>'
def street(on,top,site='elara-long',sign='Your shop',win=None,bottom=''):
    o='on' if on else 'off'; s=f'<img src="/tmp/ig/p-{o}.png" style="position:absolute;inset:0;width:1080px;height:1350px">'
    if on:
        inner=win or f'<img src="{R}img/{site}.webp" style="width:100%;display:block">'
        s+=f'<div style="position:absolute;left:11.44%;top:36.333%;width:77.121%;height:37.065%;overflow:hidden;background:#fff">{inner}<i style="position:absolute;inset:0;box-shadow:inset 0 0 60px #ffb27a59"></i></div><div style="position:absolute;left:7.45%;top:25.58%;width:85.1%;height:7.2%;display:grid;place-items:center;color:#fff;font-family:M;font-weight:800;font-stretch:115%;font-size:{min(62,62*17/max(len(sign),1)):.0f}px;letter-spacing:-.015em;text-shadow:0 0 6px #fff,0 0 26px #ff8fc0,0 0 66px #ff4f9a">{sign}</div>'
    return s+f'<div style="position:absolute;left:84px;right:84px;top:70px;color:#fff">{top}</div>{bottom}'
def shot(img,w,h,url,st=''): return f'<div style="width:{w}px;background:#fff;border-radius:22px;overflow:hidden;box-shadow:0 50px 90px -30px #0009;{st}"><div class="r" style="height:58px;background:#f3f1f6;padding:0 24px;gap:12px;font-size:24px;color:#5b5560"><i style="width:16px;height:16px;border-radius:50%;background:#d3cdd8"></i><i style="width:16px;height:16px;border-radius:50%;background:#d3cdd8"></i><i style="width:16px;height:16px;border-radius:50%;background:#d3cdd8;margin-right:14px"></i>{url}</div><div style="height:{h}px;overflow:hidden"><img src="{R}img/{img}.webp" style="width:100%;display:block"></div></div>'
P={}
# 1 launch: swipe opens the shop
P['01']=[street(0,'<h1 style="font-size:104px">9:47 pm.<br>Your shop is shut.</h1>',bottom=f'<div style="position:absolute;left:0;right:0;bottom:96px;text-align:center;color:#fff;font-weight:600;font-size:40px">Swipe to open it</div>'),
 street(1,'<h1 style="font-size:104px">Your website<br>isn’t.</h1>'),
 pg(O,I,f'<h1 style="font-size:128px;margin-top:20px">We build websites for local businesses.</h1><p style="font-size:48px;margin-top:50px;max-width:800px">Your first draft is ready in 48 hours. The price is fixed before we start.</p>{foot(I,W,"Link in bio")}')]
# 2 who we are
li=lambda a:''.join(f'<div style="font-family:M;font-weight:750;font-size:78px;letter-spacing:-.04em;line-height:1;padding:27px 0;border-top:3px solid #ffffff33">{x}</div>' for x in a)
pr=lambda a:''.join(f'<div style="border-top:5px solid {I};padding:24px 0 40px"><div style="font-weight:700;font-size:50px;letter-spacing:-.02em;line-height:1.15">{x}</div><p style="font-size:37px;margin-top:8px;color:{S}">{y}</p></div>' for x,y in a)
P['02']=[pg(W,I,f'<div style="font-family:D;font-size:292px;line-height:1.2;letter-spacing:-.02em;color:{O};margin:10px 0 0 -6px">फटाफट</div><h1 style="font-size:118px;margin-top:26px">phat-a-phat</h1><p style="font-size:54px;margin-top:34px;max-width:780px;color:{S}">Quickly, and without any fuss. Also, our name.</p>{foot(I,O)}'),
 pg(I,W,f'<p style="font-size:46px;color:#d9d0f5;margin-bottom:40px">What we make</p>{li(["Websites","Logos and branding","Cards and pamphlets","App screens","Pitch decks","Local SEO"])}{foot(W,O)}'),
 pg(W,I,f'<h1 style="font-size:98px;margin-bottom:56px">What we promise</h1>{pr([("First draft in 48 hours","From the moment we have your details."),("A fixed price in writing","You approve it before any work starts."),("Everything in your name","Domain, files and accounts belong to you.")])}{foot(I,O)}'),
 pg(O,I,f'<h1 style="font-size:138px;margin-top:20px">Tell us what you sell.</h1><p style="font-size:48px;margin-top:46px;max-width:780px">Send a message. We will tell you what we would make first, and why.</p>{foot(I,W,"DMs are open")}')]
# 3 real work
P['03']=[pg(B,I,f'<h1 style="font-size:112px">One town.<br>Two very different websites.</h1><div style="position:absolute;left:90px;top:560px">{shot("udaipur-long",760,430,"udaipurtiles.in")}</div><div style="position:absolute;left:330px;top:830px">{shot("bhagat-long",760,520,"bhagatjeesteels.com")}</div>'),
 pg('#12352c',W,f'<h1 style="font-size:96px">Udaipur Tiles</h1><p style="margin-top:24px;color:#cfe3db">People choose tiles by eye. So the photographs do the selling.</p><div style="position:absolute;left:90px;top:480px">{shot("udaipur-long",990,900,"udaipurtiles.in")}</div>'),
 pg('#e0562b','#1d0636',f'<h1 style="font-size:96px">Bhagat Jee Steels</h1><p style="margin-top:24px">Buyers know the size they want. So sizes, a calculator and the quote button come first.</p><div style="position:absolute;left:90px;top:480px">{shot("bhagat-long",990,900,"bhagatjeesteels.com")}</div>'),
 pg(W,I,f'<h1 style="font-size:124px;margin-top:20px">Yours should look like you.</h1><p style="font-size:48px;margin-top:46px;max-width:800px;color:{S}">A steel plant and a tile showroom need different websites. So does your shop.</p>{foot(I,O,"udaipurtiles.in, bhagatjeesteels.com")}')]
# 4 checklist
def chk(n,t,d,k):
    hl=lambda q:f'background:#ffe3d8;box-shadow:0 0 0 7px {O};border-radius:18px' if q==k else 'opacity:.38'
    row=lambda q,x:f'<div style="padding:20px 26px;margin:0 -26px 14px;font-size:38px;{hl(q)}">{x}</div>'
    card=f'<div style="position:absolute;left:90px;right:90px;bottom:170px;background:#fff;color:{I};border-radius:34px;padding:44px 56px 34px;box-shadow:0 40px 80px -40px #1b0f4d88"><div style="{hl("p")};height:190px;display:grid;grid-template-columns:2fr 1fr 1fr;gap:10px;margin:0 -26px 20px;padding:10px"><i style="background:#c9bff0;border-radius:12px"></i><i style="background:#ffc9a8;border-radius:12px"></i><i style="background:#b9dccb;border-radius:12px"></i></div>{row("n","<b style=\'font-size:52px;letter-spacing:-.02em\'>Roy Electricals</b><br>Electrical shop in Durgapur")}{row("h","<b>Open</b>, closes at 9 pm")}{row("c","<b>Call</b> 98765 xxxxx")}{row("m","<b>Directions</b> Station Road")}</div>'
    return pg(B,I,f'<div class="r" style="gap:40px;align-items:flex-start"><div style="font-family:M;font-weight:850;font-size:210px;line-height:.78;letter-spacing:-.06em;color:{O}">{n}</div><div><h1 style="font-size:76px">{t}</h1><p style="margin-top:18px;color:{S}">{d}</p></div></div>{card}')
P['04']=[pg(O,I,f'<h1 style="font-size:172px;margin-top:10px">Google your own shop.</h1><p style="font-size:54px;margin-top:50px;max-width:800px">Right now, on your phone. Then check these five things.</p>{foot(I,W,"Save this")}'),
 chk(1,'Does it show up?','Search your shop’s name with your town.','n'),chk(2,'Are the hours right?','Check Sundays and festivals too.','h'),chk(3,'Does the number work?','Tap it. Does your phone ring?','c'),chk(4,'Are the photos recent?','Would a new customer recognise the shop?','p'),chk(5,'Is the pin in place?','Follow the directions once yourself.','m'),
 pg(I,W,f'<h1 style="font-size:112px">How many did you get?</h1><div style="margin-top:60px;font-size:50px;line-height:1.3">'+''.join(f'<div class="r" style="border-top:3px solid #ffffff33;padding:32px 0;gap:50px"><b style="font-family:M;font-weight:800;font-size:70px;color:{O};width:250px;flex:none;letter-spacing:-.04em;white-space:nowrap">{a}</b><span>{b}</span></div>' for a,b in(("5","You are sorted."),("3 or 4","One free hour should fix it."),("0 to 2","Send us a message. We can help.")))+f'</div>{foot(W,O)}')]
# 5 48
P['05']=[pg(I,W,f'<div style="font-family:M;font-weight:850;font-stretch:112%;font-size:640px;line-height:.76;letter-spacing:-.075em;color:{O};margin:50px 0 0 -14px">48</div><h1 style="font-size:106px;margin-top:84px">hours to your first website draft.</h1><p style="margin-top:36px;color:#d9d0f5;max-width:860px">The clock starts when we have your product list, photos and contact details.</p>{foot(W,O)}')]
# 6 chat
me=lambda t:f'<div style="align-self:flex-end;background:#d4f7cf;border-radius:30px 30px 8px 30px;padding:20px 32px;max-width:760px">{t}</div>'
yo=lambda t:f'<div style="align-self:flex-start;background:#fff;border-radius:30px 30px 30px 8px;padding:20px 32px;max-width:760px">{t}</div>'
ph=''.join(f'<i style="background:{c};border-radius:14px;height:94px"></i>' for c in('#b9a98f','#8d9aa6','#a8b59a','#c2a7a0','#9a93ab','#b0b0a0'))
P['06']=[pg('#e3dbfa',I,f'<h1 style="font-size:92px;margin-top:-10px">Roz ki kahani</h1><div style="display:flex;flex-direction:column;gap:16px;margin-top:36px;font-size:40px;line-height:1.3;color:#14211c">{yo("Bhaiya, website hai?")}{me("Nahi, photo bhejta hoon. Ruko")}<div style="align-self:flex-end;background:#d4f7cf;border-radius:30px 30px 8px 30px;padding:14px;width:470px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px">{ph}</div>{yo("Teesre wale ka rate?")}{me("Kaunsa teesra?")}{yo("Blurry wala")}{me("Sab blurry hai 😅")}</div>{foot(I,O,"Website bana lo.")}')]
# 7 sample brand
sq=lambda f,t,bg,c,pos='50% 50%':f'<div class="p" style="background:{bg};color:{c};padding:0"><div style="height:1080px;background:url({HB}{f}.png) {pos}/cover"></div><div style="padding:46px 90px 0"><h1 style="font-size:62px">{t}</h1></div></div>'
T='#0d434c'
P['07']=[sq('logo','One fan shop.<br>One look, everywhere.',T,W),sq('print','The cards, the pamphlet and the bag','#c9e1ee',T),sq('web','The website, on both screens','#ffb083',T,'34% 50%'),sq('ux','The app that books a repair',T,W),sq('deck','The pitch for a second shop','#c9e1ee',T,'0 50%'),
 pg(W,I,f'<h1 style="font-size:120px;margin-top:20px">When everything matches, people remember you.</h1><p style="font-size:46px;margin-top:46px;color:{S};max-width:820px">Hawa &amp; Sons is a sample brand we made to show how we work.</p>{foot(I,O,"Swipe back and check")}')]
# 8 visiting card
bad=f'<div style="width:900px;height:514px;background:linear-gradient(90deg,#fff36b,#ffd1e8);padding:16px 22px;font-size:21px;line-height:1.25;color:#b3001b;position:relative;box-shadow:0 40px 70px -30px #1b0f4d88;overflow:hidden"><div style="text-align:center;font:italic 700 24px/1.2 serif;color:#0a0a90">Quality is our motto, customer is our king</div><div style="text-align:center;font:900 62px/1.05 serif;text-decoration:underline;color:#c00">ROY ELECTRICALS</div><div style="text-align:center;font-weight:700;color:#064">Wholesale and retail dealers in all kinds of electrical goods</div><div style="display:flex;justify-content:space-between;margin-top:12px"><div style="width:400px">* Fans * Lights * Wires * Switches * MCB<br>* Geysers * Coolers * Motors * Pumps<br>* Inverters * Batteries * Heaters<br>* Repairing * Winding * Fitting<br>* AC * Fridge * Washing machine<br><b>Free home delivery*</b></div><div style="text-align:right;width:420px"><b>Prop: A. Roy, B. Roy, C. Roy</b><br>98765 xxxxx, 98764 xxxxx<br>0343 xxxxxx, 98763 xxxxx<br>WhatsApp: 98762 xxxxx<br>royelectricals1987new@example.com<br>Near old bus stand, opposite bank, beside sweet shop, Station Road, Durgapur</div></div><div style="position:absolute;left:0;right:0;bottom:10px;text-align:center;font:700 20px serif;color:#0a0a90">Goods once sold will not be taken back. Open all days except Thursday</div></div>'
good=f'<div style="width:900px;height:514px;background:#1d49d6;color:#fff;padding:56px 60px;display:flex;flex-direction:column;justify-content:space-between;box-shadow:0 40px 70px -30px #1b0f4d88"><div><div style="font-family:M;font-weight:800;font-size:82px;letter-spacing:-.045em;line-height:1">Roy Electricals</div><div style="font-size:36px;margin-top:16px;color:#ffd84d;font-weight:600">Fans, lights and repairs</div></div><div style="display:flex;justify-content:space-between;align-items:flex-end;font-size:36px;font-weight:500"><span style="font-size:50px;font-weight:700">98765 xxxxx</span><span>Station Road, Durgapur</span></div></div>'
P['08']=[pg(B,I,f'<h1 style="font-size:116px">Your card is shouting.</h1><div style="position:absolute;left:90px;top:440px;transform:rotate(-2deg)">{bad}</div><p style="position:absolute;left:90px;right:90px;bottom:90px;font-size:46px;color:{S}">Everything is on it, so nobody remembers anything.</p>'),
 pg('#ffc24a',I,f'<h1 style="font-size:116px">Now it is talking.</h1><div style="position:absolute;left:90px;top:440px">{good}</div><p style="position:absolute;left:90px;right:90px;bottom:90px;font-size:46px">Who you are, what you sell, your number and your address.</p>'),
 pg(I,W,f'<h1 style="font-size:112px">Before you print, try this.</h1><p style="font-size:52px;line-height:1.4;margin-top:50px;color:#d9d0f5">Show your card to someone for three seconds. Turn it over. Ask them what you sell.</p><p style="font-size:52px;line-height:1.4;margin-top:40px">If they can’t answer, take something off the card.</p>{foot(W,O,"Save this")}')]
# 9 founder
P['09']=[f'<div class="p" style="background:#a899f2;padding:0"><div style="position:absolute;left:0;right:0;bottom:0;height:900px;background:url(/tmp/w/out/desk.png) 50% 50%/auto 100%"></div><div style="position:absolute;left:0;right:0;top:440px;height:120px;background:linear-gradient(#a899f2,#a899f200)"></div><div style="padding:84px 90px"><h1 style="font-size:126px;white-space:nowrap">Hi, I’m Mehul.</h1><p style="font-size:46px;margin-top:26px;max-width:860px">I went to school in Durgapur. Now I design websites for its shops.</p></div></div>',
 pg(W,I,f'<h1 style="font-size:104px">Good shops deserve good websites.</h1><p style="font-size:46px;margin-top:46px;color:{S}">I have designed for technology companies in India and the US, and I founded Elara, an AI stylist app.</p><p style="font-size:46px;margin-top:32px;color:{S}">I started Phataphat to bring the same care to the businesses around the corner.</p>{foot(I,O)}')]
# 10 sign
P['10']=[street(1,'<h1 style="font-size:96px">Is board pe<br>kiska naam?</h1>',sign='Aapki dukaan?',win=f'<div style="height:100%;background:#fff6ee;display:grid;place-content:center;text-align:center;padding:0 60px;color:{I}"><div style="font-family:M;font-weight:800;font-size:74px;letter-spacing:-.04em;line-height:1.02">Apni dukaan ka naam comment karo</div><p style="font-size:40px;margin-top:26px;color:{S}">Hum use roshni mein likh denge.</p></div>')]
if __name__=='__main__':
    only=sys.argv[1:] or list(P)
    with sync_playwright() as p:
        b=p.chromium.launch()
        for k in only:
            for i,x in enumerate(P[k]):
                open('/tmp/ig/_p.html','w').write(css+x); g=b.new_page(viewport={'width':1080,'height':1350}); g.goto('file:///tmp/ig/_p.html'); g.wait_for_timeout(250)
                ov=g.evaluate("[...document.querySelectorAll('h1,p,.ft span')].filter(e=>{const r=e.getBoundingClientRect();return r.right>1046||r.bottom>1340||r.left<34||e.scrollWidth>e.clientWidth+3&&getComputedStyle(e).display!='inline'}).map(e=>e.textContent.slice(0,30))")
                if ov: print(k,i+1,'overflow',ov)
                g.screenshot(path=f'/tmp/ig/out/{k}-{i+1}.png'); g.close()
    from PIL import Image
    fs=[(k,i) for k in P for i in range(len(P[k]))]
    n=9; w,h=210,262
    for part in range(0,len(fs),18):
        s=Image.new('RGB',(n*(w+6),2*(h+6)),'#777')
        for j,(k,i) in enumerate(fs[part:part+18]): s.paste(Image.open(f'/tmp/ig/out/{k}-{i+1}.png').convert('RGB').resize((w,h),Image.LANCZOS),((j%n)*(w+6),(j//n)*(h+6)))
        s.save(f'/tmp/ig/sheet{part//18}.png')
    print(len(fs))
