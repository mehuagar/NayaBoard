# Phataphat

Website for Phataphat: branding, print, websites, UI/UX, presentations and local SEO for small businesses.

A static site with no build step and no dependencies to install.

## Run it

Open `index.html` in a browser, or serve the folder:

```
python3 -m http.server 8000
```

Then visit http://localhost:8000.

## Files

- `index.html`: the page content.
- `css/style.css`: the design. Colours and spacing are set at the top in `:root`.
- `js/common.js`: the menu and closing name, on every page. `js/main.js`: the home page. `js/service.js`: the demos on the service pages. `js/blog.js`: copy buttons and tick lists in articles.
- `services/` and `about/`: one page per service, and the About us page. They are written by `tools/build-services.py`, which holds all their wording.
- `blog/`: the blog, also written by `tools/build-services.py`. The articles are in `tools/blog.py` and their pictures in `img/blog/`. The home page shows the first three articles.
- `img/`: captures of our websites and design work, the logo (`logo.svg`, `logo-light.svg` for dark backgrounds, `mark.svg` for small spaces) and the link preview picture. `img/3d/` holds the pictures of the hero scene and of Hawa & Sons, a sample shop we made up.
- `fonts/`: Mona Sans, Anybody, Figtree, Fredoka, DM Serif Display and Tenor Sans, all under the SIL Open Font License.

The site is live at https://phataphat.xyz/ and updates whenever `main` changes. Cloudflare Pages publishes it (project `phataphat`). The old address, mehuagar.github.io/phataphat, forwards here through the `CNAME` file. `404.html` and `robots.txt` are written by `tools/build-services.py`.

## Worth knowing

- The hero is one picture, `img/3d/street.webp`. The website in the shop window, the shutter and the sign are placed over it by `.pg`, `.shut` and `.sn` in `css/style.css`. `street-off.webp` is the same street before opening time; the shutter rolls up once per visit.
- To refresh a website in the hero or work section, replace its `img/*-long.webp` with a new capture of the same size.
- `?shop=Sen+Sweets&sell=Mishti&town=Asansol&look=classic&colour=green#try` opens the site with that business already dressed up. Useful to send to a possible client.

- The phone number is `WHATSAPP` in `js/main.js` and also appears in `index.html`. Search for `8653157139` and change every match.
- When a custom domain is added, update the `canonical` and `og:` addresses at the top of `index.html`.
- Check the promises under the first screen and in the questions section.
- After changing a file in `css/` or `js/`, raise the `?v=` number on its link in `index.html`. Otherwise returning visitors can see the old version for a while.
- To change a service page or the About page, edit `tools/build-services.py` and run `python3 tools/build-services.py`. Run it too after changing the menu, footer, service cards or `?v=` number in `index.html`, because the service pages copy them.
- To add an article, follow the note at the top of `tools/blog.py`. `tools/covers/` makes the 3D covers and the pictures inside articles (`anek.ttf` there is Anek Devanagari, for Hindi words, under the SIL Open Font License). `python3 tools/check.py` opens every page at seven sizes and tries every link.
- The phone number is also in `js/service.js` and `tools/build-services.py`.
