# Colección Reyes Magos (regalo hasta el 6 de enero): 3 Reyes (cuerpo con las medidas del molde de ejemplo, cabeza cúbica,
# corona 3D, barba y manto para pegar, cofre de regalo), estrella de Belén y camello.
# Usa las piezas de generar_moldes.py / generar_moldes_v3.py. Caras ilustradas con IA en caras3/listas.
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import generar_moldes as G
import generar_moldes_rec_val as R
import generar_moldes_v3 as V
import molde_medidas_ejemplo as M
from generar_moldes import *   # noqa
from reportlab.lib.utils import ImageReader

HERE = os.path.dirname(os.path.abspath(__file__))
FACES3 = os.path.join(HERE, 'caras3', 'listas')
LW, LH = V.LW, V.LH
GOLD = C('E8B84A'); GOLD2 = C('F4D06F'); WHT2 = C('F4F4F4')

def trim(deco_col, belt=True):
    def f(c, r):
        x, y, w, h = r
        rect(c, x + w*.42, y, w*.16, h, deco_col)                 # franja central
        rect(c, x, y, w, h*.045, deco_col)                        # cuello
        if belt: rect(c, x, y + h*.36, w, h*.07, deco_col)        # cinturón a la altura de la cintura
        rect(c, x, y + h*.94, w, h*.06, deco_col)                 # ribete del ruedo
        for i in range(6): ell(c, x + w*.5, y + h*(.1 + i*.14), w*.03, w*.03, WHITE)
    return f

KINGS = [
    dict(slug='melchor', name='Melchor', skin=C('F6C9A0'), hair=C('F1F1F1'), robe=C('2F6FD6'), shoes=C('B8862E'), gem=C('E5484D'), beard=C('F4F4F4'), beard_edge=C('9AA5B5'), box=GOLD, box2=C('E5484D'), box_name='Cofre de oro'),
    dict(slug='gaspar', name='Gaspar', skin=C('D9A06B'), hair=C('6B3E1E'), robe=C('3DAA55'), shoes=C('B8862E'), gem=C('2F6FD6'), beard=C('7A4A2A'), beard_edge=C('4A2A12'), box=C('35C2B0'), box2=C('FFFFFF'), box_name='Cofre de incienso'),
    dict(slug='baltasar', name='Baltasar', skin=C('8A5A3C'), hair=C('1E1A1A'), robe=C('7B4CC2'), shoes=C('B8862E'), gem=C('3DAA55'), beard=C('2A2626'), beard_edge=C('000000'), box=C('8E1B2E'), box2=GOLD, box_name='Cofre de mirra'),
]

def spec_for(k):
    s = R.person(k['skin'], k['hair'], k['robe'], shoes=k['shoes'], torso_deco=trim(GOLD), arm=k['robe'])
    s['arm_tip'] = k['skin']; s['leg_tip'] = k['shoes']
    return s

def beard_piece(c, k):
    w, h = 30, 36
    def fn(ox, oy):
        oy += 7
        tab(c, ox + w*.2, oy, ox + w*.8, oy, 0, -1, 7); fold(c, ox + w*.1, oy, ox + w*.9, oy)
        pts = U(ox, oy, w, h, [(0, 0), (1, 0), (1, .4), (.94, .62), (.8, .78), (.72, .96), (.6, .84), (.5, 1), (.4, .84), (.28, .96), (.2, .78), (.06, .62), (0, .4)])
        poly(c, pts, k['beard']); stroke_poly(c, pts)
        c.setStrokeColorRGB(*k['beard_edge']); c.setLineWidth(.3)
        for fx in (.2, .35, .5, .65, .8):
            p = c.beginPath(); p.moveTo(ox + w*fx, oy + h*.18); p.curveTo(ox + w*(fx - .06), oy + h*.4, ox + w*(fx + .06), oy + h*.6, ox + w*fx, oy + h*.82); c.drawPath(p, stroke=1, fill=0)
    return ('Barba (bajo el mentón)', w + 4, h + 14, fn)

def crown_piece(c, k):
    return ('Corona 3D (alrededor de la cabeza)', 176, 30, lambda ox, oy: crown_tube(c, ox, oy, 42, 8, 3, 8, GOLD, k['gem']))

TUN = V.TH + V.LGH          # túnica = torso + piernas (66,1 mm)

def shoes_piece(c, k):
    def fn(ox, oy):
        M.box_net(c, ox, oy, 12, 9, 6, lambda i, r: rect(c, *r, k['shoes']), td=3)
    return ('Zapatos (x2)', 4*(12+9)//2 + 26, 2*9 + 6 + 8, fn)

def render_king(c, name, k, spec, face_path, accs, hat_list, n, total):
    img = ImageReader(face_path)
    sub = 'Proporciones del cuerpo del molde de ejemplo; túnica = torso + piernas. Imprimir al 100% en A4 apaisado, papel 150–200 g. Línea continua: cortar · punteada: doblar · solapa gris: pegamento.'
    th = TUN
    pieces = list(hat_list)
    for A in accs:
        t, w, h, shape, col, col2, cnt = A[:7]; side = A[7] if len(A) > 7 else 'bottom'
        for j in range(cnt):
            pieces.append((t, max(w, 18) + 4, h + 12, (lambda ox, oy, w=w, h=h, shape=shape, col=col, col2=col2, side=side: flat(c, ox, oy + (7 if side == 'top' else 0), w, h, shape, col, col2, side))))
    occ2 = [(10, 8, 4*V.TW + 8, 2*V.TD + th + 8)]
    placed, left = V.place(pieces, occ2)
    occ1 = [(10, 8, 4*V.HS + 8, 3*V.HS + 8), (212, 8, 4*V.AW + 8, 2*V.AW + V.AH + 8), (212, 76, 4*V.AW + 8, 2*V.AW + V.AH + 8)]
    placed1, left = V.place(left, occ1) if left else ([], [])
    NP = 2 if not left else 3
    c.saveState(); c.translate(0, LH*mm); c.scale(mm, -mm)
    M.box_net(c, 10, 14, V.HS, V.HS, V.HS, M.paint_head(c, spec, img))
    def arm(ox, oy):
        M.box_net(c, ox, oy, V.AW, V.AW, V.AH, lambda kk, r: (rect(c, *r, spec['arm']), rect(c, r[0], r[1] + r[3]*.7, r[2], r[3]*.3, spec['arm_tip']) if kk not in ('top', 'bottom') else None), td=4)
    arm(212, 16); arm(212, 84)
    caption(c, 10, 11, 'Cabeza', 3.2, True); caption(c, 212, 13, 'Brazo (x2)', 3.2, True)
    for (t_, w_, h_, fn_), x_, y_ in placed1:
        fn_(x_, y_); caption(c, x_, y_ - 3, t_, 3.0, True)
    c.restoreState()
    V.title(c, f'{name} · hoja 1 de {NP} · cabeza y brazos' + (' y accesorios' if placed1 else ''), sub); c.setFont('Helvetica-Bold', 8); c.drawRightString(287*mm, 8*mm, f'{n:02d} / {total}')
    c.showPage()
    c.saveState(); c.translate(0, LH*mm); c.scale(mm, -mm)
    def tpaint(kk, r):
        rect(c, *r, spec['torso'])
        if kk == 2 and spec.get('torso_front'): spec['torso_front'](c, r)
        if kk == 0: rect(c, r[0] + r[2]*.42, r[1], r[2]*.16, r[3], GOLD)
        if kk in (0, 1, 2, 3): rect(c, r[0], r[1] + r[3]*.94, r[2], r[3]*.06, GOLD)
    M.box_net(c, 10, 14, V.TW, V.TD, th, tpaint)
    caption(c, 10, 11, 'Túnica (torso + piernas)', 3.2, True)
    for (t_, w_, h_, fn_), x_, y_ in placed:
        fn_(x_, y_); caption(c, x_, y_ - 3, t_, 3.0, True)
    c.restoreState()
    V.title(c, f'{name} · hoja 2 de {NP} · túnica y accesorios' if not left else f'{name} · hoja 2 de {NP} · túnica', sub); c.setFont('Helvetica-Bold', 8); c.drawRightString(287*mm, 8*mm, f'{n:02d} / {total}')
    c.showPage()
    if left:
        c.saveState(); c.translate(0, LH*mm); c.scale(mm, -mm)
        pack_pieces(c, left, x0=14, y0=24, xmax=283, ymax=195)
        c.restoreState(); V.title(c, f'{name} · hoja 3 de 3 · accesorios', 'Pegá cada pieza por su solapa gris (línea punteada = doblez).')
        c.setFont('Helvetica-Bold', 8); c.drawRightString(287*mm, 8*mm, f'{n:02d} / {total}'); c.showPage()
    return NP

def build_king(c, k, n, total):
    spec = spec_for(k)
    spec['cover'] = (k['hair'], 'hair')
    accs = [('Manto', 32, 52, 'cape', k['robe'], GOLD, 1, 'top')]
    hats = [crown_piece(c, k), beard_piece(c, k), shoes_piece(c, k)]
    return render_king(c, k['name'] + ' · Rey Mago', k, spec, os.path.join(FACES3, k['slug'] + '.png'), accs, hats, n, total)

# ---------- cofres (hoja aparte, grandes) ----------
def big_chest(c, k, ox, oy):
    w, d, h = 34, 22, 20
    def paint(i, r):
        x, y, w_, h_ = r
        rect(c, *r, k['box'])
        if i in (0, 1, 2, 3):
            rect(c, x, y, w_, h_*.4, GOLD2 if k['box'] != GOLD else C('F7DA85'))               # tapa
            rect(c, x + w_*.44, y, w_*.12, h_, k['box2'])                                      # cinta
            rect(c, x, y + h_*.4 - .5, w_, 1.0, k['box2'])
            if i == 2:
                rect(c, x + w_*.22, y + h_*.5, w_*.56, h_*.34, C('FFF6DA')); caption(c, x + w_*.27, y + h_*.74, k['box_name'].replace('Cofre de ', '').upper(), 3.6, True)
            ell(c, x + w_*.5, y + h_*.4, 1.8, 1.8, k['box2'], BLACK)
        elif i == 'top':
            rect(c, x + w_*.44, y, w_*.12, h_, k['box2']); rect(c, x, y + h_*.44, w_, h_*.12, k['box2'])
            ell(c, x + w_*.5, y + h_*.5, 3.4, 3.4, k['gem'], BLACK)
    M.box_net(c, ox, oy, w, d, h, paint, td=7)

def build_chests(c, n, total):
    c.saveState(); c.translate(0, LH*mm); c.scale(mm, -mm)
    pos = [(14, 16), (150, 16), (82, 106)]
    for k, (x, y) in zip(KINGS, pos):
        big_chest(c, k, x, y); caption(c, x, y - 3, k['box_name'] + ' (se arma como una caja)', 3.0, True)
    c.restoreState()
    V.title(c, 'Cofres de regalo · hoja única', 'Un cofre para cada Rey Mago: oro, incienso y mirra. Se arman como una caja y se ponen en sus manos. Imprimir al 100% en A4 apaisado.')
    c.setFont('Helvetica-Bold', 8); c.drawRightString(287*mm, 8*mm, f'{n:02d} / {total}'); c.showPage()

# ---------- estrella de Belén ----------
def star_pts(cx, cy, R1, R2, n=8, rot=-math.pi/2):
    return [(cx + (R1 if i % 2 == 0 else R2)*math.cos(rot + i*math.pi/n), cy + (R1 if i % 2 == 0 else R2)*math.sin(rot + i*math.pi/n)) for i in range(2*n)]

def star_piece(c):
    W, H = 70, 50
    def fn(ox, oy):
        # cola dorada (curva) + estrella de 8 puntas; solapa abajo para pegar al pedestal
        tail = [(ox + 24, oy + 22), (ox + W, oy + 6), (ox + W - 4, oy + 20), (ox + 26, oy + 30)]
        poly(c, tail, GOLD2); stroke_poly(c, tail)
        st = star_pts(ox + 20, oy + 25, 20, 8.5); poly(c, st, GOLD); stroke_poly(c, st)
        st2 = star_pts(ox + 20, oy + 25, 10, 5, 4); poly(c, st2, GOLD2)
        tab(c, ox + 14, oy + 45, ox + 26, oy + 45, 0, 1, 8); fold(c, ox + 10, oy + 45, ox + 30, oy + 45)
    return ('Estrella (x2)', W + 6, H + 12, fn)

def pedestal_piece(c):
    def fn(ox, oy):
        def paint(i, r):
            rect(c, *r, C('D9BC7A'))
            if i == 'top': rect(c, r[0] + r[2]*.4, r[1] + r[3]*.4, r[2]*.2, r[3]*.2, C('A57B35'))
        M.box_net(c, ox, oy, 20, 20, 14, paint, td=5)
    return ('Base de la estrella', 4*20 + 10, 2*20 + 14 + 10, fn)

def build_star(c, n, total):
    pieces = [star_piece(c), star_piece(c), pedestal_piece(c)]
    c.saveState(); c.translate(0, LH*mm); c.scale(mm, -mm)
    V.pack_pieces(c, pieces, x0=14, y0=24, xmax=283, ymax=195) if hasattr(V, 'pack_pieces') else pack_pieces(c, pieces, x0=14, y0=24, xmax=283, ymax=195)
    c.restoreState()
    V.title(c, 'Estrella de Belén · hoja única', 'Pegá las dos estrellas espalda con espalda; la solapa de abajo se pega sobre la base. Imprimir al 100% en A4 apaisado, papel 150–200 g.')
    c.setFont('Helvetica-Bold', 8); c.drawRightString(287*mm, 8*mm, f'{n:02d} / {total}')
    c.showPage()

# ---------- camello ----------
CAM = C('C98B4E'); CAM2 = C('E3B67C'); CAM3 = C('8E5A2E')
def camel_face(c, r):
    x, y, w, h = r
    for s in (-1, 1):
        ell(c, x + w*(.5 + s*.25), y + h*.38, w*.09, w*.11, BLACK); ell(c, x + w*(.5 + s*.25) + w*.02, y + h*.34, w*.03, w*.035, WHITE)
    ell(c, x + w/2, y + h*.74, w*.3, h*.2, CAM2)
    for s in (-1, 1): ell(c, x + w*(.5 + s*.1), y + h*.72, w*.035, w*.05, CAM3)
    arc_smile(c, x + w/2, y + h*.84, w*.12, CAM3, .5)

PROF = [(0, 8), (8, 5.5), (20, 2.2), (33, 0), (42, 1), (44, 4), (44, 22), (32, 24), (16, 22.5), (5, 20.5), (0, 17), (-1.2, 12.5)]
TOPP = [(0, 8), (8, 5.5), (20, 2.2), (33, 0), (42, 1), (44, 4)]
BOTP = [(0, 17), (5, 20.5), (16, 22.5), (32, 24), (44, 22)]
HT = 16     # grosor de la cabeza

def seglen(pts): return [math.hypot(b[0]-a[0], b[1]-a[1]) for a, b in zip(pts, pts[1:])]

def camel_profile(c, ox, oy, mirror=False):
    X = (lambda x: 44 - x) if mirror else (lambda x: x)
    P = lambda pts: [(ox + X(x), oy + y) for x, y in pts]
    pts = P(PROF)
    # solapas (arriba, abajo y atrás)
    sgn = -1 if mirror else 1
    for a, b in zip(P(TOPP), P(TOPP)[1:]):
        tab(c, a[0], a[1], b[0], b[1], 0, -1, 4)
    for a, b in zip(P(BOTP), P(BOTP)[1:]):
        tab(c, a[0], a[1], b[0], b[1], 0, 1, 4)
    tab(c, ox + X(44), oy + 4, ox + X(44), oy + 22, -sgn*-1 if False else (1 if not mirror else -1), 0, 5)
    poly(c, pts, CAM); stroke_poly(c, pts, .5)
    c.saveState(); p = c.beginPath(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close(); c.clipPath(p, stroke=0, fill=0)
    poly(c, P([(-2, 4), (12, 3), (13, 26), (-2, 26)]), CAM2)                    # hocico claro
    poly(c, P([(8, 19.5), (44, 19.5), (44, 26), (8, 26)]), CAM3)                  # mandíbula más oscura
    c.restoreState()
    # ojo, párpado y pestañas
    ex, ey = ox + X(31), oy + 9.2
    ell(c, ex, ey, 2.6, 2.4, (0.14, 0.1, 0.08)); ell(c, ex + (.8 if not mirror else -.8), ey - .8, .8, .8, WHITE)
    c.setStrokeColorRGB(.14, .1, .08); c.setLineWidth(.6)
    p = c.beginPath(); p.moveTo(ex - 3.4, ey - .6); p.curveTo(ex - 2, ey - 3.6, ex + 2, ey - 3.6, ex + 3.4, ey - .6); c.drawPath(p, stroke=1, fill=0)
    for k in (-2, 0, 2): line(c, ex + k, ey - 2.6, ex + k*1.4, ey - 4.2, (0.14, 0.1, 0.08), .35)
    # fosa nasal y boca (con el labio partido)
    ell(c, ox + X(2.6), oy + 10.2, 1.0, 1.6, (0.43, 0.24, 0.12))
    c.setStrokeColorRGB(.3, .17, .09); c.setLineWidth(.5)
    p = c.beginPath(); p.moveTo(ox + X(0), oy + 15.4); p.curveTo(ox + X(4), oy + 17.2, ox + X(8), oy + 16.4, ox + X(11), oy + 15.2); c.drawPath(p, stroke=1, fill=0)
    # pliegue del cuello
    outline_pts = pts
    return 60, 36

def camel_strip(c, ox, oy, path, col, label_marks=True):
    ls = seglen(path); L = sum(ls)
    tab(c, ox, oy, ox + L, oy, 0, -1, 4); tab(c, ox, oy + HT, ox + L, oy + HT, 0, 1, 4)
    rect(c, ox, oy, L, HT, col); outline(c, (ox, oy, L, HT))
    x = ox
    for l in ls[:-1]:
        x += l; fold(c, x, oy, x, oy + HT)
    return L + 2, HT + 8

def camel_front(c, ox, oy):
    w, h = HT, 9.6
    tab(c, ox, oy, ox + w, oy, 0, -1, 4); tab(c, ox, oy, ox, oy + h, -1, 0, 4); tab(c, ox + w, oy, ox + w, oy + h, 1, 0, 4)
    rect(c, ox, oy, w, h, CAM2); outline(c, (ox, oy, w, h))
    line(c, ox + w/2, oy + h*.35, ox + w/2, oy + h, (.3, .17, .09), .5)            # labio partido
    for s in (-1, 1): ell(c, ox + w/2 + s*3.6, oy + 3.2, 1.2, 1.9, (0.43, 0.24, 0.12))
    return w + 8, h + 8

KS = 1.25
def scaled(c, ox, oy, fn, *a, **kw):
    c.saveState(); c.translate(ox, oy); c.scale(KS, KS); r = fn(c, 0, 0, *a, **kw); c.restoreState(); return r

def build_camel_head(c):
    """se llama dentro del marco en mm con origen arriba a la izquierda (A4 vertical)"""
    scaled(c, 12, 26, camel_profile); caption(c, 12, 21, 'Perfil izquierdo', 3.2, True)
    scaled(c, 84, 26, camel_profile, True); caption(c, 84, 21, 'Perfil derecho', 3.2, True)
    flat(c, 158, 26, 11, 15, 'ear', CAM, CAM2); flat(c, 178, 26, 11, 15, 'ear', CAM, CAM2); caption(c, 158, 21, 'Orejas (x2)', 3.2, True)
    scaled(c, 12, 74, camel_strip, TOPP, CAM); caption(c, 12, 68, 'Tira superior (frente y hocico)', 3.2, True)
    scaled(c, 84, 74, camel_strip, BOTP, CAM2); caption(c, 84, 68, 'Tira inferior (mandíbula)', 3.2, True)
    scaled(c, 156, 74, camel_front); caption(c, 156, 68, 'Frente del hocico', 3.2, True)
    tube(c, 152, 100, 11, 30, lambda i, r: rect(c, *r, CAM), td=4); caption(c, 152, 95, 'Cuello (tubo): pegar atrás de la cabeza', 3.0, True)

def build_camel(c, n, total):
    """Camello sobre la construcción de la base del usuario (cabeza, cuello, cuerpo con 4 patas, cola, orejas); arte propio.
    Hoja 1 (vertical): plantilla editada. Hoja 2: jorobas."""
    c.setPageSize((PW*mm, PH*mm))
    c.drawImage(os.path.join(HERE, 'camello', 'camello_base_editada.png'), 0, 0, PW*mm, PH*mm)
    c.saveState(); c.translate(0, PH*mm); c.scale(mm, -mm); build_camel_head(c); c.restoreState()
    c.setFillColorRGB(.1, .1, .1); c.setFont('Helvetica-Bold', 13); c.drawString(150*mm, (PH - 142)*mm, 'Camello · hoja 1 de 2')
    c.setFont('Helvetica', 7.2)
    for i, t in enumerate(['Cabeza (perfiles, tiras y frente del hocico),', 'cuello, orejas, cuerpo y cola. En el cuerpo', 'seguí los números de las solapas. Las jorobas', '(hoja 2) van en los cuadros J1 y J2 del lomo.', 'Línea continua: cortar · punteada: doblar', 'Solapa blanca: pegamento.']):
        c.drawString(150*mm, (PH - 148 - i*4.2)*mm, t)
    c.setFont('Helvetica-Bold', 8); c.drawRightString(200*mm, 10*mm, f'{n:02d} / {total}')
    c.showPage()
    c.setPageSize((LW*mm, LH*mm))
    c.saveState(); c.translate(0, LH*mm); c.scale(mm, -mm)
    def hump(ox, oy):
        M.box_net(c, ox, oy, 16, 15, 11, lambda k, r: (rect(c, *r, CAM), rect(c, r[0], r[1] + r[3]*.8, r[2], r[3]*.2, CAM3) if k not in ('top', 'bottom') else None), td=4)
    pcs = [('Joroba J1', 4*16 + 10, 2*15 + 11 + 12, hump), ('Joroba J2', 4*16 + 10, 2*15 + 11 + 12, hump)]
    pack_pieces(c, pcs, x0=14, y0=24, xmax=283, ymax=195)
    c.restoreState()
    V.title(c, 'Camello · hoja 2 de 2 · jorobas', 'Se arman como cajitas y se pegan en los cuadros J1 y J2 del lomo, sobre la base del camello. Imprimir al 100% en A4.')
    c.setFont('Helvetica-Bold', 8); c.drawRightString(287*mm, 8*mm, f'{n:02d} / {total}')
    c.showPage()

def cover(c):
    c.setFont('Helvetica-Bold', 24); c.drawString(20*mm, (LH - 28)*mm, 'Colección Reyes Magos · moldes de papel')
    c.setFont('Helvetica', 11)
    lines = ['Colección Mundo Papel · diseños originales (caras ilustradas con IA).',
             'Incluye: Melchor, Gaspar y Baltasar (cabeza cúbica, cuerpo con las proporciones del molde de ejemplo), corona 3D, barba para pegar,',
             'manto, zapatos, 3 cofres de regalo grandes en hoja aparte, estrella de Belén con su base y camello.',
             '',
             'Cada Rey Mago: 2 o 3 hojas A4 apaisadas · 1) cabeza y brazos · 2) túnica (torso y piernas en una sola pieza) y accesorios · 3) si algo no entra, accesorios.',
             'Imprimir al 100% (sin ajustar a la página), en papel de 150 a 200 g.',
             'Cortá por la línea negra, doblá por las punteadas y pegá las solapas grises.',
             'Armado: cuerpo → cabeza → barba bajo el mentón → corona alrededor de la cabeza → manto en la espalda → cofre en las manos (hoja aparte).']
    for i, l in enumerate(lines): c.drawString(20*mm, (LH - 42 - i*7)*mm, l)
    c.setFont('Helvetica-Bold', 11)
    for i, t in enumerate(['01  Melchor', '02  Gaspar', '03  Baltasar', '04  Cofres de regalo (hoja aparte)', '05  Estrella de Belén', '06  Camello']): c.drawString(22*mm, (LH - 110 - i*7)*mm, t)
    c.showPage()

def build(path):
    c = canvas.Canvas(path, pagesize=(LW*mm, LH*mm)); c.setTitle('Colección Reyes Magos — moldes de papel'); c.setAuthor('Mundo Papel')
    cover(c)
    for i, k in enumerate(KINGS, 1): build_king(c, k, i, 6)
    build_chests(c, 4, 6); build_star(c, 5, 6); build_camel(c, 6, 6)
    c.save()

if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'MOLDES-REYES-MAGOS.pdf')
