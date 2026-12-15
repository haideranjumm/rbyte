# xcode logo kit

Open `preview.html` to see every file on light, dark and blue backgrounds.

## Which file for what

| Use | File |
|---|---|
| Website header, documents, invoices (light background) | `logo/xcode-logo-light.svg` (or `-800.png`) |
| Dark backgrounds, slides, video | `logo/xcode-logo-dark.svg` |
| One colour: stamps, engraving, fax, black print | `logo/xcode-logo-mono-ink.svg` |
| On photos or a blue background | `logo/xcode-logo-mono-white.svg` |
| Name only, where the icon is too much (email signature, footer) | `wordmark/…` |
| App icon, square spaces | `icon/icon-dark.svg` / `icon-dark-1024.png` |
| Second icon colour | `icon/icon-blue.svg` |
| Instagram, LinkedIn, WhatsApp, Google Business profile picture | `social/avatar-round-400.png` or `social/profile-square-400.png` |
| Link preview, LinkedIn/Facebook cover | `social/share-1200x630.png` |
| Browser tab | `favicon/favicon.ico` + `favicon/favicon.svg` |
| iPhone home screen | `favicon/apple-touch-icon.png` |

SVG files are vector: use them wherever possible, including for print. The wordmark is converted to outlines, so no font is needed. PNG files have a transparent background, except the favicon, profile and share images.

## Colours

| Name | Hex | Use |
|---|---|---|
| Ink | `#15171C` | Text, dark icon tile |
| Rhine blue | `#2A56D6` | The "x" on light backgrounds, buttons |
| Signal blue | `#4A78FF` | The "<" chevron |
| Paper | `#F3EFE6` | Background, the ">" chevron |
| On dark: x / chevron | `#7B9CFF` / `#5B86FF` | Lighter blues for dark backgrounds |

## Font

Space Grotesk Bold (SIL Open Font License, free for commercial use).

## Rules

- Keep space around the logo at least the height of the "x".
- Don't stretch, rotate, recolour outside these colours, or add shadows.
- Smallest size: icon 16 px, full logo 24 px tall.

## Regenerate

`py brand/make_brand.py` rebuilds every file (needs Pillow and fontTools).
