# xcode website

Static, bilingual site: German at `/`, English at `/en/`. No frameworks, no cookies,
no external fonts or scripts (fast, GDPR-friendly, easy to host anywhere).

## Folder layout
- `dist/` : the finished site. Upload this folder's contents to your web host.
- `content.py` : all text (German + English), domain and email. Edit here.
- `build.py` : regenerates `dist/` (`python3 build.py`, on Windows `py build.py`; needs Python 3 + Pillow).
  Works on Linux, Windows and macOS. Without Pillow it keeps the previous images and warns.
- `src/assets/` : CSS, JS, favicon. Asset links get a `?v=` content hash, so the 1-year cache never serves stale files.
- `vercel.json` : hosting headers, and `outputDirectory: dist` so a Vercel project linked to this repo publishes
  only `dist/` (never `content.py`, `build.py` ...). The build copies it into `dist/` (without `outputDirectory`),
  so edit the root one, not `dist/vercel.json`. Commit `dist/` after every build: Vercel serves it as is.

## Light and dark theme
The site follows the visitor's system setting. The sun/moon button in the header switches it; the choice is
saved in the browser's local storage (no cookie, mentioned in the privacy policy). Picking the same theme as
the system clears the saved choice, so the site goes back to following the system.
Colours are roles in `style.css` (`--bg`, `--fg`, `--surface`, ...); the dark values are listed twice there
(manual choice and system setting) and must be kept identical.

## Before going live (checklist)
1. **Domain and email**: set `BASE` and `EMAIL` in `content.py` (currently `https://xcode.li` and `info@xcode.li`), rebuild.
2. **Legal pages**: address, phone and legal form are filled in (sole proprietorship, no UID/VAT/licence). They are drafts, not legal advice: have a lawyer or the Liechtenstein authorities confirm what you must show, and update them if you register for VAT, add analytics or change hosting.
3. **Have a native German speaker proofread** the German text. It is written to sound natural, but it is your business card.
4. **Confirm the claims are true for you**: "reply next working day", "code belongs to you", "Festpreis", your languages and study/work description in "Über mich".
5. **Contact form** opens the visitor's mail program (no server needed). For a real form, connect a form service or small backend later.
6. **Hosting**: any static host works (Infomaniak, Hostpoint, Netlify, Cloudflare Pages ...). Enable HTTPS and make sure `/404.html` is used as the error page. Preview locally with `python3 -m http.server --directory dist`.

## SEO set-up included
- One H1 per page, unique titles and descriptions, canonical URLs
- `hreflang` for German/English plus `x-default`, language switch on every page
- Open Graph / Twitter image, favicon, `sitemap.xml`, `robots.txt`
- JSON-LD: ProfessionalService (Eschen, area served LI/CH/AT/DE), WebSite, Service per page, FAQ, breadcrumbs
- Fast by design: no external requests, tiny CSS/JS, inline SVG illustration

## Bing and IndexNow

Every push to `main` runs `.github/workflows/indexnow.yml`: it waits until Vercel is live, then sends the changed pages to IndexNow (Bing and other engines; not Google). To resend all pages: GitHub → Actions → IndexNow → Run workflow. The key is public by design and set in `build.py`.

## What gets you ranked (the part code cannot do)
1. Submit `sitemap.xml` in **Google Search Console** and **Bing Webmaster Tools**.
2. Create a **Google Business Profile** (service-area business, Eschen) with the same name/address/phone as the Impressum.
3. Get listed in Liechtenstein directories and get links from local partners, clients and your university profile; add them to `sameAs` in the schema.
4. Publish a few useful articles (e.g. "IT-Sicherheit für KMU", "Website-Kosten in Liechtenstein") and case studies as soon as you have real projects.
5. Ask satisfied clients for Google reviews.
Rankings take weeks to months and nobody can promise a position; the local niche (IT + Liechtenstein) is realistic, worldwide generic terms are very competitive.

## Brand: colours and font

Colours and type follow the xcode logo: ink `#15171C`, Rhine blue `#2A56D6`, Signal blue `#4A78FF`, paper `#F3EFE6` (variables at the top of `src/assets/style.css`). Headings and the wordmark use Space Grotesk, served from `src/assets/fonts/` (SIL Open Font License, see `OFL.txt` there), so the site still makes no outside requests. `src/fonts/SpaceGrotesk-Bold.ttf` is only used by `build.py` to draw the og-image and is not deployed.
