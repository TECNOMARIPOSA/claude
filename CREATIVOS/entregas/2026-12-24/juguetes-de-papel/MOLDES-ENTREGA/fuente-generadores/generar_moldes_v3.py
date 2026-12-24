# v3: cuerpo con las proporciones medidas del molde de ejemplo; la cabeza se mantiene cúbica.
#   torso 32.8 x 32.8 x 41.7 · brazo 12.2 x 12.2 x 23.4 (x2) · pierna 17.5 x 12.2 x 24.4 (x2) · cabeza cubo 42
# Armado en tiras de 4 caras con tapas arriba y abajo, como el ejemplo.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import generar_moldes as G
import generar_moldes_rec_val as R
import molde_medidas_ejemplo as M
from generar_moldes import *   # noqa
from reportlab.lib.utils import ImageReader

LW, LH = 297, 210
HS = 42                      # cabeza cúbica
TW, TD, TH = 32.8, 32.8, 41.7
AW, AH = 12.2, 23.4
LGW, LGD, LGH = 17.5, 12.2, 24.4

def title(c, text, sub=None):
    c.setFillColorRGB(.1, .1, .1); c.setFont('Helvetica-Bold', 14); c.drawString(10*mm, 8*mm, text)
    if sub: c.setFont('Helvetica', 7.5); c.drawString(10*mm, 3.8*mm, sub)

def hits(r1, r2, m=3):
    return not (r1[0] + r1[2] + m <= r2[0] or r2[0] + r2[2] + m <= r1[0] or r1[1] + r1[3] + m <= r2[1] or r2[1] + r2[3] + m <= r1[1])

def place(pieces, occupied, xmax=288, ymax=196, ymin=20, step=2):
    """ubica cada pieza en el primer hueco libre; devuelve (colocadas[(pieza,x,y)], sobrantes)"""
    placed, left = [], []
    occ = list(occupied)
    for p in sorted(pieces, key=lambda p: -(p[1] * p[2])):
        title_, w, h, fn = p
        ok = None
        y = ymin
        while y + h <= ymax and not ok:
            x = 10
            while x + w <= xmax:
                r = (x, y - 6, w, h + 6)
                if not any(hits(r, o) for o in occ): ok = (x, y); break
                x += step
            y += step
        if ok: placed.append((p, ok[0], ok[1])); occ.append((ok[0], ok[1] - 6, w, h + 6))
        else: left.append(p)
    return placed, left

def render(c, name, slug, spec, face_path, accs, hat_list, long, n, total):
    img = ImageReader(face_path)
    sub = 'Proporciones del cuerpo tomadas del molde de ejemplo. Imprimir al 100% en A4 apaisado, papel 150–200 g. Línea continua: cortar · punteada: doblar · solapa gris: pegamento.'
    th = TH*2 if long else TH
    pieces = list(hat_list)
    for A in accs:
        t, w, h, shape, col, col2, cnt = A[:7]; side = A[7] if len(A) > 7 else 'bottom'
        for k in range(cnt):
            pieces.append((t + (f' ({k+1}/{cnt})' if cnt > 1 else ''), max(w, 18) + 4, h + 12, (lambda ox, oy, w=w, h=h, shape=shape, col=col, col2=col2, side=side: flat(c, ox, oy + (7 if side == 'top' else 0), w, h, shape, col, col2, side))))
    # lo ocupado en la hoja 2: torso y dos piernas
    occ2 = [(10, 8, 4*TW + 8, 2*TD + th + 8), (180, 8, 4*LGW + 2*LGD + 8, 2*LGD + LGH + 8), (180, 76, 4*LGW + 2*LGD + 8, 2*LGD + LGH + 8)]
    placed, left = place(pieces, occ2)
    occ1 = [(10, 8, 4*HS + 8, 3*HS + 8), (212, 8, 4*AW + 8, 2*AW + AH + 8), (212, 76, 4*AW + 8, 2*AW + AH + 8)]
    placed1, left = place(left, occ1) if left else ([], [])
    NP = 2 if not left else 3
    # ---- hoja 1: cabeza + brazos
    c.saveState(); c.translate(0, LH*mm); c.scale(mm, -mm)
    M.box_net(c, 10, 14, HS, HS, HS, M.paint_head(c, spec, img))
    def arm(ox, oy):
        M.box_net(c, ox, oy, AW, AW, AH, lambda k, r: (rect(c, *r, spec['arm']), rect(c, r[0], r[1] + r[3]*.7, r[2], r[3]*.3, spec['arm_tip']) if k not in ('top', 'bottom') else None), td=4)
    arm(212, 16); arm(212, 84)
    caption(c, 10, 11, 'Cabeza', 3.2, True); caption(c, 212, 13, 'Brazo (x2)', 3.2, True)
    for (t_, w_, h_, fn_), x_, y_ in placed1:
        fn_(x_, y_); caption(c, x_, y_ - 3, t_, 3.0, True)
    c.restoreState()
    title(c, f'{name} · hoja 1 de {NP} · cabeza y brazos' + (' y accesorios' if placed1 else ''), sub); c.setFont('Helvetica-Bold', 8); c.drawRightString(287*mm, 8*mm, f'{n:02d} / {total}')
    c.showPage()
    # ---- hoja 2: torso + piernas (+ accesorios que entran)
    c.saveState(); c.translate(0, LH*mm); c.scale(mm, -mm)
    def tpaint(k, r):
        col = spec.get('torso_back', spec['torso']) if k == 0 else spec['torso']
        rect(c, *r, col)
        if k == 2 and spec.get('torso_front'): spec['torso_front'](c, r)
        if k == 0 and spec.get('torso_back_fn'): spec['torso_back_fn'](c, r)
        if k in (1, 3) and spec.get('torso_side'): spec['torso_side'](c, r)
        if k == 'bottom': rect(c, *r, spec.get('legs', spec['torso']))
    M.box_net(c, 10, 14, TW, TD, th, tpaint)
    def leg(ox, oy):
        M.box_net(c, ox, oy, LGW, LGD, LGH, lambda k, r: (rect(c, *r, spec['leg']), rect(c, r[0], r[1] + r[3]*.72, r[2], r[3]*.28, spec['leg_tip']) if k not in ('top', 'bottom') else None), td=5)
    leg(180, 16); leg(180, 84)
    caption(c, 10, 11, 'Torso' + (' largo (doble)' if long else ''), 3.2, True); caption(c, 180, 13, 'Pierna (x2)', 3.2, True)
    for (t_, w_, h_, fn_), x_, y_ in placed:
        fn_(x_, y_); caption(c, x_, y_ - 3, t_, 3.0, True)
    c.restoreState()
    ttl = 'torso, piernas y accesorios' if placed and not left else 'torso, piernas' + (' y algunos accesorios' if placed else '')
    title(c, f'{name} · hoja 2 de {NP} · {ttl}', sub); c.setFont('Helvetica-Bold', 8); c.drawRightString(287*mm, 8*mm, f'{n:02d} / {total}')
    c.showPage()
    # ---- hoja 3 solo si algo no entró
    if left:
        c.saveState(); c.translate(0, LH*mm); c.scale(mm, -mm)
        pack_pieces(c, left, x0=14, y0=24, xmax=283, ymax=195)
        c.restoreState()
        title(c, f'{name} · hoja 3 de 3 · accesorios y sombrero', 'Pegá cada pieza por su solapa gris (línea punteada = doblez).')
        c.setFont('Helvetica-Bold', 8); c.drawRightString(287*mm, 8*mm, f'{n:02d} / {total}')
        c.showPage()
    return NP

def cover(c, titulo, names):
    c.setFont('Helvetica-Bold', 22); c.drawString(20*mm, (LH - 28)*mm, titulo)
    c.setFont('Helvetica', 11)
    for i, l in enumerate(['Colección Mundo Papel · diseños originales (caras ilustradas con IA).',
                           'Cada personaje: 2 o 3 hojas A4 apaisadas · 1) cabeza y brazos · 2) torso, piernas y accesorios · 3) sombrero y accesorios que no entran en la hoja 2.',
                           'Imprimir al 100% (sin ajustar a la página), en papel de 150 a 200 g.',
                           'Cortá por la línea negra, doblá por las punteadas y pegá las solapas grises. Cabeza cúbica, cuerpo con las proporciones del molde de ejemplo.']):
        c.drawString(20*mm, (LH - 40 - i*6.5)*mm, l)
    c.setFont('Helvetica', 9)
    per = 13
    for i, nme in enumerate(names):
        col, row = i // per, i % per
        c.drawString((22 + col*66)*mm, (LH - 74 - row*6.2)*mm, f'{i+1:02d}  {nme}')
    c.showPage()

def build_cat02(path):
    c = canvas.Canvas(path, pagesize=(LW*mm, LH*mm)); c.setTitle('Moldes de papel — CAT_02 (24 personajes)'); c.setAuthor('Mundo Papel')
    cover(c, 'Moldes de papel · 24 personajes (CAT_02)', [n for n, _, _ in G.CH])
    for i, (name, slug, sp) in enumerate(G.CH, 1):
        spec = Spec(sp)
        for k in ('front', 'front_pre', 'side_fn', 'back_fn'): spec.pop(k, None)
        if slug not in G.SKIN_CHARS: spec['head'] = G.border_color(slug)
        if slug in ('pirata', 'vaquero', 'explorador', 'mago'):
            spec['cover'] = ({'pirata': C('5A3418'), 'vaquero': C('5A3418'), 'explorador': C('5A3418'), 'mago': WHITE}[slug], 'hair')
        if slug == 'castillo': spec.pop('cover', None)
        render(c, name, slug, spec, os.path.join(G.FACES, slug + '.png'), G.acc_for(slug, spec), G.hat_pieces(c, slug, spec), slug == 'cohete', i, len(G.CH))
    c.save()

def build_recval(path):
    c = canvas.Canvas(path, pagesize=(LW*mm, LH*mm)); c.setTitle('Moldes de papel — REC_02, REC_04 y VAL_01 (39 personajes)'); c.setAuthor('Mundo Papel')
    cover(c, 'Moldes de papel · 39 personajes (REC_02, REC_04, VAL_01)', [e['name'] for e in R.E])
    for i, ent in enumerate(R.E, 1):
        spec = R.make_spec(ent)
        render(c, ent['name'], ent['slug'], spec, os.path.join(R.FACES2, ent['slug'] + '.png'), ent['accs'], R.hats_for(c, ent, spec), ent['long'], i, len(R.E))
    c.save()

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    build_cat02(os.path.join(out, 'MOLDES-CAT02.pdf')); build_recval(os.path.join(out, 'MOLDES-REC-VAL.pdf'))
