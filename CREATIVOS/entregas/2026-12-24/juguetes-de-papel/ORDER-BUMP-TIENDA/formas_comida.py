# Moldes de frutas, verduras y comidas de papel: la forma se arma por código y la IA ilustra la cara.
# Formas de prueba: CAJA (tomate), PRISMA TRIANGULAR (sandía) y CONO (zanahoria).
import os, math, random, sys
from PIL import Image, ImageDraw, ImageFilter
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader

LW, LH = 297, 210
HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(HERE, 'arte')
INK = (.12, .12, .12)
def rgb(t): return tuple(v/255 for v in t)

def border_rgb(slug):
    im = Image.open(os.path.join(ART, slug + '.png')).convert('RGB').resize((64, 64))
    px = []
    for i in range(6, 58):
        for j in (4, 5, 58, 59): px += [im.getpixel((i, j)), im.getpixel((j, i))]
    return tuple(sum(p[k] for p in px)//len(px) for k in range(3))

# ---------- primitivas (coordenadas en mm, y hacia abajo; el lienzo ya viene invertido) ----------
def path_of(c, pts):
    p = c.beginPath(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; p.close(); return p
def fillpoly(c, pts, col, line=True, lw=.35):
    c.setFillColorRGB(*col); c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(lw)
    c.drawPath(path_of(c, pts), stroke=1 if line else 0, fill=1)
def dashed(c, a, b):
    c.setStrokeColorRGB(.35, .35, .35); c.setLineWidth(.25); c.setDash(1.4, 1.4); c.line(a[0], a[1], b[0], b[1]); c.setDash()
def caption(c, x, y, s, size=3.4, bold=True, col=INK):
    c.saveState(); c.translate(x, y); c.scale(1, -1); c.setFillColorRGB(*col)
    c.setFont('Helvetica-Bold' if bold else 'Helvetica', size); c.drawString(0, 0, s); c.restoreState()
def hatch_tab(c, p, q, out, depth=7, inset=2.2):
    """solapa de pegado rayada sobre la arista p-q, hacia el vector out"""
    p = (p[0], p[1]); q = (q[0], q[1]); L = math.hypot(q[0]-p[0], q[1]-p[1])
    u = ((q[0]-p[0])/L, (q[1]-p[1])/L); n = math.hypot(*out); n = (out[0]/n, out[1]/n)
    ins = min(inset, L*.25)
    pts = [p, (p[0]+u[0]*ins+n[0]*depth, p[1]+u[1]*ins+n[1]*depth), (q[0]-u[0]*ins+n[0]*depth, q[1]-u[1]*ins+n[1]*depth), q]
    c.saveState(); c.clipPath(path_of(c, pts), stroke=0, fill=0)
    c.setFillColorRGB(1, 1, 1); c.drawPath(path_of(c, pts), stroke=0, fill=1)
    c.setStrokeColorRGB(.55, .55, .55); c.setLineWidth(.2)
    xs = [a for a, b in pts]; ys = [b for a, b in pts]
    k = min(xs) - (max(ys) - min(ys)) - 4
    while k < max(xs) + 4:
        c.line(k, max(ys) + 2, k + (max(ys) - min(ys)) + 4, min(ys) - 2); k += 1.5
    c.restoreState()
    c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.35); c.drawPath(path_of(c, pts), stroke=1, fill=0)

def image_in(c, img, x, y, w, h, clip=None):
    c.saveState()
    if clip: c.clipPath(path_of(c, clip), stroke=0, fill=0)
    c.translate(x, y + h); c.scale(1, -1); c.drawImage(img, 0, 0, w, h, mask='auto'); c.restoreState()

def seed(c, cx, cy, s, ang=0):
    c.saveState(); c.translate(cx, cy); c.rotate(ang); c.setFillColorRGB(.12, .12, .12)
    p = c.beginPath(); p.moveTo(0, -s); p.curveTo(s*.9, -s*.1, s*.6, s*.9, 0, s*.9); p.curveTo(-s*.6, s*.9, -s*.9, -s*.1, 0, -s); c.drawPath(p, stroke=0, fill=1); c.restoreState()

def instructions(c, x, y, w, title, steps, hatch_note=True):
    from reportlab.pdfbase.pdfmetrics import stringWidth
    fs = 3.5; lines = []
    for i, s in enumerate(steps, 1):
        cur = ''; first = True
        for wd in s.split():
            t = (cur + ' ' + wd).strip()
            if stringWidth((f'{i}. ' if first else '   ') + t, 'Helvetica', fs) <= w - 8: cur = t
            else: lines.append(((f'{i}. ' if first else '   ') + cur, 4.3)); cur = wd; first = False
        lines.append(((f'{i}. ' if first else '   ') + cur, 5.2))
    h = 13 + sum(l[1] for l in lines) + (9 if hatch_note else 2)
    c.setFillColorRGB(1, 1, 1); c.setStrokeColorRGB(.4, .4, .4); c.setLineWidth(.35); c.setDash(1.6, 1.2)
    c.roundRect(x, y, w, h, 3, stroke=1, fill=0); c.setDash()
    caption(c, x + 4, y + 7, 'CÓMO ARMARLO', 4.2, True, (.15, .3, .75))
    yy = y + 13.5
    for t, dy in lines: caption(c, x + 4, yy, t, fs, False); yy += dy
    if hatch_note:
        hx, hy = x + 4, y + h - 7.5
        c.saveState(); c.clipPath(path_of(c, [(hx, hy), (hx + 8, hy), (hx + 8, hy + 4), (hx, hy + 4)]), stroke=0, fill=0)
        c.setStrokeColorRGB(.4, .4, .4); c.setLineWidth(.2)
        for k in range(-6, 10): c.line(hx + k, hy + 4.5, hx + 4 + k, hy - .5)
        c.restoreState(); c.setStrokeColorRGB(.3, .3, .3); c.setLineWidth(.25); c.rect(hx, hy, 8, 4, stroke=1, fill=0)
        caption(c, hx + 10, hy + 3.1, '= zona de pegamento', 3.2, False)
    return h

# =============================== FORMA 1: CAJA (tomate) ===============================
def net_caja(c, ox, oy, W, D, H, paint_face, paint_cap):
    ws = [W, D, W, D]; xs = [ox]
    for v in ws: xs.append(xs[-1] + v)
    y0 = oy + D; y1 = y0 + H
    for k in (0, 1, 3):                                # tapas se pegan a las 3 caras sin tapa
        hatch_tab(c, (xs[k], y0), (xs[k+1], y0), (0, -1), 7); hatch_tab(c, (xs[k], y1), (xs[k+1], y1), (0, 1), 7)
    hatch_tab(c, (xs[4], y0), (xs[4], y1), (1, 0), 7)
    for k in range(4):
        r = (xs[k], y0, ws[k], H); paint_face(k, r)
        fillpoly(c, [(r[0], r[1]), (r[0]+r[2], r[1]), (r[0]+r[2], r[1]+r[3]), (r[0], r[1]+r[3])], None or (1, 1, 1), True, .35) if False else None
        c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.35); c.rect(*r, stroke=1, fill=0)
        if k: dashed(c, (xs[k], y0), (xs[k], y1))
    for nm, yy in (('top', oy), ('bottom', y1)):
        r = (xs[2], yy, W, D); paint_cap(nm, r); c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.35); c.rect(*r, stroke=1, fill=0)
    dashed(c, (xs[2], y0), (xs[3], y0)); dashed(c, (xs[2], y1), (xs[3], y1))
    return xs[4] + 7 - ox, D*2 + H

def pieza_tomate(c):
    col = rgb(border_rgb('tomate')); img = ImageReader(os.path.join(ART, 'tomate.png'))
    S = 50
    def face(k, r):
        c.setFillColorRGB(*col); c.rect(*r, stroke=0, fill=1)
        if k == 2: image_in(c, img, *r)
    def cap(nm, r):
        c.setFillColorRGB(*col); c.rect(*r, stroke=0, fill=1)
        if nm == 'top':                                   # cáliz verde en forma de estrella
            cx, cy = r[0] + r[2]/2, r[1] + r[3]/2; pts = []
            for k in range(10):
                a = -math.pi/2 + k*math.pi/5; rr = 17 if k % 2 == 0 else 6; pts.append((cx + rr*math.cos(a), cy + rr*math.sin(a)))
            c.setFillColorRGB(.24, .62, .26); c.setStrokeColorRGB(.1, .4, .15); c.setLineWidth(.3); c.drawPath(path_of(c, pts), stroke=1, fill=1)
            c.setFillColorRGB(.35, .24, .12); c.circle(cx, cy, 2.6, stroke=0, fill=1)
    net_caja(c, 14, 20, S, S, S, face, cap)
    caption(c, 14, 15, 'Frente: cara del tomate', 3.4);
    instructions(c, 226, 22, 62, 'tomate', ['Imprimí esta hoja al 100% en papel de 150 g.', 'Cortá por la línea continua exterior, con tijera.', 'Doblá hacia adentro todas las líneas punteadas.', 'Pegá las solapas rayadas por dentro de la caja.', 'Cerrá la última cara y listo: ¡ya podés venderlo en tu verdulería!'])
    return 'Tomate', 'Caja de 50 × 50 × 50 mm'

# =============================== FORMA 2: PRISMA TRIANGULAR (sandía) ===============================
def pieza_sandia(c):
    col = rgb(border_rgb('sandia')); img = ImageReader(os.path.join(ART, 'sandia.png'))
    L = 70.0; ang = math.radians(36); b = 2*L*math.sin(ang/2); ht = L*math.cos(ang/2); d = 36.0
    ox, oy = 14, 18
    rindc = (.24, .6, .28); rindd = (.1, .4, .18)
    x1 = ox + L; x2 = x1 + b; x3 = x2 + L
    ytop = oy; y0 = oy + ht; y1 = y0 + d; ybot = y1 + ht
    rnd = random.Random(3)
    # solapas: 4 largas (bordes de las dos caras de pulpa) + 1 en el extremo
    hatch_tab(c, (ox, y0), (x1, y0), (0, -1), 7); hatch_tab(c, (x2, y0), (x3, y0), (0, -1), 7)
    hatch_tab(c, (ox, y1), (x1, y1), (0, 1), 7); hatch_tab(c, (x2, y1), (x3, y1), (0, 1), 7)
    hatch_tab(c, (x3, y0), (x3, y1), (1, 0), 7)
    def pulpa(x, y, w, h, band_side):
        c.setFillColorRGB(*col); c.rect(x, y, w, h, stroke=0, fill=1)
        bw = 7
        bx = x if band_side == 'l' else x + w - bw
        c.setFillColorRGB(.98, .96, .85); c.rect(bx, y, bw*.45, h, stroke=0, fill=1) if band_side == 'l' else None
        # banda blanca y verde junto a la cáscara
        if band_side == 'l': c.setFillColorRGB(.98, .96, .85); c.rect(x + bw*.55, y, bw*.45, h, stroke=0, fill=1); c.setFillColorRGB(*rindc); c.rect(x, y, bw*.55, h, stroke=0, fill=1)
        else: c.setFillColorRGB(.98, .96, .85); c.rect(x + w - bw, y, bw*.45, h, stroke=0, fill=1); c.setFillColorRGB(*rindc); c.rect(x + w - bw*.55, y, bw*.55, h, stroke=0, fill=1)
        for _ in range(7):
            sx = x + 12 + rnd.random()*(w - 26); sy = y + 5 + rnd.random()*(h - 10); seed(c, sx, sy, 2.1, rnd.uniform(-30, 30))
        c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.35); c.rect(x, y, w, h, stroke=1, fill=0)
    pulpa(ox, y0, L, d, 'r'); pulpa(x2, y0, L, d, 'l')
    # cáscara
    c.setFillColorRGB(*rindc); c.rect(x1, y0, b, d, stroke=0, fill=1)
    c.setStrokeColorRGB(*rindd); c.setLineWidth(1.3)
    for k in range(1, 5):
        xx = x1 + b*k/5; p = c.beginPath(); p.moveTo(xx, y0)
        for t in range(1, 13): p.lineTo(xx + 1.6*math.sin(t*1.3 + k), y0 + d*t/12)
        c.drawPath(p, stroke=1, fill=0)
    c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.35); c.rect(x1, y0, b, d, stroke=1, fill=0)
    # triángulos (arriba con cara, abajo con semillas)
    top = [(x1, y0), (x2, y0), ((x1 + x2)/2, ytop)]
    bot = [(x1, y1), (x2, y1), ((x1 + x2)/2, ybot)]
    for tri, face_ in ((top, True), (bot, False)):
        c.setFillColorRGB(*col); c.drawPath(path_of(c, tri), stroke=0, fill=1)
        c.saveState(); c.clipPath(path_of(c, tri), stroke=0, fill=0)
        cx = (x1 + x2)/2
        # banda blanca/verde en la base (junto a la cáscara)
        by = y0 if face_ else y1; sg = 1 if face_ else -1
        c.setFillColorRGB(.98, .96, .85); c.rect(x1, by - (3.2 if face_ else 0), b, 3.2, stroke=0, fill=1)
        c.setFillColorRGB(*rindc); c.rect(x1, by - (7 if face_ else -3.2), b, 3.8, stroke=0, fill=1)
        if face_:
            fw = 40; image_in(c, img, cx - fw/2, y0 - ht*.42 - fw/2, fw, fw)
        else:
            for sx, sy in ((cx, y1 + 30), (cx - 6, y1 + 46), (cx + 6, y1 + 46), (cx, y1 + 58)): seed(c, sx, sy, 2.0, rnd.uniform(-25, 25))
        c.restoreState()
        c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.35); c.drawPath(path_of(c, tri), stroke=1, fill=0)
    for a, bb in (((x1, y0), (x2, y0)), ((x1, y1), (x2, y1)), ((x1, y0), (x1, y1)), ((x2, y0), (x2, y1))): dashed(c, a, bb)
    instructions(c, 214, 22, 70, 'sandia', ['Imprimí esta hoja al 100% en papel de 150 g.', 'Cortá por la línea continua exterior, con tijera.', 'Doblá hacia adentro todas las líneas punteadas.', 'Pegá las 4 solapas largas por dentro, a los lados de los triángulos.', 'Pegá la solapa del extremo para cerrar. ¡Ya tenés tu rodaja de sandía!'])
    return 'Sandía', f'Prisma triangular: lados de {L:.0f} mm, base de {b:.0f} mm, espesor {d:.0f} mm'


# ======= FORMA 2 (versión del ejemplo): PRISMA TRIANGULAR con la disposición «en abanico» =======
def pieza_sandia_ejemplo(c):
    col = rgb(border_rgb('sandia'))
    art0 = Image.open(os.path.join(ART, 'sandia.png')).convert('RGB'); W0 = art0.width
    crop = art0.crop((int(W0*.2), int(W0*.2), int(W0*.8), int(W0*.8))).resize((480, 480), Image.LANCZOS).convert('RGBA')
    m_ = Image.new('L', (480, 480), 0); ImageDraw.Draw(m_).ellipse((38, 38, 442, 442), fill=255)
    crop.putalpha(m_.filter(ImageFilter.GaussianBlur(38))); tmpf = os.path.join(ART, '_sandia_tmp.png'); crop.save(tmpf); fimg = ImageReader(tmpf)
    # proporciones medidas del ejemplo: base 312, lados 380, profundidad 145 (px) -> escala a mm
    s_ = 80.0; b = s_*312/380; d = s_*145/380; ht = math.sqrt(s_*s_ - (b/2)**2)
    C0 = (0.0, 0.0); B = (0.0, b); A = (ht, b/2)
    n1 = (b/2/s_, -ht/s_); n2 = (b/2/s_, ht/s_)
    add = lambda p, n, k=1: (p[0] + n[0]*d*k, p[1] + n[1]*d*k)
    M = [C0, A, add(A, n1), add(C0, n1)]
    Q = [B, A, add(A, n2), add(B, n2)]
    v = (A[0]/s_, A[1]/s_); t = B[0]*v[0] + B[1]*v[1]; pr = (t*v[0], t*v[1])
    Bm = (2*pr[0] - B[0], 2*pr[1] - B[1])
    F1 = [add(C0, n1), add(A, n1), add(Bm, n1)]
    T = [C0, B, A]
    R = [(-d, 0), (0, 0), (0, b), (-d, b)]
    allp = [p for f in (M, Q, F1, T, R) for p in f]
    minx = min(p[0] for p in allp) - 12; maxx = max(p[0] for p in allp) + 12; miny = min(p[1] for p in allp) - 12; maxy = max(p[1] for p in allp) + 12
    sc = min(1.0, 178/(maxx - minx), 188/(maxy - miny))
    ox, oy = 10 - minx*sc, 10 - miny*sc
    X = lambda p: (ox + p[0]*sc, oy + p[1]*sc)
    P = lambda f: [X(p) for p in f]
    rnd = random.Random(11)
    rind = (.3, .62, .3); rindd = (.1, .4, .18); cream = (.98, .96, .86); lgreen = (.62, .8, .5)
    # --- solapas (5): arriba y abajo de la cáscara, extremo de M/Q, y dos en el segundo triángulo
    def edge_out(p, q, ref):
        mx, my = (p[0] + q[0])/2, (p[1] + q[1])/2; vx, vy = q[0]-p[0], q[1]-p[1]; L = math.hypot(vx, vy); nx, ny = vy/L, -vx/L
        if (ref[0]-mx)*nx + (ref[1]-my)*ny > 0: nx, ny = -nx, -ny
        return (nx, ny)
    cen = lambda f: (sum(p[0] for p in f)/len(f), sum(p[1] for p in f)/len(f))
    Rp, Mp, Qp, F1p, Tp = P(R), P(M), P(Q), P(F1), P(T)
    for (p, q, ref) in ((Rp[0], Rp[1], cen(Rp)), (Rp[3], Rp[2], cen(Rp)), (Mp[1], Mp[2], cen(Mp)), (F1p[0], F1p[2], cen(F1p)), (F1p[1], F1p[2], cen(F1p))):
        hatch_tab(c, p, q, edge_out(p, q, ref), 8)
    def band(face, edge, wgreen=3.8, wwhite=7.0):
        c.saveState(); c.clipPath(path_of(c, face), stroke=0, fill=0)
        c.setLineCap(0); c.setStrokeColorRGB(*cream); c.setLineWidth(2*wwhite*sc); c.line(edge[0][0], edge[0][1], edge[1][0], edge[1][1])
        c.setStrokeColorRGB(*rind); c.setLineWidth(2*wgreen*sc); c.line(edge[0][0], edge[0][1], edge[1][0], edge[1][1]); c.restoreState()
    def flesh(face, edge, nseeds, face_art=False):
        c.setFillColorRGB(*col); c.drawPath(path_of(c, face), stroke=0, fill=1)
        band(face, edge)
        c.saveState(); c.clipPath(path_of(c, face), stroke=0, fill=0)
        xs = [p[0] for p in face]; ys = [p[1] for p in face]; placed = 0; tries = 0
        while placed < nseeds and tries < 400:
            tries += 1; sx = rnd.uniform(min(xs), max(xs)); sy = rnd.uniform(min(ys), max(ys))
            cx_, cy_ = cen(face)
            # semillas lejos de la franja verde y entre sí
            if not point_in(face, (sx, sy), 9*sc): continue
            if dist_to_edge((sx, sy), edge) < 10*sc: continue
            seed(c, sx, sy, 2.1*sc, rnd.uniform(-35, 35)); placed += 1
        if face_art:
            cx_, cy_ = cen(face); fw = 40*sc; image_in(c, fimg, cx_ - fw/2 + 4*sc, cy_ - fw/2, fw, fw)
        c.restoreState()
        c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.35); c.drawPath(path_of(c, face), stroke=1, fill=0)
    def point_in(face, pt, margin=0):
        x, y = pt; ins = False; n = len(face)
        for i in range(n):
            x1, y1 = face[i]; x2, y2 = face[(i+1) % n]
            if (y1 > y) != (y2 > y) and x < (x2-x1)*(y-y1)/(y2-y1) + x1: ins = not ins
        if not ins: return False
        for i in range(n):
            if dist_seg(pt, face[i], face[(i+1) % n]) < margin: return False
        return True
    def dist_seg(pt, a, b_):
        ax_, ay_ = a; bx_, by_ = b_; px, py = pt; dx, dy = bx_-ax_, by_-ay_; L2 = dx*dx + dy*dy
        t = max(0, min(1, ((px-ax_)*dx + (py-ay_)*dy)/L2)) if L2 else 0
        return math.hypot(px-(ax_+t*dx), py-(ay_+t*dy))
    def dist_to_edge(pt, edge): return dist_seg(pt, edge[0], edge[1])
    # caras de pulpa: la franja verde va del lado de la cáscara
    flesh(Mp, (Mp[0], Mp[3]), 3)                 # lado corto pegado a la cáscara (C0 -> C0+d*n)
    flesh(Qp, (Qp[0], Qp[3]), 3)
    flesh(Tp, (Tp[0], Tp[1]), 0, face_art=True)  # base del triángulo (junto a la cáscara)
    flesh(F1p, (F1p[0], F1p[2]), 3)              # el lado de longitud b del segundo triángulo
    # cáscara
    c.setFillColorRGB(*rind); c.drawPath(path_of(c, Rp), stroke=0, fill=1)
    c.setStrokeColorRGB(*rindd); c.setLineWidth(1.2)
    for k in range(1, 4):
        xx = Rp[0][0] + (Rp[1][0] - Rp[0][0])*k/4; p = c.beginPath(); p.moveTo(xx, Rp[0][1])
        for tt in range(1, 21): p.lineTo(xx + 1.5*math.sin(tt*1.1 + k*2), Rp[0][1] + (Rp[3][1] - Rp[0][1])*tt/20)
        c.drawPath(p, stroke=1, fill=0)
    c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.35); c.drawPath(path_of(c, Rp), stroke=1, fill=0)
    # pliegues
    for a, b_ in ((Tp[0], Tp[1]), (Tp[0], Tp[2]), (Tp[1], Tp[2]), (Mp[3], Mp[2])): dashed(c, a, b_)
    # etiquetas de las solapas de ejemplo
    instructions(c, 196, 150 if False else 130, 90, 'sandia', ['Imprimí esta hoja al 100% en papel de 150 g.', 'Cortá por la línea continua exterior, con tijera.', 'Doblá hacia adentro todas las líneas punteadas.', 'Pegá las 5 solapas rayadas por dentro, cada una en el borde que le toca.', '¡Ya tenés tu rodaja de sandía!'])
    return 'Sandía', f'Prisma triangular (base {b*sc:.0f} mm, lados {s_*sc:.0f} mm, espesor {d*sc:.0f} mm) · armado en abanico como el ejemplo'

# =============================== FORMA 3: CONO (zanahoria) ===============================
def pieza_zanahoria(c):
    base = border_rgb('zanahoria'); col = rgb(base); img0 = Image.open(os.path.join(ART, 'zanahoria.png')).convert('RGB')
    R = 105.0; rb = 21.0; ang = 2*math.pi*rb/R                       # el cono cierra con su arco = circunferencia de la base
    # cara con borde difuminado para que se funda con el naranja
    size = 512; face = img0.resize((size, size), Image.LANCZOS).convert('RGBA')
    m = Image.new('L', (size, size), 0); ImageDraw.Draw(m).ellipse((size*.04, size*.04, size*.96, size*.96), fill=255)
    face.putalpha(m.filter(ImageFilter.GaussianBlur(size*.07)))
    tmp = os.path.join(ART, '_carita_tmp.png'); face.save(tmp); fimg = ImageReader(tmp)
    ax, ay = 14 + R*math.sin(ang/2), 24                               # ápice arriba (centro del sector)
    n = 50
    arc = [(ax + R*math.sin(-ang/2 + ang*k/n), ay + R*math.cos(-ang/2 + ang*k/n)) for k in range(n + 1)]
    poly_ = [(ax, ay)] + arc
    hatch_tab(c, (ax, ay), arc[-1], (math.cos(ang/2), -math.sin(ang/2)*0 + 0), 8) if False else None
    # solapa pegada al borde derecho (sale hacia afuera)
    e0, e1 = (ax, ay), arc[-1]; vx, vy = e1[0]-e0[0], e1[1]-e0[1]; L = math.hypot(vx, vy); nx, ny = vy/L, -vx/L
    hatch_tab(c, e0, e1, (nx, ny), 9, 4)
    c.setFillColorRGB(*col); c.drawPath(path_of(c, poly_), stroke=0, fill=1)
    c.saveState(); c.clipPath(path_of(c, poly_), stroke=0, fill=0)
    # surcos
    rnd = random.Random(5); c.setStrokeColorRGB(base[0]/255*.82, base[1]/255*.7, base[2]/255*.6); c.setLineWidth(.6)
    for r_, a_, w_ in ((38, -.18, .25), (52, .12, .22), (68, -.1, .3), (80, .2, .2), (92, -.22, .25), (47, .24, .15), (62, -.26, .15), (86, .02, .18)):
        p = c.beginPath()
        for t in range(0, 15):
            th = a_ + (t/14 - .5)*w_; (p.moveTo if t == 0 else p.lineTo)(ax + r_*math.sin(th), ay + r_*math.cos(th))
        c.drawPath(p, stroke=1, fill=0)
    fw = 50; cx, cy = ax, ay + R*.62
    image_in(c, fimg, cx - fw/2, cy - fw/2, fw, fw)
    c.restoreState()
    c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.4); c.drawPath(path_of(c, poly_), stroke=1, fill=0)
    # hojas con base circular de pegado
    gx, gy = 168, 40
    hat_r = 17
    green = (.24, .62, .26); dgreen = (.1, .42, .18)
    for dxs, rot, ln in ((-1, -32, 46), (0, 0, 56), (1, 32, 46)):
        c.saveState(); c.translate(gx, gy + 64); c.rotate(rot*-1 if False else rot)
        pts = [(0, 0), (-9, -ln*.35), (-7, -ln*.75), (0, -ln), (7, -ln*.75), (9, -ln*.35)]
        c.setFillColorRGB(*green); c.setStrokeColorRGB(*dgreen); c.setLineWidth(.4); c.drawPath(path_of(c, pts), stroke=1, fill=1)
        c.setStrokeColorRGB(*dgreen); c.line(0, 0, 0, -ln*.9); c.restoreState()
    # base circular de pegado
    c.saveState(); c.translate(gx, gy + 64); circ = [(hat_r*math.cos(2*math.pi*k/60), hat_r*0.55*math.sin(2*math.pi*k/60) + 5) for k in range(60)]
    c.clipPath(path_of(c, circ), stroke=0, fill=0); c.setFillColorRGB(1, 1, 1); c.rect(-hat_r, -5, 2*hat_r, 22, stroke=0, fill=1)
    c.setStrokeColorRGB(.55, .55, .55); c.setLineWidth(.2)
    for k in range(-30, 30, 2): c.line(k, 18, k + 14, -4)
    c.restoreState(); c.saveState(); c.translate(gx, gy + 64); c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.35); c.drawPath(path_of(c, circ), stroke=1, fill=0); c.restoreState()
    caption(c, gx - 12, gy + 92, 'Hojas', 3.4)
    instructions(c, 196, 22, 90, 'zanahoria', ['Imprimí esta hoja al 100% en papel de 150 g.', 'Cortá el sector naranja por su borde y las hojas por el contorno.', 'Doblá el sector formando un cono con la carita hacia afuera y pegá la solapa rayada.', 'Cortá las hojas, doblá hacia abajo la base ovalada y pegala por dentro, en la boca del cono.', '¡Ya tenés tu zanahoria para la verdulería!'])
    try: os.remove(tmp)
    except OSError: pass
    return 'Zanahoria', f'Cono: altura {R:.0f} mm, boca de {2*rb:.0f} mm'

def build(path):
    c = canvas.Canvas(path, pagesize=(LW*mm, LH*mm)); c.setTitle('Frutas, verduras y comidas de papel — piezas de prueba'); c.setAuthor('Mundo Papel')
    for fn in (pieza_tomate, pieza_sandia_ejemplo, pieza_zanahoria):
        c.saveState(); c.translate(0, LH*mm); c.scale(mm, -mm)
        name, desc = fn(c)
        c.restoreState()
        c.setFont('Helvetica-Bold', 14); c.setFillColorRGB(.1, .1, .1); c.drawString(10*mm, 8*mm, f'{name} de papel')
        c.setFont('Helvetica', 7.5); c.drawString(10*mm, 3.8*mm, desc + ' · Imprimir al 100% en A4 apaisado · Línea continua: cortar · Línea punteada: doblar · Rayado: pegamento')
        c.showPage()
    c.save()

if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'FORMAS-prueba.pdf')
