# Naya Board

Website for Naya Board: branding, print design, websites and local SEO for small businesses.

A static site with no build step and no dependencies to install.

## Run it

Open `index.html` in a browser, or serve the folder:

```
python3 -m http.server 8000
```

Then visit http://localhost:8000.

## Files

- `index.html`: the whole page. Each section has its styles directly above its HTML, and the script is at the end.
- `img/`: screenshots of the four live projects.

Fonts load from Google Fonts.

## Before launch

- Set the WhatsApp number: find `const WHATSAPP=''` in `index.html` and add the number with country code and no plus sign, for example `91XXXXXXXXXX`. Until then, WhatsApp asks the visitor to choose a contact.
- Check the promises under the first screen and in the questions section.
