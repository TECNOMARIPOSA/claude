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
        rect(c, x, y, w, h*.07, deco_col)                         # cuello
        if belt: rect(c, x, y + h*.6, w, h*.1, deco_col)          # cinturón
        for i in range(5): ell(c, x + w*.5, y + h*(.12 + i*.15), w*.035, w*.035, WHITE)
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
    return ('Barba (se pega bajo el mentón)', w + 4, h + 14, fn)

def chest_piece(c, k):
    side = 16; hh = 12
    def fn(ox, oy):
        def paint(i, r):
            x, y, w_, h_ = r
            rect(c, *r, k['box'])
            if i in (0, 1, 2, 3):
                rect(c, x, y, w_, h_*.35, GOLD2 if k['box'] != GOLD else C('F7DA85'))
                rect(c, x + w_*.42, y, w_*.16, h_, k['box2'])
                ell(c, x + w_*.5, y + h_*.5, 1.4, 1.4, k['box2'])
            else:
                rect(c, x + w_*.4, y, w_*.2, h_, k['box2']); rect(c, x, y + h_*.4, w_, h_*.2, k['box2'])
                ell(c, x + w_*.5, y + h_*.5, 2.4, 2.4, GOLD2, BLACK)
        M.box_net(c, ox, oy, side, side, hh, paint, td=4)
    return (k['box_name'] + ' (se arma)', 4*16 + 10, 2*16 + 12 + 10, fn)

def crown_piece(c, k):
    return ('Corona 3D (se pega alrededor de la cabeza)', 176, 30, lambda ox, oy: crown_tube(c, ox, oy, 42, 8, 3, 8, GOLD, k['gem']))

def build_king(c, k, n, total):
    spec = spec_for(k)
    spec['cover'] = (k['hair'], 'hair')
    face = ImageReader(os.path.join(FACES3, k['slug'] + '.png'))
    # faces: V.render espera una ruta; usa ImageReader(path)
    accs = [('Manto', 32, 40, 'cape', k['robe'], GOLD, 1, 'top')]
    hats = [crown_piece(c, k), beard_piece(c, k), chest_piece(c, k)]
    return V.render(c, k['name'] + ' · Rey Mago', k['slug'], spec, os.path.join(FACES3, k['slug'] + '.png'), accs, hats, False, n, total)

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

def build_camel(c, n, total):
    BW, BD, BH = 44, 20, 22
    # hoja A: cuerpo + cuello + cabeza
    c.saveState(); c.translate(0, LH*mm); c.scale(mm, -mm)
    def body(k, r):
        rect(c, *r, CAM2 if k == 'bottom' else CAM)
        if k in (1, 3): rect(c, r[0] + r[2]*.15, r[1] + r[3]*.45, r[2]*.7, r[3]*.1, CAM2)
        if k in (0, 2):                                     # manta decorativa
            rect(c, r[0] + r[2]*.1, r[1] + r[3]*.15, r[2]*.8, r[3]*.55, C('E5484D')); rect(c, r[0] + r[2]*.1, r[1] + r[3]*.55, r[2]*.8, r[3]*.1, GOLD)
    M.box_net(c, 10, 14, BW, BD, BH, body)
    caption(c, 10, 11, 'Cuerpo', 3.2, True)
    def neck(k, r): rect(c, *r, CAM2 if k in ('top', 'bottom') else CAM)
    M.box_net(c, 150, 14, 10, 10, 26, neck, td=4); caption(c, 150, 11, 'Cuello', 3.2, True)
    def headp(k, r):
        rect(c, *r, CAM)
        if k == 2: camel_face(c, r)
        if k in ('top', 'bottom'): rect(c, *r, CAM2 if k == 'bottom' else CAM)
    M.box_net(c, 150, 78, 16, 14, 15, headp, td=4); caption(c, 150, 75, 'Cabeza (la cara va al frente)', 3.2, True)
    c.restoreState()
    V.title(c, 'Camello · hoja 1 de 2 · cuerpo, cuello y cabeza', 'Pegá el cuello sobre el cuerpo, adelante, y la cabeza arriba del cuello. Imprimir al 100% en A4 apaisado.')
    c.setFont('Helvetica-Bold', 8); c.drawRightString(287*mm, 8*mm, f'{n:02d} / {total}')
    c.showPage()
    # hoja B: patas x4, jorobas x2, cola, orejas
    c.saveState(); c.translate(0, LH*mm); c.scale(mm, -mm)
    def leg(ox, oy):
        M.box_net(c, ox, oy, 9, 9, 22, lambda k, r: (rect(c, *r, CAM), rect(c, r[0], r[1] + r[3]*.82, r[2], r[3]*.18, CAM3) if k not in ('top', 'bottom') else None), td=4)
    pcs = []
    for i in range(4): pcs.append((f'Pata ({i+1}/4)', 4*9 + 8, 2*9 + 22 + 8, lambda ox, oy: leg(ox, oy)))
    for i in range(2):
        pcs.append((f'Joroba ({i+1}/2)', 4*14 + 8, 2*12 + 10 + 8, lambda ox, oy: M.box_net(c, ox, oy, 14, 12, 10, lambda k, r: rect(c, *r, CAM), td=4)))
    pcs.append(('Cola', 14, 36, lambda ox, oy: flat(c, ox, oy, 10, 30, 'tail', CAM, CAM3)))
    pcs.append(('Orejas (x2)', 14, 12, lambda ox, oy: flat(c, ox, oy, 8, 10, 'ear', CAM, CAM2)))
    pcs.append(('Orejas (x2)', 14, 12, lambda ox, oy: flat(c, ox, oy, 8, 10, 'ear', CAM, CAM2)))
    pack_pieces(c, [(t, w, h, f) for t, w, h, f in pcs], x0=14, y0=24, xmax=283, ymax=195)
    c.restoreState()
    V.title(c, 'Camello · hoja 2 de 2 · patas, jorobas, cola y orejas', 'Las patas se pegan debajo del cuerpo (una en cada esquina); las jorobas, arriba.')
    c.setFont('Helvetica-Bold', 8); c.drawRightString(287*mm, 8*mm, f'{n:02d} / {total}')
    c.showPage()

def cover(c):
    c.setFont('Helvetica-Bold', 24); c.drawString(20*mm, (LH - 28)*mm, 'Colección Reyes Magos · moldes de papel')
    c.setFont('Helvetica', 11)
    lines = ['Colección Mundo Papel · diseños originales (caras ilustradas con IA).',
             'Incluye: Melchor, Gaspar y Baltasar (cabeza cúbica, cuerpo con las proporciones del molde de ejemplo), corona 3D, barba para pegar,',
             'manto, cofre de regalo, estrella de Belén con su base y camello.',
             '',
             'Cada Rey Mago: 2 o 3 hojas A4 apaisadas · 1) cabeza y brazos · 2) torso, piernas y accesorios · 3) si algo no entra, accesorios.',
             'Imprimir al 100% (sin ajustar a la página), en papel de 150 a 200 g.',
             'Cortá por la línea negra, doblá por las punteadas y pegá las solapas grises.',
             'Armado: cuerpo → cabeza → barba bajo el mentón → corona alrededor de la cabeza → manto en la espalda → cofre en las manos.']
    for i, l in enumerate(lines): c.drawString(20*mm, (LH - 42 - i*7)*mm, l)
    c.setFont('Helvetica-Bold', 11)
    for i, t in enumerate(['01  Melchor', '02  Gaspar', '03  Baltasar', '04  Estrella de Belén', '05  Camello']): c.drawString(22*mm, (LH - 110 - i*7)*mm, t)
    c.showPage()

def build(path):
    c = canvas.Canvas(path, pagesize=(LW*mm, LH*mm)); c.setTitle('Colección Reyes Magos — moldes de papel'); c.setAuthor('Mundo Papel')
    cover(c)
    for i, k in enumerate(KINGS, 1): build_king(c, k, i, 5)
    build_star(c, 4, 5); build_camel(c, 5, 5)
    c.save()

if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'MOLDES-REYES-MAGOS.pdf')
