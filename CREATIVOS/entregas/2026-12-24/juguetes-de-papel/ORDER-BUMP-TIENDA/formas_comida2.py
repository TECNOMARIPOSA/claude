# Frutas, verduras y comidas de papel: formas por código (caja, cilindro, cono, prisma) + ilustración de la IA. Sin caritas.
# Reusa las primitivas de formas_comida.py (solapas rayadas, pliegues, instrucciones).
import os, sys, math, random, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter, ImageOps
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
import formas_comida as F
from formas_comida import path_of, hatch_tab, dashed, caption, image_in, instructions, seed

LW, LH = 297, 210
HERE = os.path.dirname(os.path.abspath(__file__)); ART = os.path.join(HERE, 'arte')

# ---------------------------------- imágenes ----------------------------------
_cache = {}
def art(slug): return Image.open(os.path.join(ART, slug + '.png')).convert('RGB')
def avg_rgb(slug):
    im = art(slug).resize((32, 32)); px = list(im.getdata()); return tuple(sum(p[k] for p in px)//len(px)/255 for k in range(3))
def reader(im):
    b = io.BytesIO(); im.save(b, 'PNG'); b.seek(0); return ImageReader(b)
def face_img(slug, w, h, rot=False, mirror=False, zoom=1.0, cx=.5, cy=.5):
    """recorta el arte (cuadrado) a la proporción w:h; rot=giro de 90°"""
    key = (slug, round(w, 1), round(h, 1), rot, mirror, zoom, cx, cy)
    if key in _cache: return _cache[key]
    im = art(slug)
    if rot: im = im.rotate(90, expand=True)
    if mirror: im = ImageOps.mirror(im)
    S = im.width; asp = w/h
    cw, ch = (S/zoom, S/zoom/asp) if asp >= 1 else (S/zoom*asp, S/zoom)
    x0 = max(0, min(S - cw, S*cx - cw/2)); y0 = max(0, min(S - ch, S*cy - ch/2))
    px = 14; out = im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((max(8, int(w*px)), max(8, int(h*px))), Image.LANCZOS)
    r = reader(out); _cache[key] = r; return r
def tile_img(slug, w, h, rot=False):
    """cubre un rectángulo ancho w x alto h repitiendo el arte (espejado) a la altura h"""
    key = ('t', slug, round(w), round(h), rot)
    if key in _cache: return _cache[key]
    px = 10; H = int(h*px); W = int(w*px); im = art(slug)
    if rot: im = im.rotate(90, expand=True)
    sq = im.resize((H, H), Image.LANCZOS); out = Image.new('RGB', (W, H)); x = 0; k = 0
    while x < W: out.paste(ImageOps.mirror(sq) if k % 2 else sq, (x, 0)); x += H; k += 1
    r = reader(out); _cache[key] = r; return r
def circle_img(slug, size=480, margin=.0):
    im = art(slug).resize((size, size), Image.LANCZOS).convert('RGBA'); m = Image.new('L', (size, size), 0)
    ImageDraw.Draw(m).ellipse((size*margin, size*margin, size*(1-margin), size*(1-margin)), fill=255); im.putalpha(m); return reader(im)

def fill_rect(c, r, col): c.setFillColorRGB(*col); c.rect(*r, stroke=0, fill=1)
def outline_rect(c, r): c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.35); c.rect(*r, stroke=1, fill=0)
def mixc(a, b, t): return tuple(a[i]*(1-t) + b[i]*t for i in range(3))
GREEN = (.24, .62, .26); DGREEN = (.1, .4, .18); BROWN = (.38, .24, .12)

# ---------------------------------- accesorios planos con solapa ----------------------------------
def leaf_poly(w, h): return [(0, 0), (-w*.5, -h*.35), (-w*.38, -h*.75), (0, -h), (w*.38, -h*.75), (w*.5, -h*.35)]
def acc(c, kind, x, y, s=1.0, col=GREEN):
    """dibuja un accesorio con su solapa; (x,y)=esquina sup. izq.; devuelve (ancho, alto)"""
    if kind == 'hoja':
        w, h = 22*s, 30*s; pts = [(x + w/2 + p[0], y + h + 7 + p[1]) for p in leaf_poly(w, h)]
        hatch_tab(c, (x + w/2 - 5*s, y + h + 7), (x + w/2 + 5*s, y + h + 7), (0, 1), 6, 1)
        c.setFillColorRGB(*col); c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.35); c.drawPath(path_of(c, pts), stroke=1, fill=1)
        c.setStrokeColorRGB(*mixc(col, (0, 0, 0), .4)); c.setLineWidth(.4); c.line(x + w/2, y + h + 7, x + w/2, y + 7); return w, h + 14
    if kind == 'tallo':
        w, h = 7*s, 30*s; hatch_tab(c, (x, y + h), (x + w, y + h), (0, 1), 6, 1)
        c.setFillColorRGB(*col); c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.35); c.rect(x, y, w, h, stroke=1, fill=1)
        c.setFillColorRGB(*mixc(col, (0, 0, 0), .3)); c.rect(x, y, w, 4, stroke=0, fill=1); return w, h + 6
    if kind == 'caliz':
        r = 14*s; cx, cy = x + r, y + r; pts = []
        for k in range(10):
            a = -math.pi/2 + k*math.pi/5; rr = r if k % 2 == 0 else r*.38; pts.append((cx + rr*math.cos(a), cy + rr*math.sin(a)))
        hatch_tab(c, (cx - 5*s, cy + r*.55), (cx + 5*s, cy + r*.55), (0, 1), 0.01, 0) if False else None
        c.setFillColorRGB(*col); c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.35); c.drawPath(path_of(c, pts), stroke=1, fill=1)
        c.setFillColorRGB(1, 1, 1); c.circle(cx, cy, r*.28, stroke=1, fill=1); caption(c, x - 2, y + 2*r + 5, 'pegar al centro', 2.6, False); return 2*r, 2*r + 6
    if kind == 'corona':
        w, h = 36*s, 40*s; base = y + h
        hatch_tab(c, (x + 6*s, base), (x + w - 6*s, base), (0, 1), 7, 2)
        for dx, ln, ang in ((-.35, .8, -18), (-.17, .95, -9), (0, 1, 0), (.17, .95, 9), (.35, .8, 18)):
            cx = x + w/2 + dx*w*.55; c.saveState(); c.translate(cx, base); c.rotate(ang)
            L = h*ln; pts = [(-4.2*s, 0), (-5*s, -L*.5), (0, -L), (5*s, -L*.5), (4.2*s, 0)]
            c.setFillColorRGB(*col); c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.3); c.drawPath(path_of(c, pts), stroke=1, fill=1)
            c.setStrokeColorRGB(*mixc(col, (0, 0, 0), .4)); c.line(0, 0, 0, -L*.9); c.restoreState()
        return w, h + 9
    if kind == 'husk':
        w, h = 30*s, 75*s; hatch_tab(c, (x + w*.2, y + h), (x + w*.8, y + h), (0, 1), 7, 2)
        pts = [(x + w/2 + p[0], y + h + p[1]) for p in [(-w*.18, 0), (-w*.5, -h*.4), (-w*.35, -h*.8), (0, -h), (w*.35, -h*.8), (w*.5, -h*.4), (w*.18, 0)]]
        c.setFillColorRGB(*col); c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.35); c.drawPath(path_of(c, pts), stroke=1, fill=1)
        c.setStrokeColorRGB(*mixc(col, (1, 1, 1), .35)); c.setLineWidth(.4)
        for k in (-.2, 0, .2): c.line(x + w/2 + k*w*.4, y + h - 2, x + w/2 + k*w*.9, y + 12)
        return w, h + 9
    if kind == 'hojas_rem':
        w, h = 50*s, 46*s; base = y + h
        hatch_tab(c, (x + w*.3, base), (x + w*.7, base), (0, 1), 7, 2)
        for ang, ln in ((-30, .8), (0, 1), (30, .8)):
            c.saveState(); c.translate(x + w/2, base); c.rotate(ang)
            L = h*ln; c.setStrokeColorRGB(.7, .12, .25); c.setLineWidth(1.6); c.line(0, 0, 0, -L*.45)
            pts = [(0, -L*.3), (-7*s, -L*.55), (-6*s, -L*.85), (0, -L), (6*s, -L*.85), (7*s, -L*.55)]
            c.setFillColorRGB(*col); c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.3); c.drawPath(path_of(c, pts), stroke=1, fill=1); c.restoreState()
        return w, h + 9
    if kind == 'ramita':       # cerezas: dos tallos unidos
        w, h = 30*s, 48*s; hatch_tab(c, (x + w*.5 - 7, y + 2), (x + w*.5 + 7, y + 2), (0, -1), 6, 1.5) if False else None
        c.setStrokeColorRGB(*BROWN); c.setLineWidth(1.4)
        c.line(x + w*.5, y + 6, x + 4*s, y + h); c.line(x + w*.5, y + 6, x + w - 4*s, y + h)
        hatch_tab(c, (x + 2*s, y + h), (x + 7*s, y + h), (0, 1), 6, .5); hatch_tab(c, (x + w - 7*s, y + h), (x + w - 2*s, y + h), (0, 1), 6, .5)
        c.setFillColorRGB(*GREEN); pts = [(x + w*.5, y + 6), (x + w*.5 + 9*s, y - 1), (x + w*.5 + 16*s, y + 6), (x + w*.5 + 7*s, y + 11)]
        c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.3); c.drawPath(path_of(c, pts), stroke=1, fill=1); return w, h + 7
    return 0, 0

# ---------------------------------- formas ----------------------------------
def draw_box(c, ox, oy, W, D, H, side_fn, top_fn, bot_fn, tab=7):
    ws = [W, D, W, D]; xs = [ox]
    for v in ws: xs.append(xs[-1] + v)
    y0 = oy + D; y1 = y0 + H
    for k in (0, 1, 3):
        hatch_tab(c, (xs[k], y0), (xs[k+1], y0), (0, -1), tab); hatch_tab(c, (xs[k], y1), (xs[k+1], y1), (0, 1), tab)
    hatch_tab(c, (xs[4], y0), (xs[4], y1), (1, 0), tab)
    for k in range(4):
        r = (xs[k], y0, ws[k], H); c.saveState(); p = c.beginPath(); p.rect(*r); c.clipPath(p, stroke=0, fill=0); side_fn(k, r); c.restoreState(); outline_rect(c, r)
        if k: dashed(c, (xs[k], y0), (xs[k], y1))
    for fn, yy in ((top_fn, oy), (bot_fn, y1)):
        r = (xs[2], yy, W, D); c.saveState(); p = c.beginPath(); p.rect(*r); c.clipPath(p, stroke=0, fill=0); fn(r); c.restoreState(); outline_rect(c, r)
    dashed(c, (xs[2], y0), (xs[3], y0)); dashed(c, (xs[2], y1), (xs[3], y1))
    return xs[4] + tab - ox, 2*D + H

def draw_cyl(c, ox, oy, r, H, wrap_fn, top_fn, bot_fn, ntabs=14):
    Lw = 2*math.pi*r
    hatch_tab(c, (ox + Lw, oy), (ox + Lw, oy + H), (1, 0), 7)
    c.saveState(); p = c.beginPath(); p.rect(ox, oy, Lw, H); c.clipPath(p, stroke=0, fill=0); wrap_fn((ox, oy, Lw, H)); c.restoreState(); outline_rect(c, (ox, oy, Lw, H))
    for k in range(1, 4): pass
    circles = []
    for nm, fn, cx, cy in (('sup', top_fn, ox + r + 6, oy + H + 16 + r), ('inf', bot_fn, ox + 3*r + 22, oy + H + 16 + r)):
        for k in range(ntabs):
            a0 = 2*math.pi*k/ntabs; a1 = 2*math.pi*(k + .72)/ntabs
            p0 = (cx + r*math.cos(a0), cy + r*math.sin(a0)); p1 = (cx + r*math.cos(a1), cy + r*math.sin(a1)); am = (a0 + a1)/2
            hatch_tab(c, p0, p1, (math.cos(am), math.sin(am)), 6, 1.2)
        c.saveState(); p = c.beginPath(); p.circle(cx, cy, r); c.clipPath(p, stroke=0, fill=0); fn((cx - r, cy - r, 2*r, 2*r)); c.restoreState()
        c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.35); c.circle(cx, cy, r, stroke=1, fill=0); circles.append((cx, cy))
    caption(c, ox + r - 6, oy + H + 11, 'Tapa superior', 3.0, False); caption(c, ox + 3*r + 16, oy + H + 11, 'Tapa inferior', 3.0, False)
    return Lw + 7, H + 16 + 2*r + 6

def draw_cone(c, ox, oy, R, rb, tex_fn, ridge=None):
    ang = 2*math.pi*rb/R; ax, ay = ox + R*math.sin(min(ang, math.pi)/2) if ang < math.pi else ox + R, oy
    ax = ox + R*(math.sin(ang/2) if ang < math.pi else 1)
    n = 60; arc = [(ax + R*math.sin(-ang/2 + ang*k/n), ay + R*math.cos(-ang/2 + ang*k/n)) for k in range(n + 1)]
    poly = [(ax, ay)] + arc
    e0, e1 = (ax, ay), arc[-1]; vx, vy = e1[0]-e0[0], e1[1]-e0[1]; L = math.hypot(vx, vy); nx, ny = vy/L, -vx/L
    hatch_tab(c, e0, e1, (nx, ny), 8, 4)
    c.saveState(); c.clipPath(path_of(c, poly), stroke=0, fill=0); tex_fn(ax, ay, R, ang); c.restoreState()
    c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.4); c.drawPath(path_of(c, poly), stroke=1, fill=0)
    return 2*R*math.sin(min(ang, math.pi)/2) + 10, R + 6

def tex_cone(slug, tw=None):
    im = reader(art(slug).resize((512, 512), Image.LANCZOS))
    def f(ax, ay, R, ang):
        w = tw or 2*R*math.sin(min(ang, math.pi)/2)*1.1
        # cubre el sector con el arte, centrado sobre la bisectriz
        image_in(c_ref[0], im, ax - w/2, ay + R*.05, w, R*1.0)
    return f
c_ref = [None]

# ---------------------------------- piezas ----------------------------------
def page_start(c): c.saveState(); c.translate(0, LH*mm); c.scale(mm, -mm)
def page_end(c, title, desc):
    c.restoreState(); c.setFont('Helvetica-Bold', 14); c.setFillColorRGB(.1, .1, .1); c.drawString(10*mm, 8*mm, title)
    c.setFont('Helvetica', 7.5); c.drawString(10*mm, 3.8*mm, desc + ' · Imprimir al 100% en A4 apaisado · Línea continua: cortar · Línea punteada: doblar · Rayado: pegamento'); c.showPage()

STEPS_CAJA = ['Imprimí esta hoja al 100% en papel de 150 g.', 'Cortá por la línea continua exterior, con tijera.', 'Doblá hacia adentro todas las líneas punteadas.', 'Pegá las solapas rayadas por dentro de la caja.', 'Cerrá la última cara.']
STEPS_CIL = ['Imprimí esta hoja al 100% en papel de 150 g.', 'Cortá el rectángulo con su solapa y las dos tapas con sus lengüetas.', 'Doblá las lengüetas de las tapas hacia atrás.', 'Enrollá el rectángulo y pegá la solapa para formar el tubo.', 'Pegá cada tapa por dentro del tubo con sus lengüetas.']
STEPS_CONO = ['Imprimí esta hoja al 100% en papel de 150 g.', 'Cortá el sector por su borde (incluida la solapa rayada).', 'Enrollalo formando un cono y pegá la solapa rayada.']

def box_piece(c, slug, name, W, D, H, top='dimple', accs=(), bot_col=None, rot=False, topart=None, extra_steps=(), zoom=1.0, tag=None, side_art=None, topcol=None, instr_x=None, cx=.5, topart_zoom=1.0):
    side = side_art or slug; col = avg_rgb(side); topc = topcol or col; botc = bot_col or col
    def sfn(k, r):
        fill_rect(c, r, col); image_in(c, face_img(side, r[2], r[3], rot=rot, mirror=(k % 2 == 1), zoom=zoom, cx=cx), *r)
    def tfn(r):
        if topart: image_in(c, face_img(topart, r[2], r[3]), *r); return
        fill_rect(c, r, topc); cx, cy = r[0] + r[2]/2, r[1] + r[3]/2
        if top == 'dimple': c.setFillColorRGB(*mixc(topc, (0, 0, 0), .35)); c.circle(cx, cy, min(r[2], r[3])*.11, stroke=0, fill=1)
        elif top == 'ring': c.setStrokeColorRGB(*mixc(topc, (0, 0, 0), .3)); c.setLineWidth(.5); c.circle(cx, cy, min(r[2], r[3])*.2, stroke=1, fill=0); c.setFillColorRGB(*GREEN); c.circle(cx, cy, 2.6, stroke=0, fill=1)
        elif top == 'nub': c.setFillColorRGB(*mixc(topc, (.3, .4, 0), .4)); c.circle(cx, cy, 3, stroke=0, fill=1)
        elif top == 'calyx':
            pts = []
            for k in range(10):
                a = -math.pi/2 + k*math.pi/5; rr = r[2]*.32 if k % 2 == 0 else r[2]*.12; pts.append((cx + rr*math.cos(a), cy + rr*math.sin(a)))
            c.setFillColorRGB(*GREEN); c.setStrokeColorRGB(*DGREEN); c.setLineWidth(.3); c.drawPath(path_of(c, pts), stroke=1, fill=1)
        elif top == 'dry':
            c.setStrokeColorRGB(*mixc(topc, (0, 0, 0), .45)); c.setLineWidth(.5)
            for a in range(0, 360, 30): c.line(cx, cy, cx + r[2]*.2*math.cos(math.radians(a)), cy + r[3]*.2*math.sin(math.radians(a)))
    def bfn(r): fill_rect(c, r, botc)
    page_start(c)
    ox, oy = 14, 18
    w, h = draw_box(c, ox, oy, W, D, H, sfn, tfn, bfn)
    ix = instr_x if instr_x else min(ox + w + 8, 297 - 66)
    iw = 297 - 8 - ix
    ih = instructions(c, ix, 20, iw, name, STEPS_CAJA + list(extra_steps))
    ay = 20 + ih + 10; ax = ix
    for kind, s_, colr in accs:
        aw, ah = acc(c, kind, ax, ay, s_, colr)
        ax += aw + 8
    page_end(c, f'{name} de papel', f'Caja de {W:g} × {D:g} × {H:g} mm')

def cyl_piece(c, slug, name, r, H, rot=False, topslug=None, botcol=None, wrap_col=None, accs=(), hole=False, extra='', pleats=False):
    col = avg_rgb(slug); wc = wrap_col or col
    def wfn(rect):
        fill_rect(c, rect, wc)
        if pleats:
            c.setStrokeColorRGB(*mixc(wc, (0, 0, 0), .22)); c.setLineWidth(.45)
            xx = rect[0]
            while xx < rect[0] + rect[2]: c.line(xx, rect[1], xx - 1.5, rect[1] + rect[3]); xx += 3.2
        if wrap_col is None: image_in(c, tile_img(slug, rect[2], rect[3], rot=rot), *rect)
    def tfn(rect):
        cx, cy = rect[0] + rect[2]/2, rect[1] + rect[3]/2
        if topslug: c.setFillColorRGB(1, 1, 1); c.rect(*rect, stroke=0, fill=1); image_in(c, face_img(topslug, rect[2], rect[3]), *rect)
        else: fill_rect(c, rect, botcol or col)
        if hole: c.setFillColorRGB(1, 1, 1); c.circle(cx, cy, r*.28, stroke=0, fill=1); c.setStrokeColorRGB(.2, .2, .2); c.setLineWidth(.3); c.setDash(1.2, 1.2); c.circle(cx, cy, r*.28, stroke=1, fill=0); c.setDash()
    def bfn(rect): fill_rect(c, rect, botcol or wc)
    page_start(c)
    ox, oy = 14, 16
    w, h = draw_cyl(c, ox, oy, r, H, wfn, tfn, bfn)
    ix = ox + 4*r + 40; iw = 297 - 8 - ix
    steps = STEPS_CIL
    ih = instructions(c, ix, oy + H + 12, iw, name, steps) if ix < 200 else instructions(c, ix, oy + H + 12, iw, name, steps)
    ay = 20; ax = max(14 + w + 6, 215)
    for kind, s_, colr in accs:
        aw, ah = acc(c, kind, ax, ay, s_, colr); ax += aw + 8
    if hole: caption(c, ox + r - 14, oy + H + 16 + 2*r + 9, 'Recortá el agujero central de la tapa superior', 3.0, False)
    page_end(c, f'{name} de papel', f'Cilindro de {2*r:.0f} mm de diámetro × {H:g} mm de alto{extra}')

def cone_piece(c, slug, name, R, rb, accs=(), scoop=None, tint=None, extra=''):
    im = reader(art(slug).resize((512, 512), Image.LANCZOS)); colr = avg_rgb(slug)
    def tex(ax, ay, R_, ang):
        fill = tint or colr; c.setFillColorRGB(*fill); c.rect(ax - R_, ay, 2*R_, R_ + 2, stroke=0, fill=1)
        w = 2*R_*math.sin(min(ang, math.pi)/2)
        image_in(c, im, ax - R_*.62, ay + R_*.02, R_*1.24, R_*1.24)
    page_start(c)
    w, h = draw_cone(c, 14, 16, R, rb, tex)
    ix = 14 + w + 10
    if ix > 215: ix = 14 + w + 4
    iw = 297 - 8 - ix
    ih = instructions(c, ix, 20, iw, name, STEPS_CONO + ([f'Pegá las piezas sueltas por sus solapas rayadas.'] if accs else ['¡Listo para jugar a la tienda!']))
    ay = 20 + ih + 10; ax = ix
    for kind, s_, colr_ in accs:
        aw, ah = acc(c, kind, ax, ay, s_, colr_); ax += aw + 8
    if scoop:
        scoop(c, ix, max(ay + 52, 110))
    page_end(c, f'{name} de papel', f'Cono de {R:g} mm de largo y boca de {2*rb:.0f} mm{extra}')

# ---- prisma (disposición de la torta): triángulo + 2 rectángulos + dorso + triángulo inferior ----
def prism_piece(c, slug, name, s_, ang_deg, d, top_slug, side_col, crust_col, under_col, accs=(), extra=''):
    ang = math.radians(ang_deg); b = 2*s_*math.sin(ang/2); ht = s_*math.cos(ang/2)
    P = (0.0, 0.0); U = (ht, -b/2); V = (ht, b/2)
    def out_n(p, q, ref):
        vx, vy = q[0]-p[0], q[1]-p[1]; L = math.hypot(vx, vy); nx, ny = vy/L, -vx/L
        mx, my = (p[0]+q[0])/2, (p[1]+q[1])/2
        if (ref[0]-mx)*nx + (ref[1]-my)*ny > 0: nx, ny = -nx, -ny
        return (nx, ny)
    cen = ((P[0]+U[0]+V[0])/3, (P[1]+U[1]+V[1])/3)
    nA = out_n(P, U, cen); nB = out_n(P, V, cen)
    A = [P, U, (U[0]+nA[0]*d, U[1]+nA[1]*d), (P[0]+nA[0]*d, P[1]+nA[1]*d)]
    B = [P, V, (V[0]+nB[0]*d, V[1]+nB[1]*d), (P[0]+nB[0]*d, P[1]+nB[1]*d)]
    Rr = [U, V, (V[0]+d, V[1]), (U[0]+d, U[1])]
    # T2: reflejo de U respecto de la recta P-V, desplazado por nB*d
    vx, vy = V[0]-P[0], V[1]-P[1]; L2 = vx*vx + vy*vy; t = ((U[0]-P[0])*vx + (U[1]-P[1])*vy)/L2
    Uo = (2*(P[0] + t*vx) - U[0], 2*(P[1] + t*vy) - U[1])
    T2 = [(P[0]+nB[0]*d, P[1]+nB[1]*d), (V[0]+nB[0]*d, V[1]+nB[1]*d), (Uo[0]+nB[0]*d, Uo[1]+nB[1]*d)]
    T1 = [P, U, V]
    allp = [p for f in (A, B, Rr, T1, T2) for p in f]
    minx = min(p[0] for p in allp) - 10; maxx = max(p[0] for p in allp) + 10; miny = min(p[1] for p in allp) - 10; maxy = max(p[1] for p in allp) + 10
    sc = min(1.0, 180/(maxx-minx), 178/(maxy-miny)); ox, oy = 12 - minx*sc, 14 - miny*sc
    X = lambda p: (ox + p[0]*sc, oy + p[1]*sc); Pn = lambda f: [X(p) for p in f]
    A_, B_, R_, T1_, T2_ = Pn(A), Pn(B), Pn(Rr), Pn(T1), Pn(T2)
    cn = lambda f: (sum(p[0] for p in f)/len(f), sum(p[1] for p in f)/len(f))
    page_start(c)
    for (p, q, ref) in ((R_[0], R_[3], cn(R_)), (R_[1], R_[2], cn(R_)), (B_[0], B_[3], cn(B_)), (T2_[1], T2_[2], cn(T2_)), (T2_[2], T2_[0], cn(T2_))):
        hatch_tab(c, p, q, out_n(p, q, ref), 7)
    def faceP(poly_, col): c.setFillColorRGB(*col); c.drawPath(path_of(c, poly_), stroke=0, fill=1)
    # lados A y B (capas de queso y masa)
    for poly_ in (A_, B_):
        faceP(poly_, side_col)
        c.saveState(); c.clipPath(path_of(c, poly_), stroke=0, fill=0)
        pa, pb, pc_, pd = poly_  # borde pa-pb es el lado del triángulo
        vx, vy = pb[0]-pa[0], pb[1]-pa[1]; Ls = math.hypot(vx, vy); ux, uy = vx/Ls, vy/Ls; nx, ny = pd[0]-pa[0], pd[1]-pa[1]; nl = math.hypot(nx, ny); nx, ny = nx/nl, ny/nl
        c.setStrokeColorRGB(1, .82, .25); c.setLineWidth(nl*.45); c.line(pa[0] + nx*nl*.22, pa[1] + ny*nl*.22, pb[0] + nx*nl*.22, pb[1] + ny*nl*.22)
        c.setStrokeColorRGB(*mixc(crust_col, (1, 1, 1), .25)); c.setLineWidth(nl*.18); c.line(pa[0] + nx*nl*.9, pa[1] + ny*nl*.9, pb[0] + nx*nl*.9, pb[1] + ny*nl*.9)
        c.restoreState()
        c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.35); c.drawPath(path_of(c, poly_), stroke=1, fill=0)
    faceP(R_, crust_col); c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.35); c.drawPath(path_of(R_), stroke=1, fill=0) if False else None
    c.saveState(); c.clipPath(path_of(c, R_), stroke=0, fill=0); c.setStrokeColorRGB(*mixc(crust_col, (0, 0, 0), .2)); c.setLineWidth(.5)
    for k in range(10): c.line(R_[0][0] + (R_[3][0]-R_[0][0])*k/10, R_[0][1] + (R_[3][1]-R_[0][1])*k/10, R_[1][0] + (R_[2][0]-R_[1][0])*k/10, R_[1][1] + (R_[2][1]-R_[1][1])*k/10)
    c.restoreState(); c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.35); c.drawPath(path_of(c, R_), stroke=1, fill=0)
    # T1 con el arte
    c.setFillColorRGB(*avg_rgb(top_slug)); c.drawPath(path_of(c, T1_), stroke=0, fill=1)
    c.saveState(); c.clipPath(path_of(c, T1_), stroke=0, fill=0)
    xs_ = [p[0] for p in T1_]; ys_ = [p[1] for p in T1_]; sz = max(max(xs_)-min(xs_), max(ys_)-min(ys_))*1.05
    image_in(c, reader(art(top_slug).resize((768, 768), Image.LANCZOS)), (min(xs_)+max(xs_))/2 - sz/2, (min(ys_)+max(ys_))/2 - sz/2, sz, sz); c.restoreState()
    c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.35); c.drawPath(path_of(c, T1_), stroke=1, fill=0)
    faceP(T2_, under_col); c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.35); c.drawPath(path_of(c, T2_), stroke=1, fill=0)
    for a, b_ in ((T1_[0], T1_[1]), (T1_[0], T1_[2]), (T1_[1], T1_[2]), (B_[3], B_[2])): dashed(c, a, b_)
    ix = 200; ih = instructions(c, ix, 20, 297 - 8 - ix, name, STEPS_CAJA[:3] + ['Pegá las 5 solapas rayadas por dentro, cada una en el borde que le toca.', '¡Listo para servir en la comidita!'])
    page_end(c, f'{name} de papel', f'Prisma triangular (lados {s_*sc:.0f} mm, base {b*sc:.0f} mm, alto {d*sc:.0f} mm) · armado como la torta{extra}')

# ================================ CATÁLOGO ================================
def build_all(outdir):
    # ------------ FRUTAS ------------
    fr = canvas.Canvas(os.path.join(outdir, 'FRUTAS-moldes.pdf'), pagesize=(LW*mm, LH*mm)); fr.setTitle('Frutas de papel'); fr.setAuthor('Mundo Papel')
    box_piece(fr, 'manzana', 'Manzana', 46, 46, 44, 'dimple', [('tallo', 1, BROWN), ('hoja', 1, GREEN)])
    box_piece(fr, 'pera', 'Pera', 40, 40, 58, 'dimple', [('tallo', 1, BROWN), ('hoja', 1, GREEN)])
    box_piece(fr, 'naranja', 'Naranja', 48, 48, 46, 'ring', [('hoja', 1, GREEN)])
    box_piece(fr, 'durazno', 'Durazno', 46, 46, 46, 'dimple', [('hoja', 1, GREEN), ('tallo', .8, BROWN)])
    box_piece(fr, 'limon', 'Limón', 40, 40, 54, 'nub', [('hoja', 1, GREEN)])
    # frutilla: cono + cáliz
    cone_piece(fr, 'frutilla', 'Frutilla', 62, 22, [('caliz', 1.0, GREEN)], extra=' · el cáliz verde se pega arriba')
    cone_piece(fr, 'uvas', 'Uvas', 72, 20, [('tallo', 1, BROWN), ('hoja', 1.1, GREEN)])
    # cerezas: 2 cubitos + ramita
    def cerezas(c):
        page_start(c); col = avg_rgb('cerezas')
        for i, ox in enumerate((14, 134)):
            draw_box(c, ox, 22, 26, 26, 26, lambda k, r: (fill_rect(c, r, col), image_in(c, face_img('cerezas', r[2], r[3], mirror=(k % 2 == 1)), *r)),
                     lambda r: (fill_rect(c, r, col), c.setFillColorRGB(*mixc(col, (0, 0, 0), .35)), c.circle(r[0] + r[2]/2, r[1] + r[3]/2, 2.6, stroke=0, fill=1)), lambda r: fill_rect(c, r, col), 6)
            caption(c, ox, 18, f'Cereza {i+1}', 3.2)
        ih = instructions(c, 14, 100, 90, 'Cerezas', STEPS_CAJA + ['Pegá la ramita a las dos cerezas por sus solapas.'])
        acc(c, 'ramita', 130, 100, 1.2, BROWN)
        page_end(c, 'Cerezas de papel', 'Dos cajitas de 26 × 26 × 26 mm + ramita')
    cerezas(fr)
    cyl_piece(fr, 'anana', 'Ananá', 19, 62, accs=[('corona', 1.1, GREEN)], topslug=None)
    cyl_piece(fr, 'kiwi', 'Kiwi', 23, 26, topslug='kiwi', wrap_col=(.45, .32, .18), extra=' · tapa de pulpa')
    fr.save()
    # ------------ VERDURAS ------------
    ve = canvas.Canvas(os.path.join(outdir, 'VERDURAS-moldes.pdf'), pagesize=(LW*mm, LH*mm)); ve.setTitle('Verduras de papel'); ve.setAuthor('Mundo Papel')
    cyl_piece(ve, 'lechuga', 'Lechuga', 25, 44, extra='')
    cyl_piece(ve, 'choclo', 'Choclo', 15, 80, accs=[('husk', 1, (.55, .78, .4)), ('husk', 1, (.45, .7, .32))])
    box_piece(ve, 'papa', 'Papa', 50, 42, 36, 'dimple', [])
    box_piece(ve, 'cebolla', 'Cebolla', 44, 44, 40, 'dry', [('tallo', .9, (.7, .55, .25))])
    box_piece(ve, 'morron', 'Morrón', 46, 46, 50, 'calyx', [('tallo', 1, GREEN)])
    box_piece(ve, 'brocoli', 'Brócoli', 46, 46, 46, 'dimple', [('tallo', 1.4, (.5, .75, .35))], topart='brocoli')
    box_piece(ve, 'berenjena', 'Berenjena', 36, 36, 72, 'calyx', [('tallo', 1, GREEN)])
    cyl_piece(ve, 'pepino', 'Pepino', 17, 84)
    box_piece(ve, 'calabaza', 'Calabaza', 52, 52, 38, 'dimple', [('tallo', 1, BROWN)])
    box_piece(ve, 'remolacha', 'Remolacha', 44, 44, 44, 'dimple', [('hojas_rem', 1, GREEN)])
    ve.save()
    # ------------ COMIDAS ------------
    co = canvas.Canvas(os.path.join(outdir, 'COMIDAS-moldes.pdf'), pagesize=(LW*mm, LH*mm)); co.setTitle('Comidas de papel'); co.setAuthor('Mundo Papel')
    def scoop(c, x, y):
        col = avg_rgb('bola_helado'); caption(c, x, y - 3, 'Bola de helado (caja de 44 mm)', 3.2)
        draw_box(c, x - 2, y, 22, 22, 22, lambda k, r: (fill_rect(c, r, col), image_in(c, face_img('bola_helado', r[2], r[3], mirror=(k % 2 == 1)), *r)), lambda r: (fill_rect(c, r, col), image_in(c, face_img('bola_helado', r[2], r[3]), *r)), lambda r: fill_rect(c, r, col), 5)
    cone_piece(co, 'cono_waffle', 'Helado', 95, 21, scoop=scoop, extra=' · cucurucho + bola')
    prism_piece(co, 'pizza', 'Pizza', 78, 40, 12, 'pizza', (.93, .78, .45), (.78, .52, .22), (.9, .75, .5))
    box_piece(co, 'sandwich', 'Sándwich', 44, 44, 30, 'none', [], topcol=(.9, .72, .4), bot_col=(.9, .72, .4), zoom=2.0, cx=.25, extra_steps=['¡Ya está tu sándwich!'])
    box_piece(co, 'pancho', 'Pancho', 30, 30, 90, 'none', [], rot=True, topcol=(.93, .74, .42), bot_col=(.93, .74, .42), zoom=1.0)
    cyl_piece(co, 'dona', 'Dona', 30, 22, topslug='dona', wrap_col=(.9, .66, .35), hole=True, botcol=(.9, .66, .35), extra=' · con glaseado')
    # cupcake: pirotín (cilindro) + crema (cono corto)
    cyl_piece(co, 'crema_cupcake', 'Cupcake', 22, 26, wrap_col=(.55, .78, .9), botcol=(.55, .78, .9), pleats=True, extra=' · pirotín; la crema va en la hoja siguiente')
    cone_piece(co, 'crema_cupcake', 'Crema del cupcake', 55, 20, extra=' · se pega sobre el pirotín')
    # huevo: caja baja con el arte arriba y lados blancos
    def huevo(c):
        col = (.98, .97, .93)
        page_start(c)
        w, h = draw_box(c, 14, 18, 48, 48, 12, lambda k, r: fill_rect(c, r, col), lambda r: image_in(c, face_img('huevo', r[2], r[3]), *r), lambda r: fill_rect(c, r, col), 7)
        instructions(c, 14 + w + 8, 20, 297 - 8 - (14 + w + 8), 'Huevo frito', STEPS_CAJA)
        page_end(c, 'Huevo frito de papel', 'Caja baja de 48 × 48 × 12 mm')
    huevo(co)
    box_piece(co, 'leche', 'Leche', 40, 40, 80, 'none', [], topcol=(1, 1, 1), bot_col=(1, 1, 1), zoom=1.0)
    co.save()

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    # el lienzo de reportlab se pasa a las funciones auxiliares
    build_all(out)
