# Phataphat Instagram kit

Everything needed to make posts for @phataphat_design. This branch is separate from the website, which lives on `main`.

- `kit.py`: the slide maker. Brand colours, fonts, logo footer, the shop street picture and a `render()` function that writes upload-ready 1080 x 1350 JPGs.
- `assets/`: fonts, logos, the 3D shop with its shutter open and shut, the desk.
- `posts-first-batch.py`: how the first ten posts were built. Read it for examples; its paths belong to the old machine.
- `approved/`: the first ten posts and their captions.

Run it with `pip install playwright pillow --break-system-packages`. Set `SITE` to a clone of `main` to use the website screenshots in `img/`.

## The look

- Indigo `#1b0f4d`, orange `#ff5527`, white, lilac `#f4f1fc`, soft text `#5b5377`. Extra backgrounds: yellow `#ffc24a`, violet `#a899f2`, pink `#ffc1dc`.
- Mona Sans 800 for headlines, Figtree for text, Mukta for Hindi.
- Headline at least 90 px and text at least 36 px, so they read on a small phone. Keep 84 px clear at the edges.
- One idea on each slide. The first slide must make someone stop. Neighbouring posts in the grid get different backgrounds.
- Polished first, playful second. No clip art, no cheap-looking cartoons, no stock photo people.

## The voice

English and Hinglish, like a friendly person from Durgapur who is good at design. Short sentences and everyday shop words. Jokes come from real shop life and are never at the shopkeeper's expense.

## Already used

1. Shutter is down, website is open. Swipe opens it.
2. What फटाफट means, and what we promise.
3. Udaipur Tiles and Bhagat Jee Steels: same town, different websites.
4. Google your own shop: five things to check.
5. 48 hours to a first draft.
6. WhatsApp chat: forty photos, and "teesra wala".
7. Hawa & Sons, a sample brand.
8. Visiting card before and after, the three-second test.
9. Hi, I'm Mehul.
10. Comment your shop's name and we put it up in lights.
11. Laddoo House: one made-up sweet shop, five boards in the wrong and right fonts (posted Saturday 2 January 2027).

## Stories

Size 1080 x 1920. Use `story()` for plain frames and `sstreet()` for the tall 3D shop, then `render(..., h=1920)`. `stories-first-weekend.py` shows how. Keep words out of the top 250 px and the bottom 260 px. One to four frames a day, quick and playful, each series ending in something to reply to.

Used: guess the shop from what customers say (tailor); dukaan bingo with scores.

## 3D signboards

`boards-3d/` made post 11 with Blender (`pip install bpy`). `python3 boards.py bhoot 45 20` is a quick preview, `100 64` the final (about three minutes each). The fonts are free Google Fonts from the npm packages `@expo-google-fonts/*`; put the .ttf files next to `boards.py`. Paths in `post.py` belong to the old machine.
