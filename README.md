# Rheinbyte website

Static, bilingual site: German at `/`, English at `/en/`. No frameworks, no cookies,
no external fonts or scripts (fast, GDPR-friendly, easy to host anywhere).

## Folder layout
- `dist/` : the finished site. Upload this folder's contents to your web host.
- `content.py` : all text (German + English), domain and email. Edit here.
- `build.py` : regenerates `dist/` (`python3 build.py`, needs Python 3 + Pillow).
- `src/assets/` : CSS, JS, favicon.

## Before going live (checklist)
1. **Domain and email**: set `BASE` and `EMAIL` in `content.py` (currently `https://rheinbyte.li` and `info@rheinbyte.li`), rebuild.
2. **Fill the highlighted placeholders** in the Impressum and Datenschutz pages (address, phone, legal form, UID/VAT, trade licence, hosting provider, date). Search `[[` in `content.py`. Have a lawyer or the Liechtenstein authorities confirm what you must show; the legal pages are drafts, not legal advice.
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

## What gets you ranked (the part code cannot do)
1. Submit `sitemap.xml` in **Google Search Console** and **Bing Webmaster Tools**.
2. Create a **Google Business Profile** (service-area business, Eschen) with the same name/address/phone as the Impressum.
3. Get listed in Liechtenstein directories and get links from local partners, clients and your university profile; add them to `sameAs` in the schema.
4. Publish a few useful articles (e.g. "IT-Sicherheit für KMU", "Website-Kosten in Liechtenstein") and case studies as soon as you have real projects.
5. Ask satisfied clients for Google reviews.
Rankings take weeks to months and nobody can promise a position; the local niche (IT + Liechtenstein) is realistic, worldwide generic terms are very competitive.
