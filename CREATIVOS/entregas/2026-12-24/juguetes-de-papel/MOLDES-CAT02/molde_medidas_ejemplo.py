# Molde del León con las PROPORCIONES medidas del molde de ejemplo (no copia su arte ni su personaje).
# Medidas del ejemplo (a 100 dpi, convertidas a mm):
#   cabeza: 50.8 x 50.8 x 35.6   (ancho x fondo x alto)  -> cabeza ancha y baja
#   torso : 32.8 x 32.8 x 41.7
#   brazo : 12.2 x 12.2 x 23.4   (x2)
#   pierna: 17.5 x 12.2 x 24.4   (x2)
# Armado: tira de 4 caras con tapa arriba y abajo pegadas a la 3.ª cara; solapas en las otras 3 caras.
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import generar_moldes as G
from generar_moldes import *   # noqa
from PIL import Image
from reportlab.lib.utils import ImageReader

LW, LH = 297, 210   # A4 apaisado
HERE = os.path.dirname(os.path.abspath(__file__))

def box_net(c, ox, oy, w, d, h, paint, capface=2, td=7):
    """Tira de 4 caras [w, d, w, d] x h; tapas arriba y abajo unidas a la cara `capface`.
    paint(k, rect): k = 0..3 (caras) o 'top' / 'bottom'."""
    ws = [w, d, w, d]
    xs = [ox]
    for v in ws: xs.append(xs[-1] + v)
    capw = ws[capface]; caph = ws[(capface + 1) % 4]
    y0 = oy + caph; y1 = y0 + h
    # solapas en las 3 caras que no llevan tapa
    for k in range(4):
        if k == capface: continue
        tab(c, xs[k], y0, xs[k+1], y0, 0, -1, td)
        tab(c, xs[k], y1, xs[k+1], y1, 0, 1, td)
    tab(c, xs[4], y0, xs[4], y1, 1, 0, td)          # solapa del extremo
    for k in range(4):
        r = (xs[k], y0, ws[k], h)
        c.saveState(); p = c.beginPath(); p.rect(*r); c.clipPath(p, stroke=0, fill=0); paint(k, r); c.restoreState(); outline(c, r)
        if k: fold(c, xs[k], y0, xs[k], y1)
    for name, yy in (('top', oy), ('bottom', y1)):
        r = (xs[capface], yy, capw, caph)
        c.saveState(); p = c.beginPath(); p.rect(*r); c.clipPath(p, stroke=0, fill=0); paint(name, r); c.restoreState(); outline(c, r)
    fold(c, xs[capface], y0, xs[capface + 1], y0); fold(c, xs[capface], y1, xs[capface + 1], y1)
    return xs[4] - ox + td, caph*2 + h + 2*td

def crop_face(path, w, h, cy=.53):
    im = Image.open(path).convert('RGB'); s = im.size[0]
    ch = s * h / w; top = max(0, min(s - ch, s*cy - ch/2))
    out = im.crop((0, int(top), s, int(top + ch)))
    tmp = os.path.join(HERE, '_face_tmp.png'); out.save(tmp); r = ImageReader(tmp)
    return r

def paint_head(c, spec, img):
    def paint(k, r):
        which = {0: 'left', 1: 'left', 2: 'front', 3: 'right', 'top': 'top', 'bottom': 'bottom'}[k]
        draw_face_cell(c, spec, which, r)
        if k == 0 and spec.get('cover') and spec['cover'][1] == 'hair': rect(c, *r, spec['cover'][0])   # nuca
        if k == 2: draw_img(c, img, r)
    return paint

def main(path):
    c = canvas.Canvas(path, pagesize=(LW*mm, LH*mm))
    c.setTitle('Molde del León — medidas del molde de ejemplo'); c.setAuthor('Mundo Papel')
    spec = None
    for name, slug, sp in G.CH:
        if slug == 'leon': spec = Spec(sp)
    for k in ('front', 'front_pre', 'side_fn', 'back_fn'): spec.pop(k, None)
    spec['head'] = G.border_color('leon')
    img = crop_face(os.path.join(HERE, 'caras', 'listas', 'leon.png'), 50.8, 35.6)
    # ---- hoja 1: cabeza + brazos
    c.saveState(); c.translate(0, LH*mm); c.scale(mm, -mm)
    box_net(c, 10, 8, 50.8, 50.8, 35.6, paint_head(c, spec, img))
    def arm(ox, oy):
        box_net(c, ox, oy, 12.2, 12.2, 23.4, lambda k, r: (rect(c, *r, spec['arm']), rect(c, r[0], r[1] + r[3]*.7, r[2], r[3]*.3, spec['arm_tip']) if k not in ('top', 'bottom') else None), td=4)
    arm(222, 12); arm(222, 82)
    caption(c, 222, 76, 'Brazo (x2)', 3.2, True); caption(c, 10, 6, 'Cabeza', 3.2, True)
    c.restoreState()
    c.setFont('Helvetica-Bold', 14); c.drawString(10*mm, 8*mm, 'León · hoja 1 de 3 · cabeza y brazos')
    c.setFont('Helvetica', 7.5); c.drawString(10*mm, 3.8*mm, 'Proporciones tomadas del molde de ejemplo. Imprimir al 100% en A4 apaisado.')
    c.showPage()
    # ---- hoja 2: torso + piernas
    c.saveState(); c.translate(0, LH*mm); c.scale(mm, -mm)
    def tpaint(k, r):
        rect(c, *r, spec['torso'])
        if k == 2 and spec.get('torso_front'): spec['torso_front'](c, r)
        if k == 'bottom': rect(c, *r, spec['leg'])
    box_net(c, 10, 10, 32.8, 32.8, 41.7, tpaint)
    def leg(ox, oy):
        box_net(c, ox, oy, 17.5, 12.2, 24.4, lambda k, r: (rect(c, *r, spec['leg']), rect(c, r[0], r[1] + r[3]*.72, r[2], r[3]*.28, spec['leg_tip']) if k not in ('top', 'bottom') else None), td=5)
    leg(160, 12); leg(160, 78)
    caption(c, 10, 8, 'Torso', 3.2, True); caption(c, 160, 10, 'Pierna (x2)', 3.2, True)
    c.restoreState()
    c.setFont('Helvetica-Bold', 14); c.drawString(10*mm, 8*mm, 'León · hoja 2 de 3 · torso y piernas')
    c.showPage()
    # ---- hoja 3: accesorios
    c.saveState(); c.translate(0, LH*mm); c.scale(mm, -mm)
    pieces = []
    for title, w, h, shape, col, col2, cnt in G.acc_for('leon', spec):
        for k in range(cnt):
            pieces.append((title + (f' ({k+1}/{cnt})' if cnt > 1 else ''), max(w, 18) + 4, h + 12, (lambda ox, oy, w=w, h=h, shape=shape, col=col, col2=col2: flat(c, ox, oy, w, h, shape, col, col2))))
    pack_pieces(c, pieces, x0=14, y0=24, xmax=283, ymax=195)
    c.restoreState()
    c.setFont('Helvetica-Bold', 14); c.drawString(10*mm, (LH - 8)*mm, 'León · hoja 3 de 3 · accesorios')
    c.showPage(); c.save()
    try: os.remove(os.path.join(HERE, '_face_tmp.png'))
    except OSError: pass

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'MOLDE-LEON-MEDIDAS-EJEMPLO.pdf')
