from kit import *
import sys
bub=lambda t,side,c,tc:f'<div style="position:absolute;{side};background:{c};color:{tc};border-radius:40px;padding:22px 38px;font-weight:600;font-size:45px;line-height:1.2;letter-spacing:-.01em;white-space:nowrap;box-shadow:0 18px 40px -14px #0009">{t}</div>'
sat=[
 sstreet(0,'<h1 style="font-size:112px">Andar kaunsi dukaan hai?</h1>',
  shut=bub('“Bhaiya, thoda loose rakhna.”','left:-30px;top:44px',W,I)+bub('“Pocket zaroor lagana.”','right:-30px;top:190px','#ffc24a',I)+bub('“Kal shaadi hai. Aaj milega?”','left:10px;top:336px',W,I),
  bottom='<p style="color:#fff;font-weight:600;font-size:48px">Socho. Phir tap karo.</p>'),
 sstreet(1,'<h1 style="font-size:132px">Tailor!</h1><p style="font-size:50px;margin-top:22px">Pehli line mein hi samajh gaye the na?</p>',sign='Tailor Master',
  win=f'<div style="height:100%;display:grid;place-content:center;text-align:center;color:{I};padding:0 44px"><div style="font-family:M;font-weight:800;font-size:88px;letter-spacing:-.045em;line-height:1">Shaadi kal hai.<br>Suit aaj chahiye.</div><p style="font-size:42px;margin-top:28px;color:{S}">Yeh customer har saal aata hai.</p></div>'),
 story('#ffc24a',I,f'<h1 style="font-size:172px">Ab aapki baari.</h1><p style="font-size:62px;line-height:1.35;margin-top:60px">Aapki dukaan pe customer sabse zyada kya bolte hain?</p><p style="font-size:62px;line-height:1.35;margin-top:44px;font-weight:700">Reply karo. Hum dukaan guess karenge.</p>')]
cells=['“Bas dekh rahe hain.”','₹500 ka note, ₹10 ka saaman','“Last price bolo.”','“Online mein sasta hai.”','Chai thandi ho gayi','“Khulla nahi hai.”','“Kal aata hoon.”','Do customer, ek saath','Shutter giraya, customer aaya']
grid=''.join(f'<div style="background:{O if i==4 else W};border-radius:26px;display:grid;place-items:center;text-align:center;padding:20px;font-weight:700;font-size:41px;line-height:1.16;letter-spacing:-.015em;text-wrap:balance">{t}</div>' for i,t in enumerate(cells))
row=lambda a,b:f'<div style="border-top:4px solid #ffffff3d;padding:40px 0;display:grid;grid-template-columns:250px 1fr;align-items:center"><div style="font-family:M;font-weight:800;font-size:96px;letter-spacing:-.05em;color:#ffc24a">{a}</div><div style="font-weight:600;font-size:54px;line-height:1.2">{b}</div></div>'
sun=[
 story('#a899f2',I,f'<h1 style="font-size:124px">Dukaan bingo</h1><p style="font-size:48px;margin:20px 0 44px">Aaj kya kya hua? Screenshot lo aur tick karo.</p><div style="display:grid;grid-template-columns:repeat(3,1fr);grid-auto-rows:258px;gap:18px">{grid}</div>',c2=W),
 story(I,W,f'<h1 style="font-size:150px;margin-bottom:84px">Kitne tick hue?</h1>{row("0–3","Aaj chhutti thi kya?")}{row("4–6","Normal Sunday.")}{row("7–9","Aap legend ho. Ab garam chai banti hai.")}<p style="font-size:54px;font-weight:700;margin-top:56px">Apna score reply karo.</p>')]
render({'sat-02-jan':sat,'sun-03-jan':sun},sys.argv[1] if len(sys.argv)>1 else '/tmp/stories',h=1920)
