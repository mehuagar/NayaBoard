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
- `css/ruined.css`: the deliberately awful look behind the "Ruin this website" button.
- `js/common.js`: the menu and logo, on every page. `js/main.js`: the home page. `js/service.js`: the demos on the service pages.
- `services/`: one page per service. They are written by `tools/build-services.py`, which holds all their wording.
- `img/`: screenshots of the four live projects, the logo mark and the link preview picture.
- `fonts/`: Anybody, Figtree, Fredoka, DM Serif Display and Tenor Sans, all under the SIL Open Font License.

The site is live at https://mehuagar.github.io/phataphat/ and updates whenever `main` changes.

## Worth knowing

- The phone number is `WHATSAPP` in `js/main.js` and also appears in `index.html`. Search for `8653157139` and change every match.
- When a custom domain is added, update the `canonical` and `og:` addresses at the top of `index.html`.
- Check the promises under the first screen and in the questions section.
- After changing a file in `css/` or `js/`, raise the `?v=` number on its link in `index.html`. Otherwise returning visitors can see the old version for a while.
- To change a service page, edit `tools/build-services.py` and run `python3 tools/build-services.py`. Run it too after changing the menu, footer, service cards or `?v=` number in `index.html`, because the service pages copy them.
- The phone number is also in `js/service.js` and `tools/build-services.py`.
