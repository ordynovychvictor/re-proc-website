import os, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FD = os.environ.get('FONT_DIR', 'fonts')  # folder with Outfit and JetBrains Mono .ttf files, see README
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
os.makedirs(f'{OUT}/mockups', exist_ok=True); os.makedirs(f'{OUT}/artwork', exist_ok=True)

NAVY, INK, CYAN, CYAN_D, PAPER, STONE, MUTE = '#0d1520', '#0d1520', '#22d3ee', '#0891b2', '#f8fafc', '#d9d4cb', '#4a6a8a'

class Font:
    def __init__(s, f):
        s.t = TTFont(f'{FD}/{f}.ttf'); s.gs = s.t.getGlyphSet(); s.cmap = s.t.getBestCmap()
        s.upm = s.t['head'].unitsPerEm; s.hm = s.t['hmtx']
    def width(s, text, size, ls=0):
        k = size / s.upm
        return sum(s.hm[s.cmap[ord(c)]][0] * k for c in text) + ls * (len(text) - 1)
    def d(s, text, size, x, y, ls=0):
        k = size / s.upm; pen = SVGPathPen(s.gs); cx = x
        for c in text:
            g = s.cmap[ord(c)]
            s.gs[g].draw(TransformPen(pen, (k, 0, 0, -k, cx, y)))
            cx += s.hm[g][0] * k + ls
        return pen.getCommands()

O8, O6, O4, O3 = Font('outfit800'), Font('outfit600'), Font('outfit400'), Font('outfit300')
M3, M4 = Font('mono300'), Font('mono400')

def text(t, font, size, x, y, fill, ls=0, anchor='start', extra=''):
    w = font.width(t, size, ls)
    if anchor == 'middle': x -= w / 2
    elif anchor == 'end': x -= w
    return f'<path fill="{fill}" {extra} d="{font.d(t, size, x, y, ls)}"/>'

def mono(t, size, x, y, fill, track=.3, anchor='start', font=None, extra=''):
    return text(t, font or M3, size, x, y, fill, size * track, anchor, extra)

def wordmark(x, y, size, ink, colon=CYAN, anchor='middle', extra=''):
    ls = -0.031 * size
    parts = [('re', ink), (':', colon), ('proc', ink)]
    total = sum(O8.width(p, size, ls) for p, _ in parts) + ls * 2
    if anchor == 'middle': x -= total / 2
    elif anchor == 'end': x -= total
    out = ''
    for p, f in parts:
        out += f'<path fill="{f}" {extra} d="{O8.d(p, size, x, y, ls)}"/>'
        x += O8.width(p, size, ls) + ls
    return out, total

def brackets(x1, y1, x2, y2, L, col, w):
    p = (f'M{x1},{y1+L}V{y1}H{x1+L} M{x2-L},{y1}H{x2}V{y1+L} '
         f'M{x1},{y2-L}V{y2}H{x1+L} M{x2-L},{y2}H{x2}V{y2-L}')
    return f'<path d="{p}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="square"/>'

def colon_dots(cx, cy, r, gap, col):
    return f'<circle cx="{cx}" cy="{cy-gap/2}" r="{r}" fill="{col}"/><circle cx="{cx}" cy="{cy+gap/2}" r="{r}" fill="{col}"/>'

def svg(w, h, body, defs='', bg=None):
    b = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs>{defs}</defs>{b}{body}</svg>\n'

def save(path, content):
    open(f'{OUT}/{path}', 'w').write(content)

# ---------------- ARTWORK (print-ready, all text outlined) ----------------
# 1. wordmarks
for name, ink in [('logo-wordmark-dark', NAVY), ('logo-wordmark-light', '#ffffff')]:
    wm, w = wordmark(20, 120, 140, ink, CYAN if ink != NAVY else CYAN_D, 'start')
    save(f'artwork/{name}.svg', svg(round(w + 40), 160, wm))

# 2. Tee back print — "the colon" (300 x 400 mm canvas, 1 unit = 1 mm)
def tee_back(ink, accent, sub):
    b = brackets(10, 10, 290, 390, 22, accent, 1.6)
    b += mono('> PROCESS REENGINEERING', 7.5, 150, 42, accent, .32, 'middle', M4)
    b += colon_dots(150, 150, 27, 92, accent)
    wm, _ = wordmark(150, 300, 62, ink, accent)
    b += wm
    b += f'<line x1="40" y1="322" x2="260" y2="322" stroke="{sub}" stroke-width=".6"/>'
    b += mono('BUILT RIGHT, END TO END', 7, 150, 344, ink, .3, 'middle')
    b += mono('LVIV — UKRAINE', 5.5, 40, 372, sub, .3, 'start')
    b += mono('CCM / ECM', 5.5, 260, 372, sub, .3, 'end')
    return b
save('artwork/tee-back-print-on-dark.svg', svg(300, 400, tee_back('#ffffff', CYAN, '#4a6a8a')))
save('artwork/tee-back-print-on-light.svg', svg(300, 400, tee_back(NAVY, CYAN_D, '#94a3b8')))

# 3. Chest print (90 mm)
def chest(ink, accent):
    wm, w = wordmark(45, 24, 26, ink, accent)
    return wm + mono('> PROCESS REENGINEERING', 3.2, 45, 34, accent, .3, 'middle', M4)
save('artwork/chest-logo-on-dark.svg', svg(90, 40, chest('#ffffff', CYAN)))
save('artwork/chest-logo-on-light.svg', svg(90, 40, chest(NAVY, CYAN_D)))

# 4. Hoodie back — stacked oversized
def hoodie_back(ink, accent):
    b = brackets(8, 8, 312, 412, 26, accent, 2)
    b += text('re', O8, 170, 34, 190, ink, -5)
    b += colon_dots(250, 128, 17, 76, accent)
    b += text('proc', O8, 170, 26, 338, ink, -5)
    b += mono('> PROCESS REENGINEERING', 8, 34, 384, accent, .3, 'start', M4)
    return b
save('artwork/hoodie-back-print.svg', svg(320, 420, hoodie_back('#ffffff', CYAN)))

# 5. Sleeve print (vertical, 300 mm)
sl = mono('> PROCESS REENGINEERING — BUILT RIGHT, END TO END', 9, 0, 0, '#ffffff', .25, 'start', M4)
save('artwork/sleeve-print.svg', svg(30, 330, f'<g transform="translate(20,8) rotate(90)">{sl}</g>'))

# 6. Cap embroidery (front 100 x 40 mm) and strap
wm, _ = wordmark(50, 30, 30, '#ffffff', CYAN)
save('artwork/cap-front-embroidery.svg', svg(100, 40, wm))
save('artwork/cap-strap-print.svg', svg(80, 12, mono('BUILT RIGHT', 5, 40, 8, '#ffffff', .35, 'middle', M4)))

# 7. Mug wrap (220 x 90 mm)
def mug_wrap(ink, accent, sub):
    wm, _ = wordmark(60, 56, 30, ink, accent)
    b = wm + mono('> PROCESS REENGINEERING', 3.6, 60, 68, accent, .3, 'middle', M4)
    b += colon_dots(160, 45, 5, 18, accent)
    b += mono('BUILT RIGHT,', 4.2, 175, 42, ink, .3, 'start', M4) + mono('END TO END', 4.2, 175, 52, ink, .3, 'start', M4)
    return b
save('artwork/mug-wrap-black.svg', svg(220, 90, mug_wrap('#ffffff', CYAN, MUTE)))
save('artwork/mug-wrap-white.svg', svg(220, 90, mug_wrap(NAVY, CYAN_D, '#94a3b8')))

# 8. Notebook cover (A5 148 x 210 mm)
def nb_cover(bg, ink, accent, deboss):
    b = f'<rect width="148" height="210" fill="{bg}"/>'
    b += brackets(14, 14, 134, 196, 12, deboss, 1)
    wm, _ = wordmark(24, 170, 20, ink, accent, 'start')
    b += wm + mono('> PROCESS REENGINEERING', 3, 24, 180, accent, .3, 'start', M4)
    return b
save('artwork/notebook-cover-navy.svg', svg(148, 210, nb_cover(NAVY, '#ffffff', CYAN, '#1e3a52')))
save('artwork/notebook-cover-stone.svg', svg(148, 210, nb_cover(STONE, NAVY, CYAN_D, '#c4bdb1')))

# 9. Pen engraving (60 x 8 mm)
wm, _ = wordmark(2, 6, 7, '#9fb3c8', '#9fb3c8', 'start')
save('artwork/pen-engraving.svg', svg(60, 8, wm))

# ---------------- MOCKUPS ----------------
STUDIO = '''<radialGradient id="bg" cx="50%" cy="35%" r="75%"><stop offset="0" stop-color="#f3f5f8"/><stop offset="1" stop-color="#dde3ea"/></radialGradient>
<radialGradient id="floor" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#0d1520" stop-opacity=".28"/><stop offset="1" stop-color="#0d1520" stop-opacity="0"/></radialGradient>
<linearGradient id="fab" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity=".22"/><stop offset=".18" stop-color="#000" stop-opacity="0"/><stop offset=".55" stop-color="#fff" stop-opacity=".06"/><stop offset=".85" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".25"/></linearGradient>
<linearGradient id="vfab" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".05"/><stop offset="1" stop-color="#000" stop-opacity=".18"/></linearGradient>'''

def studio(w, h, body, caption, defs=''):
    cap = mono(caption.upper(), 15, 60, h - 48, '#4a5b70', .28, 'start', M4)
    wm, _ = wordmark(w - 60, h - 46, 28, NAVY, CYAN_D, 'end')
    corner = brackets(30, 30, w - 30, h - 30, 26, '#0891b2', 1.5)
    return svg(w, h, f'<rect width="{w}" height="{h}" fill="url(#bg)"/>{corner}{body}{cap}{wm}', STUDIO + defs)

def floor(cx, cy, rx, ry):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#floor)"/>'

# --- T-shirt
TEE = 'M525,232 L380,262 L228,470 L322,528 L388,438 L392,1002 Q600,1014 808,1002 L812,438 L878,528 L972,470 L820,262 L675,232 Z'
def tee(color, view, print_svg, stitch):
    neck = 'M525,232 C552,300 648,300 675,232' if view == 'front' else 'M525,232 C556,256 644,256 675,232'
    g = f'<path d="{TEE}" fill="{color}"/>'
    g += f'<path d="{TEE}" fill="url(#fab)"/><path d="{TEE}" fill="url(#vfab)"/>'
    g += f'<path d="{neck}" fill="none" stroke="{stitch}" stroke-width="10" stroke-linecap="round" opacity=".45"/>'
    g += f'<path d="M388,438 C392,380 386,320 380,262 M812,438 C808,380 814,320 820,262" fill="none" stroke="#000" stroke-opacity=".18" stroke-width="2"/>'
    g += f'<path d="M322,528 L228,470" stroke="{stitch}" stroke-opacity=".5" stroke-width="3"/><path d="M878,528 L972,470" stroke="{stitch}" stroke-opacity=".5" stroke-width="3"/>'
    g += f'<path d="M430,560 C470,620 450,760 470,860 M760,600 C740,700 770,800 740,920" fill="none" stroke="#000" stroke-opacity=".045" stroke-width="10" stroke-linecap="round"/>'
    g += print_svg
    return g

def place(inner, x, y, s):
    return f'<g transform="translate({x},{y}) scale({s})">{inner}</g>'

tee_front_dark = tee(NAVY, 'front', place(chest('#ffffff', CYAN), 640, 345, 1.55), '#2a3f57')
tee_back_dark = tee(NAVY, 'back', place(tee_back('#ffffff', CYAN, '#4a6a8a'), 457, 300, .95), '#2a3f57')
tee_front_light = tee('#f4f2ee', 'front', place(chest(NAVY, CYAN_D), 640, 345, 1.55), '#cfc9bf')
tee_back_light = tee('#f4f2ee', 'back', place(tee_back(NAVY, CYAN_D, '#94a3b8'), 457, 300, .95), '#cfc9bf')
body = floor(400, 1060, 300, 26) + place(tee_front_dark, -200, 60, 1) + floor(1200, 1060, 300, 26) + place(tee_back_dark, 600, 60, 1)
save('mockups/tshirt-navy.svg', studio(1600, 1200, body, 'T-shirt — Midnight navy — front / back'))
body = floor(400, 1060, 300, 26) + place(tee_front_light, -200, 60, 1) + floor(1200, 1060, 300, 26) + place(tee_back_light, 600, 60, 1)
save('mockups/tshirt-bone.svg', studio(1600, 1200, body, 'T-shirt — Bone white — front / back'))

# --- Hoodie
HB = ('M470,282 L368,300 C298,340 268,430 254,570 L222,880 L312,892 L342,612 L392,476 L396,950 '
      'L804,950 L808,476 L858,612 L888,892 L978,880 L946,570 C932,430 902,340 832,300 L730,282 Z')
def hoodie(color, view, extra, stitch):
    g = ''
    if view == 'back':
        g += f'<path d="{HB}" fill="{color}"/><path d="{HB}" fill="url(#fab)"/>'
        hood = 'M462,300 C440,150 516,96 600,96 C684,96 760,150 738,300 C700,330 500,330 462,300 Z'
        g += f'<path d="{hood}" fill="{color}"/><path d="{hood}" fill="#000" opacity=".12"/><path d="M600,98 V318" stroke="#000" stroke-opacity=".25" stroke-width="2"/>'
    else:
        hood = 'M462,300 C440,160 516,108 600,108 C684,108 760,160 738,300 Z'
        g += f'<path d="{hood}" fill="{color}"/><path d="{hood}" fill="#000" opacity=".18"/>'
        g += f'<path d="{HB}" fill="{color}"/><path d="{HB}" fill="url(#fab)"/>'
        g += f'<path d="M500,300 C500,190 700,190 700,300 C690,330 510,330 500,300 Z" fill="#000" opacity=".55"/>'
        g += f'<path d="M462,300 C500,340 700,340 738,300" fill="none" stroke="{stitch}" stroke-width="10" opacity=".7"/>'
        g += f'<path d="M566,322 C562,380 568,430 560,488 M634,322 C638,380 632,430 640,488" fill="none" stroke="#e5e7eb" stroke-width="5" stroke-linecap="round"/>'
        g += f'<rect x="555" y="484" width="10" height="26" rx="3" fill="{CYAN}"/><rect x="635" y="484" width="10" height="26" rx="3" fill="{CYAN}"/>'
        g += f'<path d="M462,760 L738,760 L782,920 L418,920 Z" fill="#000" opacity=".1"/>'
        g += f'<path d="M462,760 C440,820 430,880 418,920 M738,760 C760,820 770,880 782,920" fill="none" stroke="#000" stroke-opacity=".3" stroke-width="3"/>'
        g += f'<path d="M462,760 L738,760" stroke="{stitch}" stroke-opacity=".6" stroke-width="3" stroke-dasharray="6 5"/>'
    g += f'<path d="M396,940 H804 V1002 Q600,1012 396,1002 Z" fill="{color}"/><path d="M396,940 H804 V1002 Q600,1012 396,1002 Z" fill="#000" opacity=".2"/>'
    g += f'<path d="M222,880 L312,892 L306,946 L216,934 Z" fill="{color}"/><path d="M222,880 L312,892 L306,946 L216,934 Z" fill="#000" opacity=".2"/>'
    g += f'<path d="M978,880 L888,892 L894,946 L984,934 Z" fill="{color}"/><path d="M978,880 L888,892 L894,946 L984,934 Z" fill="#000" opacity=".2"/>'
    g += f'<path d="M392,476 C390,420 380,350 368,300 M808,476 C810,420 820,350 832,300" fill="none" stroke="#000" stroke-opacity=".2" stroke-width="2"/>'
    return g + extra

hoodie_color = '#1b2531'
hf = hoodie(hoodie_color, 'front', place(chest('#ffffff', CYAN), 615, 560, 1.15) + f'<g transform="translate(280,600) rotate(98)">{mono("> PROCESS REENGINEERING", 13, 0, 0, CYAN, .3, "start", M4)}</g>', '#2c3a4a')
hb = hoodie(hoodie_color, 'back', place(hoodie_back('#ffffff', CYAN), 458, 360, .885), '#2c3a4a')
body = floor(400, 1060, 320, 26) + place(hf, -200, 50, 1) + floor(1200, 1060, 320, 26) + place(hb, 600, 50, 1)
save('mockups/hoodie-graphite.svg', studio(1600, 1200, body, 'Hoodie — Graphite — heavyweight, oversized'))

# --- Cap
def cap_front(color):
    crown = 'M330,620 C330,385 452,300 600,300 C748,300 870,385 870,620 Z'
    g = f'<path d="{crown}" fill="{color}"/>'
    g += f'<path d="{crown}" fill="url(#fab)"/>'
    g += '<path d="M600,304 C548,360 512,470 496,620 M600,304 C652,360 688,470 704,620 M600,304 C470,330 380,440 360,620 M600,304 C730,330 820,440 840,620" fill="none" stroke="#000" stroke-opacity=".28" stroke-width="2.5"/>'
    g += '<circle cx="420" cy="440" r="5" fill="#000" opacity=".35"/><circle cx="780" cy="440" r="5" fill="#000" opacity=".35"/>'
    g += f'<ellipse cx="600" cy="300" rx="20" ry="9" fill="{color}"/><ellipse cx="600" cy="300" rx="20" ry="9" fill="#000" opacity=".3"/>'
    wm, _ = wordmark(600, 540, 78, '#ffffff', CYAN)
    g += f'<g filter="url(#emb)">{wm}</g>'
    brim = 'M300,628 C420,598 780,598 900,628 C872,690 760,714 600,714 C440,714 328,690 300,628 Z'
    g += f'<path d="{brim}" transform="translate(0,12)" fill="#05080c"/>'
    g += f'<path d="{brim}" fill="{color}"/><path d="{brim}" fill="#000" opacity=".18"/>'
    g += '<path d="M330,636 C450,610 750,610 870,636 M350,660 C460,640 740,640 850,660" fill="none" stroke="#fff" stroke-opacity=".14" stroke-width="2" stroke-dasharray="5 5"/>'
    return g
def cap_back(color):
    crown = 'M330,620 C330,385 452,300 600,300 C748,300 870,385 870,620 Z'
    g = f'<path d="{crown}" fill="{color}"/><path d="{crown}" fill="url(#fab)"/>'
    g += '<path d="M600,304 V520 M600,304 C470,330 380,440 360,620 M600,304 C730,330 820,440 840,620" fill="none" stroke="#000" stroke-opacity=".28" stroke-width="2.5"/>'
    g += f'<path d="M508,622 C508,540 692,540 692,622 Z" fill="#06090e"/>'
    g += f'<rect x="470" y="566" width="260" height="30" rx="6" fill="{color}"/><rect x="470" y="566" width="260" height="30" rx="6" fill="#000" opacity=".25"/>'
    g += place(mono('BUILT RIGHT', 5, 40, 8, '#ffffff', .35, 'middle', M4), 520, 562, 2)
    g += f'<rect x="690" y="560" width="22" height="42" rx="4" fill="none" stroke="#b9c3cf" stroke-width="5"/>'
    return g
emb = '<filter id="emb" x="-5%" y="-20%" width="110%" height="140%"><feDropShadow dx="0" dy="1.5" stdDeviation="1" flood-color="#000" flood-opacity=".6"/></filter>'
body = floor(420, 880, 260, 24) + place(cap_front(NAVY), -180, 120, 1) + floor(1180, 880, 260, 24) + place(cap_back(NAVY), 580, 120, 1)
save('mockups/cap-navy.svg', studio(1600, 1100, body, 'Cap — Navy 6-panel — 3D embroidery', emb))

# --- Mug
def mug(body_col, rim_in, artwork, handle_col):
    g = f'<path d="M760,420 C880,420 900,470 900,560 C900,660 860,700 760,700" fill="none" stroke="{handle_col}" stroke-width="42"/>'
    g += f'<path d="M380,380 V790 C380,830 780,830 780,790 V380 Z" fill="{body_col}"/>'
    g += '<path d="M380,380 V790 C380,830 780,830 780,790 V380 Z" fill="url(#fab)"/>'
    g += f'<ellipse cx="580" cy="380" rx="200" ry="34" fill="{body_col}"/><ellipse cx="580" cy="382" rx="186" ry="28" fill="{rim_in}"/>'
    g += f'<ellipse cx="580" cy="388" rx="186" ry="22" fill="#000" opacity=".2"/>'
    g += artwork
    return g
mug_black = mug('#14181d', CYAN, place(mug_wrap('#ffffff', CYAN, MUTE), 370, 560, 2.4) .replace('<path fill="#ffffff"', '<path fill="#ffffff" opacity=".95"'), '#14181d')
mug_white = mug('#f5f6f8', CYAN_D, place(mug_wrap(NAVY, CYAN_D, '#94a3b8'), 370, 560, 2.4), '#e8eaee')
# clip artwork to mug face
clip = '<clipPath id="mugface"><path d="M380,380 V790 C380,830 780,830 780,790 V380 Z"/></clipPath>'
mb = mug('#14181d', CYAN, f'<g clip-path="url(#mugface)">{place(mug_wrap("#ffffff", CYAN, MUTE), 388, 441, 3.2)}</g>', '#14181d')
mw = mug('#f5f6f8', CYAN_D, f'<g clip-path="url(#mugface)">{place(mug_wrap(NAVY, CYAN_D, "#94a3b8"), 388, 441, 3.2)}</g>', '#cfd5dc')
body = floor(420, 880, 250, 26) + place(mb, -170, 50, 1) + floor(1150, 880, 250, 26) + place(mw, 560, 50, 1)
save('mockups/mug-black-white.svg', studio(1600, 1100, body, 'Mug — matte black / gloss white — cyan glaze inside', clip))

# --- Notebooks
def notebook(cover_svg, band, s):
    g = f'<rect x="8" y="8" width="148" height="210" rx="3" fill="#e7e2d8"/>'
    g += f'<rect x="4" y="4" width="148" height="210" rx="3" fill="#f3efe7"/>'
    g += f'<g><clipPath id="nb{band[1:]}"><rect width="148" height="210" rx="3"/></clipPath><g clip-path="url(#nb{band[1:]})">{cover_svg}<rect width="10" height="210" fill="#000" opacity=".18"/><rect x="10" width="1" height="210" fill="#fff" opacity=".08"/></g></g>'
    g += f'<rect x="124" y="-2" width="6" height="214" rx="1" fill="{band}"/><rect x="124" y="-2" width="2" height="214" fill="#fff" opacity=".25"/>'
    return place(g, 0, 0, s)
nb1 = notebook(nb_cover(NAVY, '#ffffff', CYAN, '#1e3a52'), CYAN, 3.4)
nb2 = notebook(nb_cover(STONE, NAVY, CYAN_D, '#c4bdb1'), NAVY, 3.4)
body = floor(800, 960, 520, 30) + f'<g transform="translate(330,170) rotate(-6)">{nb2}</g>' + f'<g transform="translate(790,190) rotate(4)">{nb1}</g>'
save('mockups/notebook-a5.svg', studio(1600, 1100, body, 'Notebook — A5 linen hardcover — foil + blind deboss'))

# --- Pens
def pen(barrel, accent, clip):
    g = '<path d="M4,0 L-72,15 L-72,35 L4,50 Z" fill="#c9d1da"/><path d="M4,0 L-72,15 L-72,22 L4,14 Z" fill="#fff" opacity=".45"/>'
    g += '<path d="M-72,18 L-94,25 L-72,32 Z" fill="#3b4652"/>'
    g += f'<rect x="0" y="-2" width="760" height="54" rx="10" fill="{barrel}"/>'
    g += f'<rect x="0" y="-2" width="760" height="54" rx="10" fill="url(#penhl)"/>'
    g += f'<rect x="330" y="-2" width="8" height="54" fill="{accent}"/>'
    g += f'<rect x="760" y="2" width="40" height="46" rx="12" fill="{barrel}"/><rect x="760" y="2" width="40" height="46" rx="12" fill="url(#penhl)"/>'
    g += f'<path d="M420,-4 H770 Q790,-4 790,10 V16 H430 Z" fill="{clip}"/><path d="M430,6 H780" stroke="#fff" stroke-opacity=".6" stroke-width="2"/>'
    wm, _ = wordmark(150, 36, 30, '#9fb3c8' if barrel == NAVY else '#64748b', '#9fb3c8' if barrel == NAVY else '#64748b', 'start')
    g += wm
    g += mono('BUILT RIGHT', 9, 360, 31, '#9fb3c8' if barrel == NAVY else '#64748b', .35, 'start', M4)
    return g
penhl = '<linearGradient id="penhl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".25"/><stop offset=".3" stop-color="#fff" stop-opacity=".02"/><stop offset=".8" stop-color="#000" stop-opacity=".12"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></linearGradient>'
body = floor(800, 830, 560, 26) + f'<g transform="translate(400,420) rotate(-8)">{pen(NAVY, CYAN, "#cfd6de")}</g>' + f'<g transform="translate(430,600) rotate(-8)">{pen("#eef1f4", CYAN_D, "#aeb8c3")}</g>'
save('mockups/pen.svg', studio(1600, 1100, body, 'Pen — anodized aluminium — laser engraved', penhl))
print('done')
