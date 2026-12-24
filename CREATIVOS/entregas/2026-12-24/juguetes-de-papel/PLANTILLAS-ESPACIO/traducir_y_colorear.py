# Traduce al español los textos de 6 plantillas de papercraft espacial y genera una versión a color.
# - El texto original es texto real del PDF: se borra (sin tocar el dibujo) y se reescribe en español.
# - La versión a color pinta las regiones cerradas del dibujo; las solapas de pegado quedan blancas.
import sys, math, io, os, random
import numpy as np, cv2
import fitz
from PIL import Image

U = '/root/.claude/uploads/26cad1cd-a8b1-5218-b9bb-f27df17728b4/'
FILES = [  # (clave, archivo, tema de color)
    ('rover1', '4791a1a5-Mars_rover.pdf', 'rover'),
    ('wheels', '7749216d-MarsRover_Wheels.pdf', 'wheels'),
    ('rocket', '97b400c3-Rocket.pdf', 'rocket'),
    ('st1', 'da5d00f3-Space_station_P1.pdf', 'station'),
    ('st2', 'a782752d-Space_station_P2.pdf', 'station'),
    ('maze', '8685b75f-Space_maze_as_a_gift.pdf', 'maze'),
]
PREVIEW = {'rover1': (466, 4, 592, 98), 'wheels': (2, 1, 128, 95), 'rocket': (8, 171, 111, 316), 'st1': (703, 454, 839, 588), 'st2': (497, 3, 633, 138)}
TR = {'Glue': 'Pegar', 'Bend': 'Doblar', 'camcorder': 'cámara', 'Mars Rover': 'Rover de Marte', 'Part 1': 'Parte 1', 'Part 2': 'Parte 2',
      'Space station': 'Estación espacial', 'Part': 'Parte', 'Help me get to the Rocket ...': 'Ayudame a llegar al cohete ...',
      '100% Human-made': '100% hecho por humanos'}
TITLE_FONT = '/usr/share/fonts/opentype/inter/Inter-ExtraBoldItalic.otf'
DPI = 200

def spans_of(page):
    out = []
    for b in page.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            for s in l['spans']:
                if s['text'].strip(): out.append((s, l['dir']))
    return out

def strip_text(doc):
    p = doc[0]
    for s, _ in spans_of(p): p.add_redact_annot(fitz.Rect(s['bbox']), fill=False)
    p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)

def old_length(s, d):
    x0, y0, x1, y1 = s['bbox']; w, h = x1 - x0, y1 - y0; H = s['size']*0.95
    ca, sa = abs(d[0]), abs(d[1])
    if ca >= sa: return max(1.0, (w - H*sa)/max(ca, .2))
    return max(1.0, (h - H*ca)/max(sa, .2))

def put(page, s, d, text, fontname='helv', fontfile=None):
    size = s['size']; color = tuple(((s['color'] >> 16) & 255, (s['color'] >> 8) & 255, s['color'] & 255)); color = tuple(c/255 for c in color)
    x0, y0, x1, y1 = s['bbox']; cx, cy = (x0 + x1)/2, (y0 + y1)/2
    f = fitz.Font(fontfile=fontfile) if fontfile else fitz.Font(fontname)
    L_old = old_length(s, d); L_new = f.text_length(text, fontsize=size)
    if text in TR.values() or fontfile:   # traducido: ajustar al ancho original (permite hasta +15 % en títulos)
        lim = L_old*(1.12 if fontfile else 1.05)
        if L_new > lim: size = size*lim/L_new; L_new = lim
    ux, uy = d; vx, vy = -d[1], d[0]            # direccion del texto y 'hacia abajo' del texto
    sx = cx - ux*L_new/2 + vx*size*0.30; sy = cy - uy*L_new/2 + vy*size*0.30
    ang = math.degrees(math.atan2(-uy, ux))
    kw = dict(fontsize=size, color=color, morph=(fitz.Point(sx, sy), fitz.Matrix(ang)))
    if fontfile: page.insert_text(fitz.Point(sx, sy), text, fontname='titulo', fontfile=fontfile, **kw)
    else: page.insert_text(fitz.Point(sx, sy), text, fontname=fontname, **kw)

def write_texts(page, spans):
    for s, d in spans:
        t = s['text'].strip()
        if t == '100% Human-made':
            put(page, s, d, TR[t], fontname='heit'); continue
        if t in TR:
            big = s['font'].startswith('Holla') or s['size'] >= 26 and t in ('Part', 'Part 1', 'Part 2', 'Mars Rover')
            put(page, s, d, TR[t], fontfile=TITLE_FONT if big else None)
        else:
            put(page, s, d, t)

# ---------------- coloreado ----------------
def render(doc, dpi=DPI):
    pm = doc[0].get_pixmap(dpi=dpi, alpha=False); return np.frombuffer(pm.samples, np.uint8).reshape(pm.h, pm.w, 3).copy()

PAL = {
    'rover': dict(big=[(208, 112, 70)], med=[(226, 230, 236), (208, 112, 70), (92, 108, 134)], small=[(242, 202, 66), (206, 64, 54), (70, 132, 204), (138, 148, 160)], tiny=[(236, 192, 72)], pattern=(72, 76, 84)),
    'wheels': dict(big=[(196, 202, 212)], med=[(208, 112, 70), (150, 158, 170)], small=[(242, 202, 66), (70, 132, 204), (206, 64, 54)], tiny=[(236, 192, 72)], pattern=(66, 68, 74)),
    'rocket': dict(big=[(236, 240, 246), (206, 58, 58)], med=[(236, 240, 246), (206, 58, 58), (92, 108, 134)], small=[(120, 184, 232), (242, 202, 66), (206, 58, 58)], tiny=[(236, 192, 72)], pattern=(92, 108, 134)),
    'station': dict(big=[(236, 240, 246), (90, 120, 178)], med=[(236, 240, 246), (206, 214, 226), (90, 120, 178)], small=[(242, 202, 66), (120, 184, 232), (206, 64, 54)], tiny=[(236, 192, 72)], pattern=(34, 62, 130)),
}

def colorize(img, theme, glue_pts, keep_rects, scale):
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    H, W = gray.shape
    dark = (gray < 150).astype(np.uint8)
    dark = cv2.dilate(dark, np.ones((3, 3), np.uint8))
    free = (dark == 0).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(free, connectivity=4)
    pal = PAL[theme]; out = img.copy()
    keep = np.zeros((H, W), np.uint8)
    for (x0, y0, x1, y1) in keep_rects:
        keep[int(y0*scale):int(y1*scale), int(x0*scale):int(x1*scale)] = 1
    glue_ids = set()
    for (gx, gy) in glue_pts:
        px, py = int(gx*scale), int(gy*scale)
        for dx in range(-6, 7, 3):
            for dy in range(-6, 7, 3):
                if 0 <= py + dy < H and 0 <= px + dx < W and lab[py + dy, px + dx] > 0: glue_ids.add(lab[py + dy, px + dx])
    keyc = {}
    infos = []
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if a < 40: continue
        if x == 0 or y == 0 or x + w >= W or y + h >= H: continue          # fondo
        if i in glue_ids: continue                                         # solapas de pegado: blancas
        k = (round(math.log(a)*5), round(min(w, h)/max(w, h)*6))
        keyc[k] = keyc.get(k, 0) + 1; infos.append((i, a, k, st[i]))
    page_area = H*W
    for i, a, k, s in infos:
        m = (lab == i) & (keep == 0)
        if not m.any(): continue
        if keyc[k] >= 22 and a < page_area*0.0012: col = pal['pattern']
        elif a > page_area*0.012: col = pal['big'][hash(k) % len(pal['big'])]
        elif a > page_area*0.0028: col = pal['med'][hash(k) % len(pal['med'])]
        elif a > page_area*0.00035: col = pal['small'][hash(k) % len(pal['small'])]
        else: col = pal['tiny'][0]
        out[m] = col
    # conservar las líneas del dibujo original por encima del color
    line = gray < 150
    soft = gray < 235
    shade = (gray.astype(np.float32)/255.0)[..., None]
    res = np.where(line[..., None], img, out).astype(np.uint8)
    # bordes suaves (anti-aliasing): mezcla multiplicativa con el original donde el original es gris
    mix = np.where((soft & ~line)[..., None], (out.astype(np.float32)*shade).astype(np.uint8), res)
    return mix

def tint_preview(arr, rect, scale, dark=(60, 40, 30), light=(255, 214, 170)):
    x0, y0, x1, y1 = [int(v*scale) for v in rect]
    sub = arr[y0:y1, x0:x1].astype(np.float32); g = sub.mean(axis=2)/255.0
    d = np.array(dark, np.float32); l = np.array(light, np.float32)
    # sólo donde no es blanco puro (conserva el fondo)
    new = d[None, None, :]*(1 - g[..., None]) + l[None, None, :]*g[..., None]
    mask = (g < 0.97)[..., None]
    arr[y0:y1, x0:x1] = np.where(mask, new, sub).astype(np.uint8)

def colorize_maze(img):
    out = img.copy(); H, W, _ = img.shape
    r, g, b = [img[..., i].astype(int) for i in range(3)]
    gray = (r + g + b)//3; sat = np.maximum.reduce([r, g, b]) - np.minimum.reduce([r, g, b])
    wall = (sat < 12) & (gray > 150) & (gray < 190)
    out[wall] = (108, 78, 190)
    outl = (sat < 12) & (gray >= 190) & (gray < 232)
    out[outl] = (236, 186, 52)
    # fondo claro azulado y estrellas rellenas
    free = ((gray > 236) & (sat < 12)).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(free, connectivity=4)
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if x == 0 or y == 0 or x + w >= W or y + h >= H: continue
        if 900 < a < 60000 and 0.6 < w/h < 1.6 and (x < W*0.1 or x > W*0.85 or y < H*0.2 or y > H*0.93): out[lab == i] = (255, 240, 170)
    return out

# ---------------- principal ----------------
def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    nocolor = fitz.open(); color = fitz.open()
    for key, fn, theme in FILES:
        src = fitz.open(U + fn)
        spans = spans_of(src[0])
        glue_pts = [((s['bbox'][0] + s['bbox'][2])/2, (s['bbox'][1] + s['bbox'][3])/2) for s, _ in spans if s['text'].strip() == 'Glue']
        strip_text(src)
        # sin color: el PDF original sin texto + texto en español
        p = src[0]; write_texts(p, spans)
        nocolor.insert_pdf(src)
        # a color
        src2 = fitz.open(U + fn); strip_text(src2)
        img = render(src2)
        scale = DPI/72.0
        if theme == 'maze': col = colorize_maze(img)
        else:
            keep = []
            if key in PREVIEW: keep.append(PREVIEW[key])
            col = colorize(img, theme, glue_pts, keep, scale)
            if key in PREVIEW:
                dk, lt = {'rover': ((70, 40, 25), (255, 214, 170)), 'wheels': ((70, 40, 25), (255, 214, 170)), 'rocket': ((90, 20, 20), (255, 215, 205)), 'station': ((20, 40, 90), (215, 230, 255))}[theme]
                tint_preview(col, PREVIEW[key], scale, dk, lt)
        rect = src2[0].rect
        page = color.new_page(width=rect.width, height=rect.height)
        buf = io.BytesIO(); Image.fromarray(col).save(buf, 'PNG', optimize=True)
        page.insert_image(rect, stream=buf.getvalue())
        write_texts(page, spans)
        Image.fromarray(col).save(os.path.join(outdir, f'_col_{key}.png'))
    nocolor.set_metadata({'title': 'Plantillas espaciales de papel · sin color'}); color.set_metadata({'title': 'Plantillas espaciales de papel · a color'})
    nocolor.save(os.path.join(outdir, 'ESPACIO-sin-color.pdf'), deflate=True, garbage=3)
    color.save(os.path.join(outdir, 'ESPACIO-a-color.pdf'), deflate=True, garbage=3)

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.')
