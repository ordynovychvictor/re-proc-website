# re:proc merchandise

Corporate merchandise designs for re:proc: T-shirt, hoodie, cap, mug, notebook and pen.

Open `index.html` in a browser for the lookbook, or see the JPEG previews in `previews/`.

## Folders

| Folder | What it holds |
|---|---|
| `mockups/` | Product presentations (SVG): what each item looks like |
| `previews/` | The same mockups as JPEG, for sharing |
| `artwork/` | Print-ready artwork for the supplier (SVG). All lettering is converted to outlines, so no fonts are needed |
| `generate.py` | Script that draws all of the above |

## Collection

| Item | Spec | Decoration | Artwork |
|---|---|---|---|
| T-shirt, Midnight navy | Heavyweight cotton, relaxed fit | Front: left-chest logo, 90 mm wide. Back: "colon" print, 300 × 400 mm | `chest-logo-on-dark.svg`, `tee-back-print-on-dark.svg` |
| T-shirt, Bone white | As above | As above, dark ink | `chest-logo-on-light.svg`, `tee-back-print-on-light.svg` |
| Hoodie, Graphite | Heavyweight brushed fleece, oversized | Front: chest logo. Left sleeve: vertical tagline. Back: stacked logo, 320 × 420 mm. Cyan cord tips | `chest-logo-on-dark.svg`, `sleeve-print.svg`, `hoodie-back-print.svg` |
| Cap, Navy | 6-panel, structured front, adjustable strap | Front: 3D (puff) embroidery, about 100 mm wide. Strap: "BUILT RIGHT" | `cap-front-embroidery.svg`, `cap-strap-print.svg` |
| Mug, Matte black / Gloss white | 330 ml ceramic, cyan glazed inside | Logo with tagline on one side; colon and motto on the other | `mug-wrap-black.svg`, `mug-wrap-white.svg` (220 × 90 mm wrap) |
| Notebook | A5 linen hardcover, elastic band, navy or stone | Logo in foil (white or navy), corner brackets blind debossed | `notebook-cover-navy.svg`, `notebook-cover-stone.svg` |
| Pen | Anodized aluminium, navy or white, cyan ring | Laser-engraved logo and "BUILT RIGHT" | `pen-engraving.svg` |

Artwork units are millimetres (1 SVG unit = 1 mm) for the T-shirt, hoodie, cap, mug and notebook files.

## Colours

| Name | HEX | RGB | CMYK (approx.) | Use |
|---|---|---|---|---|
| Midnight navy | `#0d1520` | 13 21 32 | 59 34 0 87 | Garments, notebook, pen |
| Cyan | `#22d3ee` | 34 211 238 | 86 11 0 7 | Accent on dark backgrounds |
| Deep cyan | `#0891b2` | 8 145 178 | 96 19 0 30 | Accent on light backgrounds |
| Paper | `#f8fafc` | 248 250 252 | 2 1 0 1 | Light backgrounds |
| Stone | `#d9d4cb` | 217 212 203 | 0 2 6 15 | Notebook, light variant |

CMYK values are straight conversions. Ask the supplier to match cyan with a printed or thread proof: bright cyan is hard to reproduce, especially in embroidery thread and on ceramics.

## Typography

- Outfit ExtraBold for the re:proc wordmark
- JetBrains Mono for taglines (`> PROCESS REENGINEERING`, `BUILT RIGHT, END TO END`)

Both are free Google Fonts (SIL Open Font License).

## Regenerating

```bash
pip install fonttools
python3 generate.py .
```

Put the Outfit (300, 400, 600, 800) and JetBrains Mono (300, 400) `.ttf` files in a `fonts/` folder named `outfit300.ttf` … `outfit800.ttf`, `mono300.ttf`, `mono400.ttf`, or set `FONT_DIR`.
