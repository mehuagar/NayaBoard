#!/usr/bin/env python3
"""Writes services/*/index.html, about/index.html, blog/, the blog section of index.html and sitemap.xml.

The articles themselves are in tools/blog.py.

The menu, footer and card artwork are copied from index.html, so after changing
those there, or any wording below, run:  python3 tools/build-services.py
"""
import datetime, html, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); sys.dont_write_bytecode = True
from blog import ARTICLES


def reads(slug):
    """Up to three articles that belong with a service."""
    a = [x for x in ARTICLES if x['service'][0] == slug][:3]
    return '<p class="reads"><strong>Worth reading</strong>' + ''.join(f'<a href="../../blog/{x["slug"]}/">{x["title"]}</a>' for x in a) + '</p>' if a else ''

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://phataphat.xyz/'
V = re.search(r'style\.css\?v=(\d+)', (ROOT / 'index.html').read_text())[1]

def seg(id, items):
    return f'<div class="seg" id="{id}" role="group">' + ''.join(f'<button type="button" data-v="{v}" aria-pressed="{str(i == on).lower()}">{t}</button>' for i, (v, t) in enumerate(items[1:]) for on in [items[0]]) + '</div>'

DRAFT = '''<div class="draft" id="draft" data-s="4" aria-hidden="true"><div class="dh"><b class="w" data-nm></b><span>Products</span><span>Our work</span><u>WhatsApp</u></div><div class="dz"><div><strong data-hd></strong><p>See the range, ask for a price or visit the shop today.</p><u>Get a price</u></div><svg viewBox="0 0 260 200" preserveAspectRatio="xMidYMax slice"><path class="f1" d="M0 0h260v200H0z"/><circle class="f2" cx="206" cy="44" r="24"/><path class="f3" d="M36 70h188v130H36z"/><path class="f4" d="M26 62h208l14 36H12z"/><path class="f5" d="M52 62h26l-4 36H44zM104 62h26v36h-29zM156 62h26l6 36h-29zM208 62h26l14 36h-32z"/><path class="f4" d="M58 120h50v80H58z"/><path class="f5" d="M126 120h78v46h-78z"/></svg></div><div class="dc"><div><i></i><b>Best sellers</b></div><div><i></i><b>New this week</b></div><div><i></i><b>Find our shop</b></div></div></div>'''

# Sections that only one page has, shown right under its demo
EXTRA = {
 'local-seo': '''<section class="band blush" id="climb"><div class="in">
  <div class="head"><h2>Climb the search results</h2><p>Switch on the jobs we do and watch your business move up.</p></div>
  <div class="cl">
    <div><div class="jobs" id="jobs"></div></div>
    <div class="serp"><div class="q" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/></svg><span id="rq"></span></div><div class="rk" id="rk" aria-hidden="true"></div><p id="rko" role="status"></p></div>
  </div>
  <p class="fine">This is a simplified picture. Real rankings depend on many things, and nobody can honestly promise a position. We promise the work.</p>
</div></section>''',
 'ui-ux-design': '''<section class="band"><div class="in"><div class="head"><h2>Products we have designed</h2><p>Our own app, and earlier work by our founder.</p></div><div class="shots">
<article><img src="../../img/elara.webp" width="1840" height="992" loading="lazy" alt="Elara website showing the app’s styling chat on a phone"><h3>Elara</h3><p class="kind">AI personal stylist, our own product</p><p>An app you talk to about what to wear. We designed the app and the website that introduces it.</p><a class="to" href="https://joinelara.com/" target="_blank" rel="noopener">Visit joinelara.com</a></article>
<article><img src="../../img/dyte-portal.webp" width="1290" height="806" loading="lazy" alt="Dyte developer portal: organisation settings with a list of members"><h3>Dyte developer portal</h3><p class="kind">Mehul Agarwal, lead product designer, 2023</p><p>A redesign shaped by more than 25 interviews with developers. Simpler navigation, separate personal and company settings, and clearer billing.</p><a class="to" href="https://mehul-portfolio-iupui.webflow.io/projects/developer-portal-dyte" target="_blank" rel="noopener">Read the case study</a></article>
<article><img src="../../img/dyte-kit.webp" width="1290" height="806" loading="lazy" alt="Buttons and meeting controls from Dyte’s design system"><h3>Dyte design system</h3><p class="kind">Mehul Agarwal, product designer</p><p>One shared set of colours, type, buttons and controls for a video calling product, built from scratch.</p><a class="to" href="https://mehul-portfolio-iupui.webflow.io/projects/dyte" target="_blank" rel="noopener">Read the case study</a></article>
<article><img src="../../img/cubes.webp" width="1290" height="806" loading="lazy" alt="Elemental Cubes title art with laboratory toys"><h3>Elemental Cubes</h3><p class="kind">Mehul Agarwal and a teammate</p><p>Chemistry taught with small smart blocks. Bring two elements together to see whether they react, then try the next pair.</p><a class="to" href="https://mehul-portfolio-iupui.webflow.io/projects/elemental-cubes" target="_blank" rel="noopener">Read the case study</a></article>
</div><p class="credit">Mehul founded Phataphat. He was a product designer at Dyte from 2021 to 2023 and at Lightmatter in 2024, where he set up the company’s design system. That work was done as part of those teams, and they are not Phataphat clients.</p></div></section>''',
}

def flat(f, w, h, alt, cap):
    return f'<figure><img src="../../img/3d/{f}.webp" width="{w}" height="{h}" loading="lazy" alt="{alt}"><figcaption>{cap}</figcaption></figure>'
MADE = '<p class="fine">Hawa &amp; Sons is our sample brand.</p>'

EXTRA['logo-and-branding'] = '<section class="band"><div class="in"><div class="head"><h2>One logo, every job</h2><p>A logo spends little time on a big white page. This is where yours will really live.</p></div><div class="uses">' + flat('l-stamp', 900, 675, 'The logo as a round red rubber stamp', '<strong>On a stamp.</strong> One colour, a bit wonky, still clear.') + flat('l-chat', 900, 675, 'The logo as a small round photo in a list of chats', '<strong>On WhatsApp.</strong> Easy to spot between the cousins and the building society.') + flat('l-bill', 900, 675, 'The logo at the top of a printed bill', '<strong>On a bill.</strong> The page your customers keep.') + flat('l-tab', 900, 675, 'The logo in a browser tab', '<strong>In a browser tab.</strong> Tiny, and still a fan.') + '</div>' + MADE + '</div></section>'
EXTRA['cards-and-print'] = '<section class="band"><div class="in"><div class="head"><h2>Take a closer look</h2><p>The same pieces, laid flat, the way you would check them before printing.</p></div><div class="proofs"><div>' + flat('f-cardf', 900, 514, 'Front of a dark teal visiting card with the shop’s logo', '<strong>Card, front.</strong> Only the name, so it is the name they remember.') + flat('f-cardb', 900, 514, 'Back of a white visiting card with a name, the services and an address', '<strong>Card, back.</strong> Who, what and where.') + '</div>' + flat('f-pam', 800, 1131, 'Pamphlet front with a teal table fan and the words Sleep through May', '<strong>Pamphlet, front.</strong> One promise, one picture.') + flat('f-pam2', 800, 1131, 'Pamphlet back with a table matching rooms to fans', '<strong>Pamphlet, back.</strong> Useful enough to keep on the fridge.') + '</div>' + MADE + '</div></section>'
EXTRA['presentations'] = '<section class="band"><div class="in"><div class="head"><h2>A whole pitch in four slides</h2><p>Why now, what we do, and what we want you to say yes to.</p></div><div class="uses deck">' + flat('f-sl1', 1000, 563, 'Title slide: A plan for a longer summer', '<strong>Open</strong> with the subject, not the company history.') + flat('f-sl2', 1000, 563, 'Bar chart slide: Demand starts in March. Stock in February.', '<strong>Prove it</strong> with one chart and one conclusion.') + flat('f-sl3', 1000, 563, 'Three boxes: Advise, Fit and Repair', '<strong>Explain</strong> it in words a tired person can follow.') + flat('f-sl4', 1000, 563, 'Closing slide: A second shop by April, with a request to approve the lease this week', '<strong>Ask</strong> for something exact, with a date.') + '</div>' + MADE + '</div></section>'
EXTRA['monthly-care'] = '''<section class="band"><div class="in talk"><div><h2>An update is one message away</h2><p>No login to remember and no form to fill in. Send it the way you would tell a colleague, and we do the rest.</p><p class="fine">A made-up chat, to show how it works.</p></div><div class="chat"><p class="you">Aster table fan is ₹4,650 now. New photo also</p><p class="you pic"><img src="../../img/3d/f-fan.webp" width="600" height="480" loading="lazy" alt="A photo of a teal table fan with brass blades"></p><p class="us">Got it. Should the old price show as crossed out, or go completely?</p><p class="you">Remove it</p><p class="us">Done. The new price and photo are live. Please check it on your phone.</p><p class="you">Looks good 👍</p></div></div></section>'''
EXTRA['local-seo'] += '''
<section class="band"><div class="in"><div class="head"><h2>Two real listings we wrote</h2><p>From the websites we built for a showroom and a steel plant, both in Durgapur.</p></div><div class="hits"><a class="hit" href="https://udaipurtiles.in/" target="_blank" rel="noopener"><small>udaipurtiles.in</small><strong>Tiles Showroom in Durgapur: Tiles &amp; Bathware | Udaipur Tiles</strong><p>What it is, where it is, what it sells, and only then the name.</p></a><a class="hit" href="https://bhagatjeesteels.com/" target="_blank" rel="noopener"><small>bhagatjeesteels.com</small><strong>Structural Steel Manufacturer in Durgapur | Bhagat Jee Steels</strong><p>“Manufacturer” is there on purpose. Buyers search for it to skip the traders.</p></a></div></div></section>'''

# What to have ready, and what changes the price
READY = {
 'websites': (['A list of what you sell', 'Photos of your shop, work or products', 'Your phone number, address and opening hours', 'Your logo, if you have one', 'Your domain name, if you already own one'], ['How many pages you need', 'Whether you sell online or only take enquiries', 'How much of the writing and photography is ready', 'Whether you need more than one language']),
 'logo-and-branding': (['Your business name, spelt exactly as it should appear', 'One line on what you sell and to whom', 'Two or three brands whose look you like', 'Where the logo will be used first', 'Your old logo, if you have one'], ['Whether we start fresh or improve an old logo', 'How much you need beyond the logo itself', 'How many items you want designed along with it']),
 'cards-and-print': (['Names, numbers and addresses, checked twice', 'Your logo file, or a clear photo of it', 'How many copies you need', 'The date you need them by', 'A card or pamphlet you like, if you have one'], ['How many copies you print', 'The paper and the finish', 'The size, and whether both sides are printed', 'How soon you need it']),
 'ui-ux-design': (['One sentence on what the app helps people do', 'Who uses it, and where they get stuck', 'Screenshots or rough sketches, however messy', 'Whether it is for phones, computers or both', 'Your developer’s contact, if you have one'], ['How many screens there are', 'How clear the steps are before we begin', 'Whether we test it with real people', 'How detailed the notes for your developers must be']),
 'local-seo': (['Your exact business name, address and phone number', 'The towns or areas you serve', 'The main things you sell, most important first', 'Whether you already have a Google Business Profile', 'Your website address, if you have one'], ['How many products and areas need their own page', 'The state of your website today', 'How many others compete for the same searches', 'Whether you want a one-time fix or monthly work']),
 'presentations': (['Who will be in the room', 'The one thing you want them to say yes to', 'Your facts and numbers', 'Old slides or documents, however messy', 'The date of the meeting'], ['How many slides you need', 'Whether the story is clear or needs working out', 'How many charts and diagrams there are', 'How soon the meeting is']),
 'monthly-care': (['Your website address', 'Who built it, and with what, if you know', 'What changes most often: prices, photos or offers', 'One person who can approve changes', 'New photos, whenever you take them'], ['How many updates you need in a month', 'Whether you want new pages as well', 'Whether local SEO is included', 'How your website was built']),
}
def ready(p):
    need, price = READY[p['slug']]
    return f'''<div class="in rdy"><div><h2>What to have ready</h2><p class="sub">Tick what you already have. Missing something? Start anyway, and we will help you get the rest.</p><div class="ticks" id="ticks" data-wa="{html.escape(p["wa"])}">{"".join(f'<label><input type="checkbox" value="{html.escape(n)}"><span>{n}</span></label>' for n in need)}</div><div class="tsend"><p id="tn" role="status">0 of {len(need)} ready</p><a class="btn" id="ts" href="https://wa.me/918653157139" target="_blank" rel="noopener">Send this list on WhatsApp</a></div></div><div class="cost"><h2>What decides the price</h2><ul>{"".join(f"<li>{x}</li>" for x in price)}</ul><p>We ask about these first. Then you get one fixed price in writing, and nothing starts until you agree to it.</p></div></div>'''

PAGES = [
 dict(slug='websites', need='n1', demo='websites', name='Websites', b='#1b0f4d', c='#ffffff',
  title='Website Design for Small Businesses', desc='Websites for small businesses, planned, written, designed and launched. First draft in 48 hours, at a fixed price, with the domain in your name.',
  h1='A website that brings people to your door', lead='We plan it, write it, design it and put it online. Your first draft is ready in 48 hours.',
  cta='Start my website', wa='Hello! I need a website for my business.',
  panel='<h2>Try it on both screens</h2><div class="two2"><div><label for="w-name">Business name</label><input id="w-name" maxlength="22" autocomplete="off" placeholder="Roy Electricals"></div><div><label for="w-do">What you do</label><input id="w-do" maxlength="26" autocomplete="off" placeholder="Lights and wiring"></div></div>' + seg('w-seg', [1, ('desk', 'Computer'), ('phone', 'Phone')]) + '<div class="dev mob" id="dev">' + DRAFT + '</div>',
  geth='What comes with every website',
  get=[('A page plan', 'We decide what each page is for before anyone draws anything.'), ('The words', 'We write them with you, in plain language your customers use.'), ('Design for phones first', 'Buttons a thumb can reach, and text nobody has to pinch to read.'), ('Easy ways to contact you', 'WhatsApp, call, enquiry form and a map to your door.'), ('Search basics', 'Clear titles and descriptions, and Search Console switched on from day one.'), ('A proper launch', 'Domain, hosting and accounts set up in your name.')],
  steps=[('Send your details', 'Your product list, photos and contact details. Phone photos are a fine start.'), ('See a draft in 48 hours', 'You get a link to open on your own phone.'), ('Tell us what to change', 'We work through your notes until it is right.'), ('Go live', 'We connect your domain and check everything works.')],
  tips=[('Own your domain', 'Whoever holds the domain controls the website. Make sure it is registered to you, not to your developer.'), ('Photos matter most', 'Ten honest photos of your shop, work and products do more than any slogan.'), ('One page, one job', 'If a page asks people to do five things, they do none. Pick one.')],
  faq=[('What do I get in 48 hours?', 'A working first draft, sent as a link. The clock starts when we have your product list, photos and contact details. It is a first version for you to react to, not the finished website.'), ('Can I update it myself later?', 'Yes, if you want to. Tell us at the start and we will set it up that way. Or leave it to us with monthly care.'), ('Can I sell online?', 'Yes. Tell us how many products you have and how you deliver, and we will price it with a shop included.'), ('I already have a website. Do I need a new one?', 'Not always. We look at it first and tell you whether it needs a few repairs or a fresh start.')],
  pairs=['logo-and-branding', 'local-seo', 'monthly-care']),

 dict(slug='logo-and-branding', need='n2', demo='branding', name='Logo and brand', b='#ff5527', c='#1d0636',
  title='Logo Design and Branding for Small Businesses', desc='Logo design, brand colours, lettering and a brand guide for small businesses, drawn to work on a shop board, a visiting card and a phone screen.',
  h1='A logo people remember', lead='And the colours, lettering and rules that make your board, your cards and your website look like one business.',
  cta='Start my logo', wa='Hello! I need a logo and branding for my business.',
  panel='<h2>Your name in six moods</h2><label for="b-name">Business name</label><input id="b-name" maxlength="22" autocomplete="off" placeholder="Roy Electricals"><div class="logos" id="logos" aria-hidden="true"></div><p class="note">Quick samples to find a direction. Your real logo is drawn from scratch.</p>',
  geth='What you get',
  get=[('A main logo', 'Drawn for your business, never picked from a template.'), ('A small version', 'For your WhatsApp photo, stamp and browser tab.'), ('Your colours', 'With the exact codes for print and for screens.'), ('Your lettering', 'Fonts that match your logo and are easy to read.'), ('A short brand guide', 'A few pages your printer and painter can follow.'), ('All the files', 'For print, web and WhatsApp. They are yours to keep.')],
  steps=[('Talk', 'Who buys from you, who you compete with and what you like.'), ('Directions', 'We show you different ideas, not ten versions of one.'), ('Refine', 'You pick one. We tune it until it feels right.'), ('Hand over', 'Final files and the brand guide, ready to use.')],
  tips=[('Test it tiny', 'If your logo is not clear as a WhatsApp photo, it is too complicated.'), ('Test it in one colour', 'Stamps, bills and engraving have no gradients.'), ('Look down your street', 'If every shop near you is red and yellow, that is a good reason not to be.')],
  faq=[('Can I order only a logo?', 'Yes. You can add cards, a website or anything else later, and it will all match.'), ('Can you improve my old logo?', 'Yes. If customers already know it, we keep what they recognise and clean up the rest.'), ('Will anyone else have the same logo?', 'We draw yours from scratch and will not sell it to anyone else. If you plan to register it, a trademark professional should run a proper search first.'), ('What does it cost?', 'It depends on how much you need beyond the logo. You get a fixed price in writing before we start.')],
  pairs=['cards-and-print', 'websites', 'presentations']),

 dict(slug='cards-and-print', need='n3', demo='print', name='Cards and print', b='#ffc24a', c='#1d0636',
  title='Visiting Card, Pamphlet and Print Design', desc='Visiting cards, pamphlets, letterheads, banners and shop boards, designed to match your brand and printed through our vendors.',
  h1='Cards and pamphlets worth keeping', lead='We design them and get them printed through our vendors, so you deal with one team from idea to delivery.',
  cta='Order my cards', wa='Hello! I need visiting cards or pamphlets for my business.',
  panel='<h2>Make a card. Tap it to turn it over.</h2><div class="two2"><div><label for="c-biz">Business name</label><input id="c-biz" maxlength="22" autocomplete="off" placeholder="Roy Electricals"></div><div><label for="c-you">Your name</label><input id="c-you" maxlength="24" autocomplete="off" placeholder="Anita Roy"></div></div><button type="button" class="flip" id="flip" aria-label="Turn the card over"><span><span class="fc1"><b data-biz></b></span><span class="fc2"><span><b id="c-n"></b><small data-biz></small></span><small>Your phone number<br><span id="c-u"></span></small></span></span></button><div class="row2">' + seg('c-seg', [0, ('matt', 'Matt'), ('gloss', 'Gloss'), ('kraft', 'Kraft')]) + '<button type="button" class="txt" id="c-bl" aria-pressed="false">Show safe area</button></div>',
  geth='What we design and print',
  get=[('Visiting cards', 'One or two sided, in matt, gloss or textured paper.'), ('Pamphlets and flyers', 'One clear offer that people understand at arm’s length.'), ('Letterheads and bills', 'So that your paperwork looks as good as your shop.'), ('Banners and standees', 'Big type, few words and a phone number you can read from the road.'), ('Shop boards', 'Designed to be read from across the street, by day and by night.'), ('Menus and catalogues', 'Laid out so that people find things, and order more of them.')],
  steps=[('Tell us what and how many', 'Size, quantity, and when you need it.'), ('Approve the design', 'You check every word and number. We print nothing without your yes.'), ('We get it printed', 'Our vendors print it, and we deal with them for you.'), ('Get it delivered', 'Ready to hand out.')],
  tips=[('Read the number aloud', 'Check every phone number digit by digit before you approve. A wrong one is expensive to reprint.'), ('Colours shift in print', 'Screens glow and paper does not. Ask to see a sample before a large order.'), ('Leave some space', 'A card with six things on it is easier to remember than a card with sixteen.')],
  faq=[('Do you print them yourselves?', 'We design them and get them printed through our vendors, so you deal with one team.'), ('Can I use my own printer?', 'Yes. We will give you print-ready files with the right size, margins and colours.'), ('What if there is a mistake?', 'You approve a final proof before printing. If the print does not match the proof you approved, tell us and we will sort it out with the vendor.'), ('How long does it take?', 'It depends on the paper, quantity and finish. We give you a date with your price.')],
  pairs=['logo-and-branding', 'websites', 'presentations']),

 dict(slug='ui-ux-design', need='n6', demo='uiux', name='UI/UX design', b='#bcc3f5', c='#241a55',
  title='UI/UX Design for Apps and Web Tools', desc='UI/UX design for apps, dashboards and online tools: user flows, wireframes, finished screens and clickable prototypes, ready for your developers.',
  h1='Screens people understand the first time', lead='For apps, dashboards and online tools. We work out what people are trying to do, then clear everything else out of the way.',
  cta='Talk about my app', wa='Hello! I need UI/UX design for an app or online tool.',
  panel='<h2>Fix this order form</h2><div class="ux"><div class="scrn" id="scrn" aria-hidden="true"><div class="t" id="u-t"></div><div class="fl"><span>Your name</span><i>Name</i></div><div class="fl"><span>Phone number</span><i>Ph.</i></div><div class="fl"><span>Address</span><i>Addr. line 1</i></div><div class="er" id="u-e"></div><div class="bt" id="u-b"></div></div><div class="fixes"><p class="uxn" id="u-n" role="status"></p><label><input type="checkbox" id="x1">Say what the screen is for</label><label><input type="checkbox" id="x2">Label every field</label><label><input type="checkbox" id="x3">Make the button obvious</label><label><input type="checkbox" id="x4">Explain the error</label></div></div>',
  geth='What you get',
  get=[('User flows', 'A map of every step, so nothing is forgotten and nothing is extra.'), ('Wireframes', 'Plain layouts first, because changing a box is cheaper than changing code.'), ('Finished screens', 'For phone and computer, including empty, loading and error states.'), ('A clickable prototype', 'Try the app on your own phone before anyone builds it.'), ('A set of parts', 'Buttons, fields and colours your developers can reuse.'), ('Notes for developers', 'Sizes, spacing and behaviour, written down.')],
  steps=[('Understand', 'Who uses it, what for, and where they get stuck today.'), ('Map and sketch', 'Flows and simple layouts you can argue with early.'), ('Design', 'The real screens, in your brand.'), ('Test and hand over', 'People try the prototype, we fix what trips them, and your developers get the files.')],
  tips=[('Watch, do not ask', 'Give someone your app and one task, then stay quiet. You will learn more than from any survey.'), ('Design the bad days too', 'No internet, no results and a wrong password are screens as well.'), ('Fewer steps win', 'Every field you remove is one less reason to give up.')],
  faq=[('Do you build the app as well?', 'We design the screens and the prototype, and we build websites. If you need an app built, tell us at the start and we will be clear about what we can take on.'), ('Can you improve an app that already exists?', 'Yes. We go through it first and list what to fix, starting with what hurts most.'), ('Have you designed an app before?', 'Yes. We designed Elara, our own AI personal stylist app. You can see it above, along with earlier product work by our founder.'), ('What do my developers receive?', 'The screens, the reusable parts and written notes, in a format we agree with them first.')],
  pairs=['websites', 'presentations', 'logo-and-branding']),

 dict(slug='local-seo', need='n4', demo='seo', name='Local SEO', b='#12352c', c='#e9f5ee',
  title='Local SEO for Small Businesses', desc='Local SEO for small businesses: Google Business Profile, page titles, product and location pages, reviews and Search Console, with honest monthly reporting.',
  h1='Get found by people nearby', lead='When someone in your town searches for what you sell, we help your business show up and look like the right choice.',
  cta='Help people find me', wa='Hello! I need help with local SEO for my business.',
  panel='<h2>Write your search listing</h2><div class="two2"><div><label for="s-do">What you sell</label><input id="s-do" maxlength="34" autocomplete="off" placeholder="Lights and wiring"></div><div><label for="s-town">Town</label><input id="s-town" maxlength="22" autocomplete="off" placeholder="Durgapur"></div></div><label for="s-name">Business name</label><input id="s-name" maxlength="28" autocomplete="off" placeholder="Roy Electricals"><div class="lenb" id="s-bar"><i id="s-i"></i></div><p class="note" id="s-l" style="margin:0 0 16px"></p><div class="hit"><small id="s-u"></small><strong id="s-t"></strong><p id="s-p"></p></div><p class="note">A preview. Search engines may word yours differently.</p>',
  geth='What we work on',
  get=[('Google Business Profile', 'Claimed, complete and correct: hours, photos, services and location.'), ('Page titles', 'Each one says what you sell and where, in words customers use.'), ('Product and location pages', 'A page for each main thing you sell and each area you serve.'), ('Speed and phones', 'We fix what makes pages slow or hard to use.'), ('Reviews', 'A simple, honest way to ask happy customers for one.'), ('Search Console', 'Set up so that you can see which searches bring people in.')],
  steps=[('Check', 'We look at your website, your profile and who shows up now.'), ('Fix the basics', 'Profile, titles and anything broken.'), ('Add pages', 'For the products and places people search for.'), ('Report', 'Clicks and enquiries every month, in plain words.')],
  tips=[('Nobody can promise number one', 'Rankings depend on many things no agency controls. Be careful with anyone who guarantees a position.'), ('Never buy reviews', 'Fake reviews break Google’s rules, and customers can usually smell them.'), ('Same details everywhere', 'Use the same name, address and phone number on your website, profile and directories.')],
  faq=[('How long does it take?', 'Usually months, not days. Fixing your Google Business Profile can help sooner, while new pages take longer. We report every month so that you can judge it yourself.'), ('Do I need a website first?', 'You can start with only a Google Business Profile. A website gives you far more to work with.'), ('Is this the same as Google Ads?', 'No. Ads stop when you stop paying. This work improves the unpaid results and your map listing.'), ('Will you need my passwords?', 'No. You add us as a manager on your accounts, and you can remove us at any time.')],
  pairs=['websites', 'monthly-care', 'logo-and-branding']),

 dict(slug='presentations', need='n7', demo='slides', name='Presentations', b='#ffb3d1', c='#1b0f4d',
  title='Pitch Deck and Presentation Design', desc='Pitch decks, company profiles, and sales and proposal presentations for small businesses, written and designed so people remember the point.',
  h1='Slides that hold the room', lead='Pitch decks, company profiles and sales presentations. We help you decide what to say, then make it look like you mean it.',
  cta='Start my deck', wa='Hello! I need a presentation or pitch deck.',
  panel='<h2>Same facts, better slide</h2>' + seg('p-seg', [0, ('before', 'Before'), ('after', 'After')]) + '''<div id="deckd"><div class="slide"><div class="bd"><h4>INTRODUCTION ABOUT OUR COMPANY</h4><ul><li>We are a leading company in the field of electrical goods</li><li>We provide all types of lights, fans, wires, switches and also repair services to our valued customers</li><li>Our mission is to provide best quality products at best price</li><li>Our vision is to become number one company</li></ul></div><div class="g"><strong>We keep the lights on in Durgapur.</strong><em>Lights, fans, wiring and same-day repairs</em></div></div><div class="slide" hidden><div class="bd"><h4>SALES PERFORMANCE DATA ANALYSIS</h4><ul><li>In 2023 total sales was 42 lakh</li><li>In 2024 total sales was 51 lakh</li><li>In 2025 total sales was 63 lakh</li><li>In 2026 total sales was 84 lakh which is increase of 100 percent compared to 2023 (see annexure 4)</li></ul></div><div class="g"><strong>Sales doubled in three years.</strong><div class="gb"><i style="height:50%"></i><i style="height:61%"></i><i style="height:75%"></i><i style="height:100%"></i></div><em>₹42 lakh to ₹84 lakh, 2023 to 2026</em></div></div><div class="slide" hidden><div class="bd"><h4>REQUIREMENT OF FUND</h4><ul><li>We are requiring fund for the purpose of expansion of business</li><li>Amount will be utilised for deposit, interior, stock, staff salary and miscellaneous</li><li>Kindly consider our request and do the needful</li></ul></div><div class="g"><strong>₹10 lakh opens our second shop.</strong><em>Half for stock, half for the space</em></div></div></div>''' + '<div class="row2"><button type="button" class="pill" id="p-prev">Previous</button><span id="p-c" role="status"></span><button type="button" class="pill" id="p-next">Next</button></div><p class="note">Roy Electricals and its numbers are made up.</p>',
  geth='What we make',
  get=[('Pitch decks', 'For investors, banks and partners.'), ('Company profiles', 'The document people ask for before they meet you.'), ('Sales presentations', 'Built around the customer’s problem, not your history.'), ('Proposals', 'Clear scope, clear price and a clear next step.'), ('Charts and diagrams', 'Your numbers, drawn so that the point is obvious.'), ('A template', 'So that your own slides match from now on.')],
  steps=[('The story', 'Who is in the room, and what should they do afterwards?'), ('The outline', 'One line for each slide, agreed before any design.'), ('The design', 'In your brand, and easy to read from the back row.'), ('The handover', 'An editable file, plus a PDF to send.')],
  tips=[('One idea per slide', 'If you need the word “and” to explain it, it is two slides.'), ('Say the point in the title', '“Sales doubled in three years” beats “Sales data”.'), ('End with the ask', 'Tell people exactly what you want them to say yes to.')],
  faq=[('Can you work from my old slides?', 'Yes. Send what you have, however messy. We will sort out what stays.'), ('Will I be able to edit it?', 'Yes. Tell us whether you use PowerPoint, Google Slides or something else, and you will get an editable file for it.'), ('Can you help with the content too?', 'Yes. We help you shape and write it. The facts and numbers have to come from you, and they need to be true.'), ('My meeting is very soon. Can you help?', 'Tell us the date first. We will say honestly what can be done by then.')],
  pairs=['logo-and-branding', 'cards-and-print', 'ui-ux-design']),

 dict(slug='monthly-care', need='n5', demo='care', name='Monthly care', b='#7fd3c8', c='#0b2b2a',
  title='Monthly Website Care and Updates', desc='Monthly website care for small businesses: new products and photos, new pages, small fixes, and a short report on clicks and enquiries.',
  h1='We look after it, so you can run the shop', lead='New products, fresh photos, small fixes and a report short enough to read over tea.',
  cta='Look after my website', wa='Hello! I need monthly care for my website.',
  panel='<div class="row2"><h2 style="margin:0">Your month on one page</h2>' + seg('k-seg', [2, ('oct', 'Oct'), ('nov', 'Nov'), ('dec', 'Dec')]) + '</div><div class="kp"><div><b id="k1"></b><span>Visits from search</span></div><div><b id="k2"></b><span>WhatsApp enquiries</span></div><div><b id="k3"></b><span>Phone calls</span></div></div><div class="kbar" aria-hidden="true"><div>Visits<i id="h1"></i></div><div>WhatsApp<i id="h2"></i></div><div>Calls<i id="h3"></i></div></div><ul class="did" id="did"></ul><p class="note">A sample report with made-up numbers. Each bar has its own scale.</p>',
  geth='What we do each month',
  get=[('Updates', 'New products, prices, photos and holiday hours.'), ('New pages', 'For things people search for or keep asking about.'), ('Small fixes', 'Broken links, slow pages and anything that looks odd on a new phone.'), ('Reviews', 'A gentle nudge to happy customers, and help with replies.'), ('Renewals', 'We remind you before your domain or hosting runs out.'), ('One-page report', 'Visits, enquiries, what we did and what is next.')],
  steps=[('Agree the list', 'What you need each month, at a fixed price.'), ('Send things as they come', 'A WhatsApp message with a photo is enough.'), ('We update', 'And check that it looks right on phones.'), ('Read the report', 'One page at the end of the month.')],
  tips=[('Old prices cost sales', 'Nothing annoys a customer like a price that is not true any more.'), ('Holiday hours matter', 'A closed shutter after a long drive is a lost customer. Update your hours before each festival.'), ('Know your renewal date', 'If your domain lapses, your website and email can stop, and someone else may buy it.')],
  faq=[('Is there a long contract?', 'We agree the notice period with you in writing before we start. Your website stays yours if you leave.'), ('You did not build my website. Can you still look after it?', 'Often, yes. We check how it is built first, then tell you what we can and cannot do.'), ('What if I need nothing one month?', 'We still check that everything works and send the report. If it keeps happening, you may need a smaller plan.'), ('Can I see the numbers myself?', 'Yes. Search Console and your profile are in your name, so you can look whenever you like.')],
  pairs=['websites', 'local-seo', 'cards-and-print']),
]

# Pictures of our sample shop: file, width, height, description, caption
SHOW = {
 'websites': ('web', 1394, 850, 'Hawa & Sons website on a laptop and a phone, next to a teal table fan with brass blades', 'One website, two screens. The laptop page sells fans. The phone page gets the broken ones fixed.'),
 'logo-and-branding': ('logo', 1000, 1000, 'Hawa & Sons logo: three orange fan blades above the name, on a dark teal wall', 'Three blades, one name. It works on a wall, a stamp and a WhatsApp photo.'),
 'cards-and-print': ('print', 1000, 1000, 'Visiting cards, a folded pamphlet and a carry bag for Hawa & Sons', 'Cards, a pamphlet and a bag that all belong to the same shop.'),
 'ui-ux-design': ('ux', 1000, 1000, 'Two phones showing a repair booking app', 'Booking a repair: one question on each screen, then a face and a time.'),
 'local-seo': ('seo', 1000, 1000, 'A large teal map pin with the fan logo, standing taller than the pins around it', 'The aim is simple. Be the pin people notice.'),
 'presentations': ('deck', 1394, 850, 'Three slides from a Hawa & Sons pitch deck, standing in a row', 'One point on each slide, big enough to read from the back.'),
 'monthly-care': ('care', 1000, 1000, 'A desk calendar for April with four days marked, next to a teal table fan', 'A few marked days a month keep a website fresh.'),
}
def show(slug):
    f, w, h, alt, cap = SHOW[slug]
    return f'<figure class="fig{" wide3" if w > h else ""}"><img src="../../img/3d/{f}.webp" width="{w}" height="{h}" loading="lazy" alt="{html.escape(alt)}"><figcaption>{cap} Hawa &amp; Sons is our sample brand.</figcaption></figure>'

home = (ROOT / 'index.html').read_text()
nav = re.search(r'<nav id="nav".*?</nav>', home, re.S)[0]
foot = re.search(r'<footer.*?</footer>', home, re.S)[0]
cards = {m[1]: m[0] for m in re.finditer(r'<article class="po[^>]*>(?:(?!</article>).)*?href="services/([\w-]+)/".*?</article>', home, re.S)}
cases = re.search(r'<div class="cases">.*?</article>\s*</div>', home, re.S)[0]
assert len(cards) == len(PAGES) == 7, (len(cards), len(PAGES))
UP = '../../'

def rel(s, UP=UP):
    s = re.sub(r'href="#top"', f'href="{UP}"', s)
    s = re.sub(r'href="#(\w+)"', rf'href="{UP}#\1"', s)
    s = s.replace('href="about/"', f'href="{UP}about/"').replace('href="blog/"', f'href="{UP}blog/"')
    return s.replace('src="img/', f'src="{UP}img/').replace('href="services/', f'href="{UP}services/').replace('back to top', 'home')

EXTRA['websites'] = f'<section class="band"><div class="in"><div class="head"><h2>Websites we have built</h2><p>All live. Open them on your phone and be strict.</p></div>{rel(cases)}</div></section>'

for p in PAGES:
    here = f'{SITE}services/{p["slug"]}/'
    e = html.escape
    ask = f'{UP}?need={p["need"]}#hello'
    n = rel(nav).replace(f'href="{UP}#hello" data-want>Start my website', f'href="{ask}">{p["cta"]}').replace(f'services/{p["slug"]}/"', f'services/{p["slug"]}/" aria-current="page"')
    ld = [{'@context': 'https://schema.org', '@type': 'Service', 'name': p['title'], 'description': p['desc'], 'url': here, 'provider': {'@type': 'ProfessionalService', 'name': 'Phataphat', 'url': SITE, 'telephone': '+918653157139'}},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE}, {'@type': 'ListItem', 'position': 2, 'name': p['name'], 'item': here}]}]
    pairs = ''.join(re.sub(r'<button type="button" class="add".*?</button>', '', rel(cards[s])).replace('po wide', 'po').replace('po last3', 'po') for s in p['pairs'])
    out = f'''<!DOCTYPE html>
<html lang="en">
<head>
<!-- Written by tools/build-services.py. Edit that file, not this one. -->
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(p["title"])} | Phataphat</title>
<meta name="description" content="{e(p["desc"])}">
<link rel="canonical" href="{here}">
<meta property="og:type" content="website">
<meta property="og:url" content="{here}">
<meta property="og:title" content="{e(p["h1"])} | Phataphat">
<meta property="og:description" content="{e(p["desc"])}">
<meta property="og:image" content="{SITE}img/share.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{p["b"]}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="icon" href="{UP}img/mark.svg" type="image/svg+xml">
<link rel="preload" href="{UP}fonts/mona-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{UP}fonts/figtree.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{UP}css/style.css?v={V}">
<link rel="stylesheet" href="{UP}css/service.css?v={V}">
</head>
<body class="sv" data-demo="{p["demo"]}" style="--b:{p["b"]};--c:{p["c"]}">
<a class="skip" href="#main">Skip to content</a>
{n}

<header class="sh" id="top"><div class="shin">
  <div>
    <p class="crumb"><a href="{UP}#services">All services</a></p>
    <h1>{p["h1"]}</h1>
    <p class="lead">{p["lead"]}</p>
    <div class="go"><a class="btn" href="{ask}">{p["cta"]}</a><a data-wa="{e(p["wa"])}" href="https://wa.me/918653157139" target="_blank" rel="noopener">Ask on WhatsApp</a></div>
  </div>
  <div class="demo">{p["panel"]}</div>
</div></header>

<main id="main">
{EXTRA[p["slug"]]}
<section class="band blush"><div class="in"><h2>{p["geth"]}</h2><div class="kit{" kw" if SHOW[p["slug"]][1] > SHOW[p["slug"]][2] else ""}">{show(p["slug"])}<div class="get">{"".join(f"<div><h3>{t}</h3><p>{d}</p></div>" for t, d in p["get"])}</div></div></div></section>
<section class="band"><div class="in"><h2>How it goes</h2><ol class="path">{"".join(f'<li style="--i:{i}"><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(p["steps"]))}</ol></div></section>
<section class="band blush">{ready(p)}</section>
<section class="band tips"><div class="in"><h2>Good to know, whoever you hire</h2><ul>{"".join(f"<li><strong>{t}</strong>{d}</li>" for t, d in p["tips"])}</ul>{reads(p["slug"])}</div></section>
<section class="band"><div class="in qa"><h2>Common questions</h2><div>{"".join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(p["faq"]))}</div></div></section>
<section class="band blush"><div class="in"><h2>Goes well with</h2><div class="pairs">{pairs}</div></div></section>
<section class="band dark last"><h2>Ready when you are</h2><p>Tell us what you need and you get a fixed price in writing before any work starts. You will be working with Mehul Agarwal, founder of Elara. <a href="{UP}about/">Read about us</a></p><div class="go"><a class="btn hot" href="{ask}">{p["cta"]}</a><a class="btn line" data-wa="{e(p["wa"])}" href="https://wa.me/918653157139" target="_blank" rel="noopener">Ask on WhatsApp</a></div></section>
</main>
{rel(foot)}

<div class="dock" id="dock"><a class="btn hot" href="{ask}">{p["cta"]}</a><a class="btn line" href="tel:+918653157139">Call</a></div>
<script src="{UP}js/common.js?v={V}"></script>
<script src="{UP}js/service.js?v={V}"></script>
</body>
</html>
'''
    d = ROOT / 'services' / p['slug']
    d.mkdir(parents=True, exist_ok=True)
    (d / 'index.html').write_text(out)

# ---------- About page
AUP = '../'
LI = 'https://www.linkedin.com/in/mehul-agarwal-4b484717a/'
STORY = [
 ('School in Durgapur', '2006 to 2018', 'Twelve years of it, in the same town as our first two client websites.'),
 ('Computer science at VIT, Vellore', '2018 to 2022', 'So he knows how a website is built, as well as how it should look.'),
 ('Product designer at Dyte, Bengaluru', '2021 to 2023', 'He led the redesign of its developer portal after talking to more than 25 developers, and built its design system.'),
 ('Master’s in Human-Computer Interaction, Indiana University', '2023 to 2025', 'Two years of studying how people use technology, and where they give up.'),
 ('Product designer at Lightmatter, USA', '2024', 'He set up the company’s design system.'),
 ('Founder of Elara', 'Now', 'An AI personal stylist, with an app for shoppers and a version for online stores.'),
]
HOLD = [
 ('The price is fixed, in writing', 'You approve it before we start. If you ask for something extra later, we agree a price for that first.'),
 ('A draft in 48 hours', 'For websites, counted from when we have your product list, photos and contact details.'),
 ('It all belongs to you', 'The domain, files and accounts are in your name. If you leave, they leave with you.'),
 ('Nothing prints without your yes', 'You check every word and number on a final proof before it goes to the printer.'),
 ('No promises about being number one', 'Nobody controls search rankings. We do the work and show you the clicks and enquiries.'),
 ('Made-up things are labelled', 'Hawa &amp; Sons and Roy Electricals on this website are our inventions, and we say so.'),
]
ld = {'@context': 'https://schema.org', '@type': 'AboutPage', 'url': SITE + 'about/', 'mainEntity': {'@type': 'ProfessionalService', 'name': 'Phataphat', 'url': SITE, 'telephone': '+918653157139', 'founder': {'@type': 'Person', 'name': 'Mehul Agarwal', 'sameAs': [LI], 'jobTitle': 'Founder and designer'}}}
an = rel(nav, AUP).replace('href="../about/"', 'href="../about/" aria-current="page"')
desc = 'Phataphat designs websites, logos and print for local businesses. Meet Mehul Agarwal, who runs it, see why he started it and what you can hold us to.'
about = f'''<!DOCTYPE html>
<html lang="en">
<head>
<!-- Written by tools/build-services.py. Edit that file, not this one. -->
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>About Us: Who Runs Phataphat, and Why | Phataphat</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}about/">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}about/">
<meta property="og:title" content="Good shops deserve good websites | About Phataphat">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}img/share.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f4f1fc">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="icon" href="../img/mark.svg" type="image/svg+xml">
<link rel="preload" href="../fonts/mona-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../fonts/figtree.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../css/style.css?v={V}">
<link rel="stylesheet" href="../css/service.css?v={V}">
</head>
<body class="ab">
<a class="skip" href="#main">Skip to content</a>
{an}

<header class="ah" id="top"><div class="in">
  <h1>Good shops deserve good websites</h1>
  <p>Phataphat designs logos, print and websites for local businesses, and explains all of it in plain words.</p>
</div><div class="in"><img src="../img/3d/desk.webp" width="1800" height="1000" fetchpriority="high" alt="A desk with a sketchbook of our logo, a cut-out letter p, colour samples, a pencil, a phone and a glass of chai"></div></header>

<main id="main">
<section class="band" id="why"><div class="in who">
  <h2>Why we started</h2>
  <div>
    <p class="big">Many good businesses look smaller online than they really are.</p>
    <p>The sweets are gone by noon. The mechanic has a queue. The tailor knows every customer by name. Then somebody new looks them up on a phone and finds an old page, a wrong number or nothing at all.</p>
    <p>Large companies have whole teams to stop that from happening. A family business usually gets a ready-made template, or a quote full of words nobody explains.</p>
    <p>Mehul loves this craft and has practised it inside technology companies in India and the United States. He started Phataphat to put the same care into the businesses around the corner.</p>
  </div>
</div></section>

<section class="band blush" id="who"><div class="in">
  <div class="head"><h2>Who runs it</h2><p>Mehul Agarwal, founder and designer. This is how he got here.</p></div>
  <ol class="life">{"".join(f'<li><span>{w}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for t, w, d in STORY)}</ol>
  <div class="after"><p>Away from the screen it is cricket, Formula 1 and Hindi films, so feel free to start there.</p><a class="btn line" href="{LI}" target="_blank" rel="noopener">Mehul on LinkedIn</a></div>
</div></section>

<section class="band dark" id="promises"><div class="in">
  <div class="head"><h2>What you can hold us to</h2><p>Save this page. If we ever forget one of these, send it back to us.</p></div>
  <div class="hold6">{"".join(f"<div><h3>{t}</h3><p>{d}</p></div>" for t, d in HOLD)}</div>
</div></section>

<section class="band" id="check"><div class="in who">
  <h2>We are new, so please check us</h2>
  <div>
    <p class="big">Phataphat is a new name. The work behind it is not. Here is how to find out for yourself, before you spend anything.</p>
    <ol class="chk">
      <li><h3>Open the websites we built</h3><p>Use your own phone and your own patience. Try <a href="https://udaipurtiles.in/" target="_blank" rel="noopener">udaipurtiles.in</a>, <a href="https://bhagatjeesteels.com/" target="_blank" rel="noopener">bhagatjeesteels.com</a> and <a href="https://joinelara.com/" target="_blank" rel="noopener">joinelara.com</a>.</p></li>
      <li><h3>Look Mehul up</h3><p>His studies and past jobs are on <a href="{LI}" target="_blank" rel="noopener">LinkedIn</a>.</p></li>
      <li><h3>Ask an awkward question</h3><p>Call <a href="tel:+918653157139">+91 86531 57139</a> and ask what we would not do for you. The answer will tell you a lot.</p></li>
      <li><h3>Compare our price</h3><p>You get ours in writing. Take your time and show it to someone you trust.</p></li>
    </ol>
  </div>
</div></section>

<section class="band blush" id="help"><div class="in who">
  <h2>Who else is involved</h2>
  <div><p class="big">Printing is done by vendors we work with.</p><p>Cards, pamphlets, banners and boards are designed by us and printed by them. We place the order, check it against the proof you approved and deal with them if anything is wrong, so you only have to talk to us.</p></div>
</div></section>

<section class="band dark last"><h2>Tell us about your shop</h2><p>What you sell, who buys it, and what you wish more people knew. That is enough to begin.</p><div class="go"><a class="btn hot" href="../#hello">Start with one sentence</a><a class="btn line" href="tel:+918653157139">Call us</a></div></section>
</main>
{rel(foot, AUP)}

<div class="dock" id="dock"><a class="btn hot" href="../#hello">Start my website</a><a class="btn line" href="tel:+918653157139">Call</a></div>
<script src="../js/common.js?v={V}"></script>
<script src="../js/service.js?v={V}"></script>
</body>
</html>
'''
(ROOT / 'about').mkdir(exist_ok=True)
(ROOT / 'about' / 'index.html').write_text(about)

# ---------- Blog
def seo_check():
    """Stop the build if an article misses the search basics."""
    bad, seen = [], {}
    for a in ARTICLES:
        say = lambda t: bad.append(f'{a["slug"]}: {t}')
        words = lambda s: {w.rstrip('s') for w in re.findall(r'[a-z0-9]+', re.sub(r'<[^>]+>', ' ', s).lower())}  # shop and shops count as one
        if len(a['seo']) > 60: say(f'seo is {len(a["seo"])} characters, 60 at most')
        if not 120 <= len(a['desc']) <= 160: say(f'desc is {len(a["desc"])} characters, aim for 140 to 155')
        if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+){1,6}', a['slug']): say('slug should be 2 to 7 short lowercase words')
        key = words(a['find']) - {'a', 'an', 'the', 'on', 'in', 'for', 'to', 'of', 'is', 'your', 'my', 'you', 'what', 'how', 'who', 'i'}
        for part, text in (('seo', a['seo']), ('desc or short', a['desc'] + ' ' + a['short'])):
            if not key <= words(text): say(f'{part} is missing {sorted(key - words(text))} from find')
        if a['find'].lower() in seen: say(f'same find as {seen[a["find"].lower()]}')
        seen[a['find'].lower()] = a['slug']
        if a['body'].count('<h2') < 3: say('needs at least three h2 headings')
        links = re.findall(r'href="\.\./([^/"]+)/"', a['body'])
        if not links: say('needs a link to another article, as ../slug/')
        for l in links:
            if l not in {x['slug'] for x in ARTICLES}: say(f'links to {l}, which does not exist')
        if len(a['alt']) < 25: say('alt text is too short')
        for x in ('webp', 'jpg'):
            f = ROOT / 'img/blog' / f'{a["pic"]}.{x}'
            if not f.exists(): say(f'{f.name} is missing')
            elif f.stat().st_size > 200_000: say(f'{f.name} is over 200 KB')
    if len({a['slug'] for a in ARTICLES}) < len(ARTICLES): bad.append('two articles share a slug')
    if bad: sys.exit('Search basics to fix first:\n  ' + '\n  '.join(bad))
seo_check()
def plain(s): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s)).strip()
for a in ARTICLES:
    a['mins'] = max(1, round(len((a['short'] + ' ' + plain(a['body'])).split()) / 210))
    a['cups'] = 'half a cup' if a['mins'] <= 2 else 'one cup' if a['mins'] <= 5 else 'two cups'
    d = datetime.date.fromisoformat(a['date']); a['day'] = f'{d.day} {d:%B %Y}'
CHAI = '<svg class="cup" viewBox="0 0 24 28" aria-hidden="true"><path class="tea" d="M5.1 9h13.8l-1.7 15.4a1.6 1.6 0 0 1-1.6 1.4H8.4a1.6 1.6 0 0 1-1.6-1.4z"/><path d="M3.6 2h16.8l-2.5 22.6A1.9 1.9 0 0 1 16 26.3H8a1.9 1.9 0 0 1-1.9-1.7z" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/></svg>'
meta = lambda a: f'<p class="rt">{CHAI}<span>{a["mins"]} minutes, about {a["cups"]} of chai</span></p>'
pic = lambda a, up, lazy=True: f'<img src="{up}img/blog/{a["pic"]}.webp" width="1500" height="1000"{" loading=" + chr(34) + "lazy" + chr(34) if lazy else " fetchpriority=" + chr(34) + "high" + chr(34)} alt="{html.escape(a["alt"])}">'
def post(a, up, h='h3', cls=''):
    return f'<article class="pc{cls}">{pic(a, up)}<div><p class="tp">{a["topic"]}</p><{h}><a href="{up}blog/{a["slug"]}/">{a["title"]}</a></{h}><p class="ds">{a["desc"]}</p>{meta(a)}</div></article>'

def shell(title, desc, url, og, image, ld, theme, up, cls, style, body, cta=('#hello', 'Start my website')):
    e = html.escape
    n = rel(nav, up)
    n = n.replace(f'href="{up}blog/"', f'href="{up}blog/" aria-current="page"') if cls == 'bi' else n
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<!-- Written by tools/build-services.py. The words are in tools/blog.py. -->
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{'website' if cls == 'bi' else 'article'}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(og)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}{image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{theme}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="icon" href="{up}img/mark.svg" type="image/svg+xml">
<link rel="preload" href="{up}fonts/mona-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{up}fonts/figtree.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}css/style.css?v={V}">
<link rel="stylesheet" href="{up}css/service.css?v={V}">
<link rel="stylesheet" href="{up}css/blog.css?v={V}">
</head>
<body class="{cls}"{style}>
<a class="skip" href="#main">Skip to content</a>
{n}

{body}
{rel(foot, up)}

<div class="dock" id="dock"><a class="btn hot" href="{up}#hello">{cta[1]}</a><a class="btn line" href="tel:+918653157139">Call</a></div>
<script src="{up}js/common.js?v={V}"></script>
<script src="{up}js/service.js?v={V}"></script>
<script src="{up}js/blog.js?v={V}"></script>
</body>
</html>
"""
PUB = {'@type': 'Organization', 'name': 'Phataphat', 'url': SITE, 'logo': {'@type': 'ImageObject', 'url': SITE + 'img/share.jpg'}}
SV = {p['slug']: p for p in PAGES}
for i, a in enumerate(ARTICLES):
    up, here = '../../', f'{SITE}blog/{a["slug"]}/'
    e = html.escape
    ld = [{'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': a['title'], 'description': a['desc'], 'image': f'{SITE}img/blog/{a["pic"]}.webp', 'datePublished': a['date'], 'dateModified': a.get('updated', a['date']), 'author': {'@type': 'Organization', 'name': 'Phataphat', 'url': SITE + 'about/'}, 'publisher': PUB, 'mainEntityOfPage': here, 'inLanguage': 'en-IN'},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'name': t, 'item': u} for n, (t, u) in enumerate([('Home', SITE), ('Blog', SITE + 'blog/'), (a['title'], here)])]}]
    slug, ask_h, ask_p = a['service']; sp = SV[slug]
    after = ARTICLES[i + 1:] + ARTICLES[:i]  # the next ones down the list, so older articles keep getting links
    nxt = [x for x in after if x['topic'] == a['topic']][:1]; nxt += [x for x in after if x not in nxt][:2 - len(nxt)]
    import urllib.parse as up_
    share = 'https://wa.me/?text=' + up_.quote(f'{a["title"]} {here}')
    body = f"""<header class="ph" id="top"><div class="in phg">
  <div><p class="crumb"><a href="{up}blog/">All articles</a></p><h1>{a['title']}</h1>{meta(a)}</div>
  {pic(a, up, False)}
</div></header>

<main id="main">
<article class="in art">
  <aside><p class="by">By <a href="{up}about/">Phataphat</a><br><time datetime="{a['date']}">{a['day']}</time></p><a class="btn line" href="{share}" target="_blank" rel="noopener">Send on WhatsApp</a></aside>
  <div class="prose"><p class="short"><strong>The short answer</strong>{a['short']}</p>{a['body']}</div>
</article>
<section class="band dark last"><h2>{ask_h}</h2><p>{ask_p}</p><div class="go"><a class="btn hot" href="{up}services/{slug}/">See {sp['name'] if slug == 'local-seo' else sp['name'].lower()}</a><a class="btn line" data-wa="{e(sp['wa'])}" href="https://wa.me/918653157139" target="_blank" rel="noopener">Ask on WhatsApp</a></div></section>
<section class="band blush"><div class="in"><div class="head"><h2>Still some chai left?</h2><p>Two more for your next break.</p></div><div class="pcs">{''.join(post(x, up) for x in nxt)}</div></div></section>
</main>"""
    d = ROOT / 'blog' / a['slug']; d.mkdir(parents=True, exist_ok=True)
    (d / 'index.html').write_text(shell(a['seo'] + (' | Phataphat' if len(a['seo']) <= 48 else ''), a['desc'], here, a['title'], f'img/blog/{a["pic"]}.jpg', ld, a['tint'], up, 'bp', f' style="--b:{a["tint"]};--c:{a["ink"]}"', body))

bdesc = 'Short, practical articles for shop owners: getting found on Google, owning your website, asking for reviews, and printing cards that work.'
ld = {'@context': 'https://schema.org', '@type': 'Blog', 'name': 'The Phataphat blog', 'url': SITE + 'blog/', 'description': bdesc, 'publisher': PUB, 'blogPost': [{'@type': 'BlogPosting', 'headline': a['title'], 'url': f'{SITE}blog/{a["slug"]}/', 'datePublished': a['date']} for a in ARTICLES]}
older = ''.join(f'<li><a href="{x["slug"]}/">{x["title"]}</a><span>{x["topic"]}</span></li>' for x in ARTICLES[13:])
older = f'<div class="older"><h2>Earlier articles</h2><ul>{older}</ul></div>' if older else ''
body = f"""<header class="bh" id="top"><img src="../img/blog/chai.webp" width="1600" height="1300" fetchpriority="high" alt="A glass of milky chai with two biscuits beside it"><div class="in"><h1>Read it over chai</h1><p>Short, useful articles for people who run a shop. Plain words, and things you can do today without paying anyone.</p></div></header>

<main id="main">
<section class="band"><div class="in">{post(ARTICLES[0], '../', 'h2', ' big')}<div class="pcs">{''.join(post(x, '../', 'h2') for x in ARTICLES[1:13])}</div>{older}</div></section>
<section class="band dark last"><h2>What should we explain next?</h2><p>Send us the thing about websites, logos or Google that nobody has explained to you properly. We will answer you, and it may become an article.</p><div class="go"><a class="btn hot" data-wa="Hello! Here is something I would like you to explain: " href="https://wa.me/918653157139" target="_blank" rel="noopener">Ask on WhatsApp</a></div></section>
</main>"""
(ROOT / 'blog').mkdir(exist_ok=True)
(ROOT / 'blog' / 'index.html').write_text(shell('Blog: Websites and Google for Shop Owners | Phataphat', bdesc, SITE + 'blog/', 'Read it over chai | The Phataphat blog', 'img/blog/chai.jpg', ld, '#ff8a55', '../', 'bi', '', body))

# The home page shows the first three
sec = f'<section class="band blush" id="read"><div class="in"><div class="head"><h2>Read it over chai</h2><p>Useful things for shop owners, in plain words. <a href="blog/">All articles</a></p></div><div class="pcs three">{"".join(post(x, "") for x in ARTICLES[:3])}</div></div></section>'
home2 = re.sub(r'(<!-- blog: [^>]*-->).*?(<!-- /blog -->)', lambda m: m[1] + '\n' + sec + '\n' + m[2], home, flags=re.S)
assert 'id="read"' in home2
(ROOT / 'index.html').write_text(home2)

MOD = {f'{SITE}blog/{a["slug"]}/': a.get('updated', a['date']) for a in ARTICLES}
MOD[SITE + 'blog/'] = max(MOD.values())
urls = [SITE, SITE + 'about/', SITE + 'blog/'] + [f'{SITE}blog/{a["slug"]}/' for a in ARTICLES] + [f'{SITE}services/{p["slug"]}/' for p in PAGES]
(ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{u}</loc>' + (f'<lastmod>{MOD[u]}</lastmod>' if u in MOD else '') + '</url>\n' for u in urls) + '</urlset>\n')
(ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nDisallow: /tools/\n\nSitemap: {SITE}sitemap.xml\n')

# The page for addresses that do not exist. It can open at any depth, so every link starts with /
nf = f"""<main id="main" class="nf"><div class="in"><h1>Galat dukaan!</h1><p>There is no page at this address. It may have moved, or the link has a spelling mistake. The right shops are all open:</p><div class="go"><a class="btn hot" href="/">Go to the home page</a><a class="btn line" href="/blog/">Read the blog</a><a class="btn line" href="/#hello">Contact us</a></div></div></main>"""
nf = shell('Page not found | Phataphat', 'There is no page at this address.', SITE, 'Page not found', 'img/share.jpg', {'@context': 'https://schema.org', '@type': 'WebPage', 'name': 'Page not found'}, '#1b0f4d', '/', 'bp', ' style="--b:#1b0f4d;--c:#fff"', nf)
nf = re.sub(r'<link rel="canonical"[^>]*>|<meta property="og:url"[^>]*>', '', nf).replace('<meta name="theme-color"', '<meta name="robots" content="noindex">\n<meta name="theme-color"', 1)
(ROOT / '404.html').write_text(nf)
print('Wrote', len(PAGES), 'service pages, the about page,', len(ARTICLES), 'articles and sitemap.xml')
