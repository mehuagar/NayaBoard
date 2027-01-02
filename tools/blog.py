"""The blog: every word of it. Run  python3 tools/build-services.py  after a change.

To add an article, put a new dict at the TOP of ARTICLES. The first one is the big one
on the blog's front page, and the first three show on the home page. It needs pictures
at img/blog/<pic>.webp and .jpg: see tools/covers/covers.py. Dates are year-month-day.
Then run tools/build-services.py and tools/check.py.

Every article also needs one or two pictures inside the text, placed with picture() next to
the words they explain. Each should show something that is hard to say in words.

find is the main thing people would type into Google to reach the article. No two
articles may share one. The builder stops if the search basics are missing.
"""
LINK = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
G = 'https://support.google.com/business/answer/'


def copy(label, text):
    """A message the reader can copy with one tap."""
    return f'<figure class="msg"><figcaption>{label}</figcaption><p>{text}</p><button type="button" class="btn" data-copy>Copy this message</button></figure>'


def picture(name, alt, caption):
    """A 1500 x 1000 picture inside an article: img/blog/<name>.webp, made with tools/covers/covers.py."""
    return f'<figure class="shot"><img src="../../img/blog/{name}.webp" width="1500" height="1000" loading="lazy" alt="{alt}"><figcaption>{caption}</figcaption></figure>'


def ticks(title, note, items, done):
    """A tick list that counts itself. done: what it says at none, some and all."""
    return (f'<section class="tally" data-none="{done[0]}" data-some="{done[1]}" data-all="{done[2]}"><h2>{title}</h2><p>{note}</p><div class="ticks">'
            + ''.join(f'<label><input type="checkbox"><span>{i}</span></label>' for i in items)
            + f'</div><p class="tot" role="status">{done[0]}</p></section>')


ARTICLES = [
 dict(slug='shop-board-letter-size', find='shop board letter size', pic='board', tint='#a8ebcf', ink='#1b0f4d', date='2027-01-02', topic='Signboards',
  title='How big should the letters on your shop board be?',
  seo='Shop Board Letter Size: How Many Inches Do You Need?',
  desc='Work out the right letter size for your shop board in inches. A simple rule, a distance table, a worked example and a message to send your sign maker.',
  alt='A dark blue shop board with an orange frame, three small lamps and big yellow letters Aa, with a tape measure standing beside them',
  short='Allow one inch of letter height for every 10 feet between the board and the person reading it. Across a 20-foot lane, 2 inches is enough. To be read comfortably from 100 feet down the road, the shop name needs letters about 10 inches tall.',
  body=f"""
<p>The sign maker will ask how big you want the board. Almost nobody asks how big you want the letters. That is how a shop ends up with a ten-foot board, a fine photo of a ceiling fan, and a name that can be read only by people already standing at the counter.</p>
<p>So decide the letters first. The board comes after.</p>

<h2>The one-inch rule</h2>
<p>Sign makers commonly work with {LINK("https://www.signs.com/blog/?p=16381", "one inch of letter height for every 10 feet")} of distance. That size is comfortable to read. The International Sign Association gives {LINK("https://signs.org/resources/buying-a-sign/factors-of-sign-effectiveness/design-and-placement-of-signs/", "one inch for every 25 feet as the minimum")}. Below that, people are guessing.</p>
<p>Here are both sizes in inches, worked out for you:</p>
<div class="tw"><table>
<tr><th scope="col">Read from</th><th scope="col">Good size</th><th scope="col">Minimum</th></tr>
<tr><td>20 ft (6 m)<br><span style="font-weight:400">across a lane</span></td><td>2 in</td><td>1 in</td></tr>
<tr><td>40 ft (12 m)<br><span style="font-weight:400">a wider road</span></td><td>4 in</td><td>2 in</td></tr>
<tr><td>60 ft (18 m)<br><span style="font-weight:400">a few shops away</span></td><td>6 in</td><td>2.5 in</td></tr>
<tr><td>100 ft (30 m)<br><span style="font-weight:400">down the road</span></td><td>10 in</td><td>4 in</td></tr>
<tr><td>150 ft (45 m)<br><span style="font-weight:400">from the crossing</span></td><td>15 in</td><td>6 in</td></tr>
</table></div>
<p>These are guides, not laws. Thin or fancy letters, weak colours and poor light all need a bigger size.</p>

<h2>How do I measure the distance?</h2>
<p>Walk to the place where you want a new customer to notice you: the crossing, the bus stop, the other side of the road. Then walk back to your door and count your steps. Measure one normal step with a tape and multiply. It is not perfect, but it is much better than “thoda bada kar dijiye”.</p>
<p>Use this distance for the shop name only. What you sell and the phone number can be smaller, because people read those once they are closer.</p>

<h2>Will the name fit on the board?</h2>
<p>Here is a quick check for English letters in a plain, bold style. Multiply the number of letters by the height in inches, then take two-thirds of that. The answer is roughly how wide the name will be. Styles differ, so the sign maker’s drawing has the final word.</p>
<p>Take Roy Electricals, a shop we made up, with a board 10 feet wide and 3 feet tall. The name has 15 characters, counting the space.</p>
<ul>
<li><strong>At 9 inches tall</strong>, the name is about 90 inches wide. The board is 120 inches, so it fits with 15 inches free on each side. It is comfortable to read from about 90 feet.</li>
<li><strong>“Lights, fans and repairs”</strong> goes below it at 4 inches, for people across the road.</li>
<li><strong>One phone number</strong> goes at the bottom, also at 4 inches.</li>
</ul>
<p>If your name is twice as long, the letters must be about half as tall to fit on one line. Break the name into two lines, or make the main word big and the rest small. In “Roy Electricals and Hardware Stores”, people only need to spot “Roy Electricals”.</p>

<h2>Are capital letters easier to read?</h2>
<p>Usually not. In a {LINK("https://signsofthetimes.com/the-usscs-best-practices-standards/", "table from the United States Sign Council")}, capitals and small letters together can be read from further away than all capitals, in every combination listed. “Roy Electricals” also takes less width than “ROY ELECTRICALS”, so you can make it taller.</p>

<h2>What about Hindi and Bengali names?</h2>
<p>Measure the main body of the letters, not the whole line. Hindi and Bengali have signs above and below the letters, as in की and कु. If the sign maker measures from the very top to the very bottom, the part people read comes out smaller than you asked for. Show them on the drawing which height you mean.</p>
{picture('hindi-letter-height', 'The Hindi word kurti in dark blue letters on a white board. A yellow band with an orange arrow covers the letters from the top line to the foot, leaving out the signs above and below', 'Give the sign maker the height of the yellow band. The signs above and below it need extra space on the board.')}
<p>Check the local rules on language too. In 2025 Kolkata’s municipal corporation {LINK("https://www.outlookindia.com/national/bengali-now-mandatory-on-all-signboards-in-kolkata-civic-body-orders", "ordered Bengali at the top of signboards in the city")}, with other languages still allowed. Rules differ from place to place and can change, so ask your municipality before you pay for a board. Ask whether you need permission for its size or lights as well.</p>

<h2>Leave part of the board empty</h2>
<p>An empty patch looks like wasted money, so it gets filled with a tap, a tube light and three company logos. But the same Sign Council advises keeping {LINK("https://signsofthetimes.com/the-usscs-best-practices-standards/", "the words to about 40% of the board")} and leaving the other 60% open. The space is what makes the name stand out.</p>
{picture('shop-board-space', 'Two boards of the same size for a made-up shop, Roy Electricals. The top one is crowded with pictures, brand names and phone numbers. The lower one has only a big name, what the shop sells and one number', 'Two boards of the same size for our made-up shop. Hold your screen at arm’s length and see which name you can still read.')}
<p>Put dark letters on a light board or light letters on a dark one. If you are open after sunset, plan the light along with the board, not after it.</p>

<h2>Do most people walk past from the side?</h2>
<p>Then a flat board above the shutter is hard for them to read until they are right in front of it. For drivers, the International Sign Association says a flat sign needs to be {LINK("https://signs.org/resources/buying-a-sign/factors-of-sign-effectiveness/design-and-placement-of-signs/", "at least 70% larger")} than one that faces the traffic. In a market lane, a small second board that sticks out from the wall can do more than a bigger main board. Check with your landlord and the municipality first.</p>

<h2>Test it with an old calendar</h2>
<p>Last year’s wall calendar still has one job left. Turn the big sheets over and draw the first two letters of your name at full height with a thick black marker. Tape them to the shutter and walk to your spot. Ask somebody who does not know the plan to read them. If they squint, go bigger. This costs nothing, and a new board does not.</p>

<h2>What to send the sign maker</h2>
""" + copy('In English', 'Hello! I need a board for my shop. Board size: [10 x 3] feet. The letters of the shop name should be at least [9] inches tall. Before you make it, please send me a drawing with the height of every line marked in inches, and tell me the price with fitting and lights.')
   + copy('In Hinglish', 'Namaste! Mujhe dukaan ka board banwana hai. Board ka size [10 x 3] feet hai. Dukaan ke naam ke letters kam se kam [9] inch ke hone chahiye. Banane se pehle ek drawing bhej dijiye, jisme har line ki height inch mein likhi ho. Fitting aur light ke saath total price bhi bata dijiye.') + """
<p>When the board is up, take a clear photo of it in daylight and <a href="../google-your-own-shop/">add it to your Google listing</a>. Use the same name and spelling on <a href="../visiting-card-checklist/">your visiting card</a>, so that people know they have found the right shop.</p>""",
  service=('cards-and-print', 'Want the board designed for you?', 'We design it to be read from across the street, show you a drawing to approve, and get it made through our vendors.')),

 dict(slug='google-your-own-shop', find='shop on Google', pic='pin', tint='#cabffc', ink='#1b0f4d', date='2027-01-02', topic='Getting found',
  title='Google your own shop: five things to check today',
  seo='Is Your Shop Right on Google? Five Things to Check',
  desc='Search for your own shop on your phone and check the name, opening hours, phone number, photos and map pin. How to fix each one yourself, for free.',
  alt='A large orange map pin with five dark discs in front of it, each with a yellow tick',
  short='Search for your shop by name on your phone. Check five things: the name, the hours, the phone number, the photos and the pin on the map. If one is wrong, you can correct it yourself, and Google does not charge for it.',
  body=f'''
<p>A customer who wants your address will probably not ask you for it. They will type your shop’s name into a phone and believe whatever comes up. So it is worth seeing what they see.</p>
<p>Do it on your own phone first. Then ask a friend in another part of town to try, because Google also looks at {LINK(G + "7091?hl=en", "how far the person searching is from the business")}.</p>

<h2>1. The name</h2>
<p>It should match the name on your board. If the board says “Roy Electricals”, the listing should say “Roy Electricals”. (We made Roy up. The mistake is real.) Adding words such as “best” or “cheap” makes it look like an advertisement, and {LINK(G + "3038177", "Google’s guidelines")} ask for the real name of the business.</p>

<h2>2. The opening hours</h2>
<p>Wrong hours are worse than no hours. Somebody crosses town, finds the shutter down and does not come back. Set your normal week, including the day you stay closed. Then add special hours for Durga Puja, Diwali, Eid and any other day you open late or not at all.</p>

<h2>3. The phone number</h2>
<p>Tap the call button from another phone. Does it ring where you want it to? Old numbers stay on old listings for years, and nobody tells you, because nobody can reach you.</p>

<h2>4. The photos</h2>
<p>The most useful photo is the plainest one: your shop front in daylight, with the board readable and a little of the street on both sides. It helps a new customer recognise the place. (If the board is hard to read even in the photo, <a href="../shop-board-letter-size/">its letters may be too small</a>.) After that, add the inside, your main products, and the people a customer will meet.</p>
{picture('shop-front-photo', 'A small shop with a dark blue board that says Roy Electricals, between two plain buildings. White corner marks show the area to keep in the photo', 'Stand back until the whole board fits, with a bit of each neighbour and some road in front.')}

<h2>5. The pin on the map</h2>
<p>Tap Directions and follow the last hundred metres on the screen. A pin dropped in the next lane sends every new customer to your neighbour’s gate. If yours is off, move it to your door.</p>
{picture('map-pin-door', 'An orange map pin in front of a shop called Roy Electricals, marked with a green tick, and a grey pin in front of the next building, marked with a red cross', 'A few metres matter when every shutter in the lane looks the same.')}
''' + ticks('How does your shop score?', 'Tick what is already right.', ['The name matches the board', 'The hours are right, holidays too', 'The phone rings in the right place', 'The front of the shop is easy to recognise', 'The pin is at your door'], ['Nothing ticked yet. Start with the name.', 'out of 5. Fix the rest in the order above.', 'Five out of five. Now help your neighbour with theirs.']) + f'''

<h2>How to correct it</h2>
<p>The listing is called a Business Profile. {LINK(G + "2911778?hl=en", "Adding or claiming one costs nothing")}. If your shop is already on the map but you have never managed it:</p>
<ol>
<li>Open Google Maps on a computer and find your shop.</li>
<li>Choose <strong>Claim this business</strong>, then <strong>Manage now</strong>.</li>
<li>Pick one of the ways Google offers to check that you really run it, and follow the steps.</li>
<li>Once it is verified, correct the details.</li>
</ol>
<p>If it says somebody else already manages the listing, it may be a relative, an old employee or whoever made your last website. Google lets you ask the present owner to hand it over.</p>

<h2>Will this put me at the top?</h2>
<p>Nobody can promise that. Google says local results depend mainly on how well you match the search, how close you are, and how well known you are. It also says there is {LINK(G + "7091?hl=en", "no way to pay for a better local position")}. Complete and correct details give you a fair chance, and they stop you losing the customers who were already looking for you. When the details are right, <a href="../ask-for-google-reviews/">ask a few customers for an honest review</a>.</p>''',
  service=('local-seo', 'Want someone to sort it out for you?', 'We can claim, correct and complete your listing with you. The account stays in your name.')),

 dict(slug='who-owns-your-website', find='who owns your website', pic='key', tint='#ffd078', ink='#1b0f4d', date='2027-01-02', topic='Websites',
  title='Who really owns your website?',
  seo='Who Owns Your Website? Check Whose Name It Is In',
  desc='Do you really own your website? How to check whose name the domain is in, what you should have in your own hands, and how to ask for it back politely.',
  alt='A large dark blue key with an orange tag that says .in',
  short='Whoever controls the domain controls the website. Check that yours is registered in your name, with an email address you can open, and that you can log in to the account yourself.',
  body=f'''
<p>It usually comes out at a bad time. The developer has changed his number, the website is down, and the shop owner learns that the address on every card and bill belongs to somebody else.</p>
<p>Ten minutes today can prevent that.</p>

<h2>A website is three separate things</h2>
<p>Think of it as a shop.</p>
<ul>
<li><strong>The domain</strong> is your address, such as yourshop.in. You register it for a year or more and then renew it.</li>
<li><strong>The hosting</strong> is the rented space where the website sits.</li>
<li><strong>The files and words</strong> are everything inside: the pages, the photos and the design.</li>
</ul>
<p>You can move to a new space and change the fittings, and customers will still find you. If you lose the address, you start again. That is why the domain matters most.</p>
{picture('website-three-parts', 'Three white blocks. Domain holds a name plate that says yourshop.in, Hosting holds an empty room, and Files holds a carton of pages and photos', 'Ask about all three separately. They can be with three different companies.')}

<h2>Check whose name it is in</h2>
<p>For an address ending in .in, use the WHOIS search at {LINK("https://registry.in/", "registry.in")}, which is run for the whole country. For .com and most others, try {LINK("https://lookup.icann.org/", "lookup.icann.org")}. Look for two things:</p>
<ul>
<li><strong>The registrant.</strong> This is the owner. {LINK("https://registry.in/faqs", "The .in registry advises")} checking that it names you or someone authorised to act for your business.</li>
<li><strong>The registrar.</strong> This is the company it was bought from, and the one to call if anything goes wrong.</li>
</ul>
<p>Sometimes the owner’s details are hidden for privacy. In that case, ask for the bill and try to log in. If you can do neither, treat it as not yours yet.</p>
''' + ticks('What should be in your hands', 'Tick what you have today.', ['The domain is registered in my name', 'It uses an email address I can open', 'I can log in to the domain account', 'I know the renewal date', 'I know where the website is hosted', 'I have a copy of the photos and words'], ['Nothing ticked yet. Start with the domain.', 'out of 6. The domain comes first, then the rest.', 'All six. You own your website, and you can prove it.']) + f'''

<h2>If it is in somebody else’s name</h2>
<p>Stay friendly. Most of the time nobody meant any harm. It was simply quicker to buy it on their own account. Ask in writing, so that you both have a record.</p>
''' + copy('To your old developer', 'Hello! I am putting all our business accounts in one place. Could you please move our domain to my name and my email address, or send me the transfer code? I will pay any renewal fee that is due. Thank you for your help.') + f'''
<p>The transfer code, also called an auth code, works like a password for the domain. In the .in system, a registrar {LINK("https://registry.in/faqs", "has to give the code when the registrant asks for it")}. Notice the word “registrant”. If the domain is in another person’s name, that person has to ask.</p>
<p>A new domain often cannot be moved to another company for its first 60 days, so do not worry if you are told to wait.</p>

<h2>Do not let it expire</h2>
<p>Reminders go to the email address on the account. If that address is dead, you will never see them. Switch on automatic renewal and put the date in your phone as well.</p>
<p>When a .in domain is deleted, {LINK("https://registry.in/faqs", "the website and its email stop working")}. There is a 30-day period in which it can still be recovered. About five days after that, anyone can register it.</p>

<h2>Before you hire anyone, including us</h2>
<p>Ask one question: “Whose name will the domain be in?” The only good answer is yours, from the first day. Our list of <a href="../before-you-ask-for-a-website/">what to keep ready before you ask for a website</a> covers the rest.</p>''',
  service=('websites', 'Need a website that is really yours?', 'We register everything in your name from the start: domain, hosting and accounts.')),

 dict(slug='ask-for-google-reviews', find='ask for Google reviews', pic='star', tint='#1b0f4d', ink='#ffffff', date='2027-01-02', topic='Getting found',
  title='How to ask for Google reviews without feeling awkward',
  seo='How to Ask for Google Reviews: Messages to Copy',
  desc='When to ask, how to get your review link or QR code, three messages to copy in English and Hinglish, and the mistakes that break Google’s rules.',
  alt='Five shiny yellow stars standing in a row on a dark blue floor',
  short='Ask soon after the job is done, send a link that opens the right page, and say thank you whatever they write. Never offer a discount or a gift for a review, because Google does not allow it.',
  body=f'''
<p>Happy customers rarely think of writing a review. It is not that they mind. Nobody asked, and the phone went back in the pocket.</p>

<h2>Ask at the right moment</h2>
<p>The best time is soon after you have helped, while they still remember it. The fan works again. The blouse fits. The cake arrived in one piece. Say it in person first, then send the link, because nobody will search for the right page on their own.</p>

<h2>Get your link or QR code</h2>
<ol>
<li>Sign in to the Google account that manages your Business Profile and open the profile.</li>
<li>Choose <strong>Read reviews</strong>, then <strong>Get more reviews</strong>.</li>
<li>Copy the link, or save the QR code. Google says the {LINK(G + "16816815?hl=en", "QR code can only be made in a browser on a computer")} for now.</li>
</ol>
<p>Keep the link as a saved message on WhatsApp. Put the QR code near the counter, on the bill or inside the box.</p>
{picture('review-qr-places', 'A counter with a QR code on a stand, another on a bill from Roy Electricals and a third on a pink box, each with the words How did we do', 'Three good places for the code, shown with Roy Electricals, a shop we made up. The words welcome a complaint too. Print your own code, because this sample only opens this article.')}

<h2>Three messages you can use</h2>
''' + copy('After a purchase', 'Thank you for visiting us today! If you have a minute, would you write a few honest words about us on Google? It helps people nearby find the shop. Here is the link: [your link]')
   + copy('In Hinglish', 'Namaste! Aaj dukaan aane ke liye shukriya. Agar ek minute ho, toh Google pe apna sach-sach experience likh dijiye. Naye customers ko bahut madad milti hai. Link yeh raha: [your link]')
   + copy('After a repair or delivery', 'Hello! Just checking that everything is working well. If anything is wrong, tell me and I will fix it. We would also value an honest Google review, good or bad: [your link]') + f'''

<h2>What not to do</h2>
<ul>
<li><strong>No gifts or discounts.</strong> Google says {LINK(G + "3474122?hl=en-IN", "free or cheaper goods in return for reviews")} are not allowed. That includes asking someone to change or remove a bad one.</li>
<li><strong>No invented reviews.</strong> Not from you, your cousin or a service that sells them. Customers notice when ten strangers praise you in the same words on the same day.</li>
<li><strong>Do not ask only your fans.</strong> A few honest complaints among the praise make the praise easier to believe.</li>
</ul>

<h2>When a bad one arrives</h2>
<p>Wait until you are calm. You are really writing for the next hundred people who will read it. Check what happened, be polite, say what you will do and offer a number to call. Never share the customer’s private details, even to prove a point.</p>
''' + copy('A reply to a bad review', 'I am sorry your visit went this way. I would like to understand what happened and put it right. Please call me on [your number] and ask for [your name].') + '''
<p>If the review is fake or abusive, you can report it to Google instead. Being unhappy with your shop is not enough reason for Google to remove it.</p>

<h2>Make it a habit</h2>
<p>Asking one customer a day is easy to keep up, and a few new reviews every month look more natural than fifty in one week. While you are there, <a href="../google-your-own-shop/">check that the rest of your Google listing is right</a>.</p>''',
  service=('local-seo', 'Want more people nearby to find you?', 'We set up your profile, your review link and the pages that answer what people search for.')),

 dict(slug='visiting-card-checklist', find='what to put on a visiting card', pic='card', tint='#ffc1dc', ink='#1b0f4d', date='2027-01-02', topic='Print',
  title='What to put on a visiting card, and what to leave off',
  seo='What to Put on a Visiting Card: A Print Checklist',
  desc='What belongs on a visiting card, what makes it harder to remember, the size and bleed to ask your printer about, and a checklist to use before you approve it.',
  alt='Two visiting cards standing up, a dark blue one with the Phataphat logo and a white one for a made-up shop called Roy Electricals',
  short='Put your shop’s name, what you sell, one phone number and where to find you. Leave off almost everything else. If a stranger cannot say what you do after three seconds, the card has too much on it.',
  body='''
<p>Pick up your present card and hand it to somebody who does not know you. Count to three and take it back. Ask them what you sell.</p>
<p>If they can tell you, the card works. If they only remember that it was yellow, read on.</p>

<h2>What belongs on it</h2>
<ul>
<li><strong>Your shop’s name</strong>, as the biggest thing on the card.</li>
<li><strong>What you sell</strong>, in three to five words. “Lights, fans and repairs” is better than “All types of electrical solutions”.</li>
<li><strong>One phone number.</strong> Choose the one somebody always answers. If it is on WhatsApp too, say so.</li>
<li><strong>Your name</strong>, if customers deal with you.</li>
<li><strong>Where you are</strong>, with a landmark people really use. “Beside the post office” helps more than a plot number.</li>
<li><strong>Your website or a QR code</strong>, for everything that did not fit.</li>
</ul>

<h2>What to leave off</h2>
<ul>
<li>The full list of everything you sell. That is <a href="../before-you-ask-for-a-website/">the website’s job</a>.</li>
<li>A second, third and fourth phone number.</li>
<li>“Quality is our motto.” Every card in town says it.</li>
<li>Pictures of products the size of a fingernail.</li>
<li>A fax number.</li>
</ul>
<p>You still have the back of the card. Use it for one useful thing: your hours, a small map, or space to write a price or a date.</p>
''' + picture('visiting-card-clear', 'Two visiting cards for Roy Electricals. One is crowded with pictures, services and four phone numbers. The other has the name, what the shop sells, a person, one number and a landmark', 'The same made-up shop, Roy Electricals, on two cards. Give each one three seconds.') + '''

<h2>What to ask the printer</h2>
<div class="tw"><table>
<tr><th scope="col">Ask about</th><th scope="col">What to expect</th></tr>
<tr><td>Size</td><td>Common sizes in India are about 89 × 51 mm and 90 × 54 mm. Printers differ, so ask before you design.</td></tr>
<tr><td>Bleed</td><td>Extra background around the edge that gets cut off, usually 3 mm on each side. Without it, a thin white line can show.</td></tr>
<tr><td>Safe area</td><td>Keep words and numbers at least 3 mm inside the edge.</td></tr>
<tr><td>Pictures</td><td>300 dpi at the printed size. A logo saved from WhatsApp is often too small, so send the original file.</td></tr>
<tr><td>Colour</td><td>Print files use CMYK. Bright screen colours can look duller on paper, so ask to see a sample.</td></tr>
</table></div>
''' + picture('visiting-card-bleed', 'A visiting card seen from above with an orange border, a dark blue band inside it and a white centre that holds the shop name and phone number', 'The orange is cut away, the blue is the outer edge of your finished card, and every word stays in the white. The bands are drawn wider than real life.') + '''
''' + ticks('Before you say “print it”', 'Do this with the final proof in your hand.', ['I read the phone number aloud, digit by digit', 'Someone else read it aloud too', 'I called the number on the proof', 'I scanned the QR code', 'The name and address are spelt correctly', 'A stranger passed the three-second test'], ['Nothing ticked yet. Start with the phone number.', 'out of 6. Do not print yet.', 'All six. Print it.']) + '''

<h2>How many should you print?</h2>
<p>Start with a small lot, even if each card costs a little more. You will spot something you want to change within a month, and it hurts less with a hundred cards left than with a thousand.</p>''',
  service=('cards-and-print', 'Want us to design and print it?', 'We design the card, you approve every digit, and our vendors print it.')),

 dict(slug='before-you-ask-for-a-website', find='before you ask for a website', pic='list', tint='#cdd4fb', ink='#1b0f4d', date='2027-01-02', topic='Websites',
  title='What to keep ready before you ask for a website',
  seo='What to Keep Ready Before You Ask for a Website',
  desc='Before you ask anyone for a website, keep four things ready: what you sell, ten phone photos, your contact details and one person who decides.',
  alt='A clipboard with a checklist titled Ready, four boxes ticked and two open, next to a yellow pencil',
  short='You need four things: a list of what you sell, about ten clear photos, your contact details, and one person who can say yes. You do not need finished writing, a logo or any technical knowledge.',
  body='''
<p>Websites are rarely late because of the website. They are late because a folder of photos is still “coming tomorrow”. An hour of preparation saves weeks, whoever builds it for you.</p>

<h2>1. One sentence about your shop</h2>
<p>Say it the way you would to somebody on a train: “We sell and repair fans, and we come to your house the same day.” If you can say that, the front page is half written.</p>

<h2>2. A list of what you sell</h2>
<p>Pen and paper is fine. Put the thing people ask for most at the top. Add prices if you are happy to show them. If you are not, decide what you would like people to do instead, such as asking on WhatsApp.</p>

<h2>3. Ten photos from your phone</h2>
<p>You do not need a photographer to begin. Wipe the lens, go near a window or outside, and hold the phone still. Take these:</p>
<ol class="two">
<li>The shop front, with the board</li>
<li>The inside, from the door</li>
<li>Your best seller</li>
<li>Your second-best seller</li>
<li>A full shelf or display</li>
<li>Work in progress</li>
<li>A finished job</li>
<li>You, or your team</li>
<li>A small detail you are proud of</li>
<li>The street, so people can find you</li>
</ol>
<p>Ask before you photograph customers. Send the pictures as documents on WhatsApp, because ordinary photo messages are made smaller.</p>
''' + picture('phone-photo-light', 'Two photos of the same brass pot. One is dark, blurred and crowded with boxes. The other is bright and sharp on a plain background', 'The same brass pot, shown two ways. Window light, a clear table and a steady hand make the difference.') + '''

<h2>4. Your details, checked</h2>
<p>Name, address, phone number, opening hours and weekly holiday. Use the same spelling everywhere. If you already own a domain or an old website, find out who holds the login. <a href="../who-owns-your-website/">Here is how to check</a>.</p>

<h2>5. One person who decides</h2>
<p>Listen to the whole family, then let one person give the answer. Five people sending changes separately is the slowest way to make a website.</p>
''' + ticks('Are you ready?', 'Tick what you already have.', ['One sentence about the shop', 'A list of what we sell', 'Ten clear photos', 'Our contact details and hours', 'One person who decides'], ['Nothing ticked yet. Start with the sentence.', 'out of 5. That is enough to start a conversation.', 'All five. You are more ready than most.']) + '''

<h2>What you do not need</h2>
<ul>
<li><strong>Finished writing.</strong> Notes or a voice message will do. Good designers ask questions and write it with you.</li>
<li><strong>A logo.</strong> It helps, but a website can start without one.</li>
<li><strong>A plan of every page.</strong> Say what you want customers to do, and the pages follow from that.</li>
<li><strong>Technical words.</strong> If somebody uses one and does not explain it, ask. It is their job to make it clear.</li>
</ul>

<h2>Two questions to ask in return</h2>
<p>Whose name will the domain be in? And what exactly is included in the price? Get both answers in writing before you pay anything.</p>''',
  service=('websites', 'Have your list?', 'Send it to us on WhatsApp. Once we have your details, the first draft takes 48 hours.')),
]
