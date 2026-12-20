# CartonIQ website (static, no build server needed)

Run locally (Termux):   cd public && python -m http.server 8080   -> http://localhost:8080

## Add an app (3 steps)
1. Put its files in public/assets/apps/<slug>/ : icon.png (512px), banner.webp (any ratio, set heroRatio), gallery/*.webp
2. Add an entry in public/data/apps.json (copy an existing one). status: published | upcoming | announcement | hidden
3. Run:  python tools/make_thumbs.py  then  python tools/make_pages.py
   (makes small thumbnails, the app's own page at /apps/<slug>/, the sitemap and search data)

IMPORTANT: every page now contains its full content in the HTML (menu, footer, app cards, app pages, updates) so Google and link previews can read it without JavaScript. After you edit apps.json, updates.json or site.json you MUST run  python tools/make_pages.py  and upload the changed files. The JavaScript still works as before, it just skips what is already in the page.

Optional per-app search fields in apps.json: seoTitle (page title, keep under about 60 characters) and seoDesc (search snippet, about 150 characters). If missing, the app name and short text are used.
Update an app: edit its entry. Remove an app: delete its entry (or set status "hidden"), then run make_pages.py.
Announcements: public/data/updates.json (newest date first).

## Files you edit
public/data/apps.json, public/data/updates.json, public/data/site.json (email, GitHub, location).

## Before going live
- Confirm every Google Play link opens (playUrl in apps.json), and that the CorruGo PRO prices and StealthText ads wording match the Play listings.
- Keep updates.json current (newest first).
- Enquiry form only opens an email draft. For real delivery connect a form service or small backend.
- Serve over HTTPS. Upload the CONTENTS of the public/ folder to the web root of cartoniq.in.
  Keep the apps/ folder and 404.html. Nothing in this project deploys anything by itself.
- After going live, submit https://cartoniq.in/sitemap.xml in Google Search Console.

## Licences
Fonts: SIL OFL 1.1 (assets/fonts/LICENSES.txt). Icons: Lucide, ISC (assets/icons).
App images, icons and the cat-C logo belong to CartonIQ.
Version numbers are intentionally not shown, so app updates never need a website edit.
