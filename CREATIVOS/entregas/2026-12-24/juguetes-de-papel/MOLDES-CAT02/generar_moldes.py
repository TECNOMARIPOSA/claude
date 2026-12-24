# Generador de moldes originales (estilo cubo) para los 24 personajes de CAT_02.
# Estructura propia: cabeza, torso, 2 brazos y 2 piernas con solapas de pegado.
import math
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

PW, PH = 210, 297
def C(h):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
SKIN = C('F6C9A0'); WHITE = C('FFFFFF'); BLACK = C('222222'); CHEEK = C('F58FA0')

def fill(c, col): c.setFillColorRGB(*col)
def rect(c, x, y, w, h, col):
    fill(c, col); c.rect(x, y, w, h, stroke=0, fill=1)
def ell(c, cx, cy, rx, ry, col, stroke=None):
    fill(c, col); c.ellipse(cx-rx, cy-ry, cx+rx, cy+ry, stroke=0, fill=1)
    if stroke:
        c.setStrokeColorRGB(*stroke); c.setLineWidth(.35); c.ellipse(cx-rx, cy-ry, cx+rx, cy+ry, stroke=1, fill=0)
def poly(c, pts, col):
    p = c.beginPath(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close(); fill(c, col); c.drawPath(p, stroke=0, fill=1)
def line(c, x0, y0, x1, y1, col=BLACK, w=.6):
    c.setStrokeColorRGB(*col); c.setLineWidth(w); c.line(x0, y0, x1, y1)
def arc_smile(c, cx, cy, r, col=BLACK, w=.7):
    c.setStrokeColorRGB(*col); c.setLineWidth(w)
    p = c.beginPath()
    for i in range(0, 21):
        a = math.pi * (0.15 + 0.7 * i / 20)
        x, y = cx + r*math.cos(a), cy + r*0.7*math.sin(a)
        (p.moveTo if i == 0 else p.lineTo)(x, y)
    c.drawPath(p, stroke=1, fill=0)

# ---------- caras (rect = x,y,w,h; y hacia abajo) ----------
def eyes(c, r, y=.48, sep=.22, size=.09, col=BLACK):
    x, yy, w, h = r
    for s in (-1, 1):
        cx = x + w*(.5 + s*sep); cy = yy + h*y
        ell(c, cx, cy, w*size*1.0, w*size*1.45, col)
        ell(c, cx + w*size*.3, cy - w*size*.5, w*size*.34, w*size*.34, WHITE)
def blush(c, r, y=.62, sep=.3, col=CHEEK):
    x, yy, w, h = r
    for s in (-1, 1): ell(c, x + w*(.5 + s*sep), yy + h*y, w*.07, w*.045, col)
def smile(c, r, y=.66, size=.1, col=BLACK):
    x, yy, w, h = r; arc_smile(c, x + w/2, yy + h*y - w*size*.5, w*size, col)
def nose(c, r, y=.58, col=BLACK, size=.06):
    x, yy, w, h = r; ell(c, x + w/2, yy + h*y, w*size*1.2, w*size*.85, col)
def muzzle(c, r, col, y=.62, sw=.17, sh=.12):
    x, yy, w, h = r; ell(c, x + w/2, yy + h*y, w*sw, w*sh, col)
def band_top(c, r, col, frac):           # cubre la franja superior de una cara
    x, yy, w, h = r; rect(c, x, yy, w, h*frac, col)
def fringe(c, r, col, frac, steps=5):    # flequillo con puntas
    x, yy, w, h = r; hh = h*frac
    rect(c, x, yy, w, hh*.75, col)
    pts = [(x, yy + hh*.75)]
    for i in range(steps):
        pts += [(x + w*(i+.5)/steps, yy + hh*1.05), (x + w*(i+1)/steps, yy + hh*.75)]
    pts += [(x + w, yy), (x, yy)]
    poly(c, pts, col)
def spots(c, r, pts, col, rad):
    x, yy, w, h = r
    for px, py in pts: ell(c, x + w*px, yy + h*py, w*rad, w*rad, col)
def stripes(c, r, col, ys, thick=.045, inset=0.0):
    x, yy, w, h = r
    for yv in ys: rect(c, x + w*inset, yy + h*yv, w*(1-2*inset), h*thick, col)
def vstripes(c, r, col, xs, thick=.05):
    x, yy, w, h = r
    for xv in xs: rect(c, x + w*xv, yy, w*thick, h, col)
def bricks(c, r, col, rows=5, cols=4):
    x, yy, w, h = r
    for i in range(rows):
        line(c, x, yy + h*i/rows, x + w, yy + h*i/rows, col, .3)
        off = (w/cols/2) if i % 2 else 0
        for j in range(cols + 1):
            xv = x + off + w*j/cols
            if x < xv < x + w: line(c, xv, yy + h*i/rows, xv, yy + h*(i+1)/rows, col, .3)

class Spec(dict):
    pass

def cover(c, face, r, col, kind, which):
    """pelo / gorro sobre las caras de la cabeza"""
    x, yy, w, h = r
    if which == 'top': rect(c, x, yy, w, h, col)
    elif which == 'back':
        fr = 1.0 if kind == 'hair' else .62
        rect(c, x, yy + h*(1 - fr), w, h*fr, col)   # la espalda va invertida en el desarrollo
    elif which in ('left', 'right'): rect(c, x, yy, w, h*(.62 if kind == 'hair' else .38), col)
    elif which == 'front':
        if kind == 'hair': fringe(c, r, col, .3)
        else: rect(c, x, yy, w, h*.26, col)

def draw_face_cell(c, spec, which, r):
    base = spec.get('head', SKIN)
    side_base = spec.get('side', base)
    rect(c, *r, base if which in ('front', 'top', 'bottom', 'back') else side_base)
    if which == 'front' and spec.get('front_pre'): spec['front_pre'](c, r)
    if which in ('left', 'right') and spec.get('side_fn'): spec['side_fn'](c, r, which)
    if which == 'back' and spec.get('back_fn'): spec['back_fn'](c, r)
    if which == 'top' and spec.get('top_fn'): spec['top_fn'](c, r)
    if spec.get('cover'):
        col, kind = spec['cover']; cover(c, which, r, col, kind, which)
    if which == 'front' and spec.get('front'): spec['front'](c, r)

# ---------- redes (caja en cruz y tubo) ----------
CUT = (0, 0, 0)
def tab(c, x0, y0, x1, y1, nx, ny, depth=5):
    """solapa trapezoidal sobre la arista (x0,y0)-(x1,y1) hacia (nx,ny)"""
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy)
    ux, uy = dx/L, dy/L; inset = min(depth*0.8, L*.25)
    pts = [(x0, y0), (x0 + ux*inset + nx*depth, y0 + uy*inset + ny*depth),
           (x1 - ux*inset + nx*depth, y1 - uy*inset + ny*depth), (x1, y1)]
    poly(c, pts, C('D9D9D9'))
    c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.35)
    p = c.beginPath(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; c.drawPath(p, stroke=1, fill=0)

def fold(c, x0, y0, x1, y1):
    c.setStrokeColorRGB(.45, .45, .45); c.setLineWidth(.25); c.setDash(1.2, 1.2); c.line(x0, y0, x1, y1); c.setDash()

def outline(c, r):
    c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.35); c.rect(*r, stroke=1, fill=0)

def cross(c, ox, oy, w, d, h, paint, td=5):
    """caja en cruz. (ox,oy)= esquina sup. izq. de la cara 'left'. paint(which, rect)"""
    xL, xF, xR = ox, ox + d, ox + d + w
    yT = oy; yF = oy + d; yB = yF + h; yK = yB + d
    cells = {'top': (xF, yT, w, d), 'front': (xF, yF, w, h), 'left': (xL, yF, d, h),
             'right': (xR, yF, d, h), 'bottom': (xF, yB, w, d), 'back': (xF, yK, w, h)}
    # solapas (debajo de las caras)
    tab(c, xF, yT, xF + w, yT, 0, -1, td)                       # top-back
    tab(c, xF, yT, xF, yT + d, -1, 0, td); tab(c, xF + w, yT, xF + w, yT + d, 1, 0, td)
    tab(c, xF, yB, xF, yB + d, -1, 0, td); tab(c, xF + w, yB, xF + w, yB + d, 1, 0, td)
    tab(c, xF, yK, xF, yK + h, -1, 0, td); tab(c, xF + w, yK, xF + w, yK + h, 1, 0, td)
    for k, r in cells.items():
        c.saveState(); p = c.beginPath(); p.rect(*r); c.clipPath(p, stroke=0, fill=0)
        paint(k, r); c.restoreState(); outline(c, r)
    # pliegues
    fold(c, xF, yF, xF + w, yF); fold(c, xF, yB, xF + w, yB); fold(c, xF, yK, xF + w, yK)
    fold(c, xF, yF, xF, yB); fold(c, xF + w, yF, xF + w, yB)
    return xR + d - ox, yK + h - oy

def tube(c, ox, oy, w, h, paint, td=4):
    """tubo cuadrado (4 caras en fila) con solapas arriba, abajo y lateral"""
    for i in range(4):
        x = ox + i*w
        tab(c, x, oy, x + w, oy, 0, -1, td); tab(c, x, oy + h, x + w, oy + h, 0, 1, td)
    tab(c, ox + 4*w, oy, ox + 4*w, oy + h, 1, 0, td)
    for i in range(4):
        r = (ox + i*w, oy, w, h)
        c.saveState(); p = c.beginPath(); p.rect(*r); c.clipPath(p, stroke=0, fill=0)
        paint(i, r); c.restoreState(); outline(c, r)
        if i: fold(c, ox + i*w, oy, ox + i*w, oy + h)

# ---------- piezas ----------
def head(c, ox, oy, size, spec):
    return cross(c, ox, oy, size, size, size, lambda k, r: draw_face_cell(c, spec, k, r))

def torso(c, ox, oy, w, d, h, spec):
    col = spec.get('torso', WHITE); bcol = spec.get('torso_back', col)
    def paint(k, r):
        rect(c, *r, bcol if k == 'back' else col)
        if k == 'front' and spec.get('torso_front'): spec['torso_front'](c, r)
        if k == 'back' and spec.get('torso_back_fn'): spec['torso_back_fn'](c, r)
        if k in ('left', 'right') and spec.get('torso_side'): spec['torso_side'](c, r)
        if k == 'bottom': rect(c, *r, spec.get('legs', col))
    return cross(c, ox, oy, w, d, h, paint)

def limb(c, ox, oy, w, h, base, tip, tipfrac, spec_fn=None):
    def paint(i, r):
        rect(c, *r, base); x, y, ww, hh = r
        rect(c, x, y + hh*(1 - tipfrac), ww, hh*tipfrac, tip)
        if spec_fn: spec_fn(c, r)
    tube(c, ox, oy, w, h, paint)

# ---------- datos de los 24 personajes ----------
def S(**k): return Spec(k)
def f_lion(c, r):
    muzzle(c, r, C('FFE9B8')); eyes(c, r); nose(c, r, .55, C('7A3B14')); smile(c, r, .68)
def f_panda(c, r):
    x, y, w, h = r
    for s in (-1, 1): ell(c, x + w*(.5 + s*.23), y + h*.46, w*.1, w*.13, BLACK)
    for s in (-1, 1):
        ell(c, x + w*(.5 + s*.23), y + h*.46, w*.04, w*.05, WHITE); ell(c, x + w*(.5 + s*.23), y + h*.47, w*.022, w*.03, BLACK)
    nose(c, r, .6, BLACK, .05); smile(c, r, .7, .08)
def f_tiger(c, r):
    x, y, w, h = r
    for s in (-1, 1):
        for k in range(3): rect(c, x + (w*.5 + s*w*.4 - w*.04*(s > 0)) , y + h*(.3 + k*.12), w*.04, h*.03, BLACK)
    rect(c, x + w*.46, y + h*.04, w*.08, h*.16, BLACK)
    muzzle(c, r, C('FFFFFF')); eyes(c, r); nose(c, r, .56, C('E0607A')); smile(c, r, .68)
def f_ele(c, r):
    x, y, w, h = r
    rect(c, x + w*.4, y + h*.5, w*.2, h*.5, C('A8B3C2'))
    ell(c, x + w*.5, y + h*.98, w*.1, w*.04, C('8D99AB'))
    eyes(c, r, .38, .2, .08)
    for s in (-1, 1): poly(c, [(x + w*(.5 + s*.2), y + h*.8), (x + w*(.5 + s*.3), y + h*.95), (x + w*(.5 + s*.12), y + h*.9)], WHITE)
def f_pirate(c, r):
    x, y, w, h = r
    eyes(c, r, .5, .22, .07); rect(c, x, y + h*.1, w, h*.03, BLACK)
    ell(c, x + w*.29, y + h*.5, w*.14, w*.13, BLACK)
    line(c, x + w*.12, y + h*.3, x + w*.48, y + h*.2, BLACK, .6)
    smile(c, r, .72, .1); blush(c, r)
def f_robot(c, r):
    x, y, w, h = r
    rect(c, x + w*.12, y + h*.2, w*.76, h*.5, C('1B2A41'))
    for s in (-1, 1): rect(c, x + w*(.5 + s*.2) - w*.07, y + h*.32, w*.14, h*.2, C('3FE0F5'))
    rect(c, x + w*.35, y + h*.6, w*.3, h*.04, C('3FE0F5'))
    for i in range(3): ell(c, x + w*(.3 + i*.2), y + h*.82, w*.04, w*.04, [C('E5484D'), C('FFD23F'), C('4CC38A')][i])
def f_princess(c, r):
    x, y, w, h = r
    eyes(c, r, .55, .2, .08); blush(c, r, .68, .28); smile(c, r, .76, .08)
    poly(c, [(x + w*.2, y + h*.2), (x + w*.2, y + h*.04), (x + w*.35, y + h*.14), (x + w*.5, y), (x + w*.65, y + h*.14), (x + w*.8, y + h*.04), (x + w*.8, y + h*.2)], C('FFD23F'))
    ell(c, x + w*.5, y + h*.12, w*.03, w*.03, C('E5484D'))
def f_fairy(c, r):
    eyes(c, r, .5, .2, .08); blush(c, r); smile(c, r, .7, .08)
    x, y, w, h = r; poly(c, [(x + w*.45, y + h*.28), (x + w*.55, y + h*.28), (x + w*.5, y + h*.2)], C('FFD23F'))
def f_knight(c, r):
    x, y, w, h = r
    rect(c, x + w*.14, y + h*.28, w*.72, h*.5, SKIN)
    eyes(c, r, .5, .2, .07); smile(c, r, .7, .08); blush(c, r, .62, .27)
    rect(c, x + w*.46, y + h*.04, w*.08, h*.22, C('E5484D'))
def f_rocket(c, r):
    x, y, w, h = r
    ell(c, x + w*.5, y + h*.55, w*.26, w*.26, C('2F6FD6'), BLACK); ell(c, x + w*.5, y + h*.55, w*.19, w*.19, C('9ED8FF'))
    ell(c, x + w*.43, y + h*.48, w*.04, w*.04, WHITE)
    rect(c, x, y + h*.12, w, h*.06, C('E5484D')); rect(c, x, y + h*.88, w, h*.06, C('E5484D'))
def f_car(c, r):
    x, y, w, h = r
    rect(c, x + w*.12, y + h*.18, w*.76, h*.34, C('A9DCF5')); line(c, x + w*.5, y + h*.18, x + w*.5, y + h*.52, BLACK, .4)
    for s in (-1, 1): ell(c, x + w*(.5 + s*.3), y + h*.68, w*.075, w*.075, C('FFD23F'), BLACK)
    rect(c, x + w*.25, y + h*.8, w*.5, h*.1, C('3A3F4A'))
    for i in range(5): line(c, x + w*(.3 + i*.1), y + h*.8, x + w*(.3 + i*.1), y + h*.9, C('8A94A6'), .4)
def f_castle(c, r):
    x, y, w, h = r
    rect(c, x + w*.38, y + h*.12, w*.24, h*.3, BLACK); ell(c, x + w*.5, y + h*.12, w*.12, w*.1, BLACK)
    rect(c, x + w*.12, y + h*.5, w*.18, h*.22, BLACK); rect(c, x + w*.7, y + h*.5, w*.18, h*.22, BLACK)
    rect(c, x + w*.4, y + h*.6, w*.2, h*.4, C('8B5A2B')); ell(c, x + w*.5, y + h*.6, w*.1, w*.09, C('8B5A2B'))
def f_bear(c, r):
    muzzle(c, r, C('F0D2A8')); eyes(c, r); nose(c, r, .56, BLACK); smile(c, r, .68)
def f_alien(c, r):
    x, y, w, h = r
    ell(c, x + w*.5, y + h*.45, w*.24, w*.24, WHITE, BLACK); ell(c, x + w*.5, y + h*.45, w*.12, w*.12, C('5B2A86'))
    ell(c, x + w*.54, y + h*.41, w*.04, w*.04, WHITE)
    arc_smile(c, x + w*.5, y + h*.78, w*.14, BLACK); poly(c, [(x + w*.56, y + h*.78), (x + w*.62, y + h*.78), (x + w*.59, y + h*.88)], WHITE)
def f_cowboy(c, r):
    x, y, w, h = r; eyes(c, r, .5, .2, .07); nose(c, r, .6, C('E0A47C'), .04); smile(c, r, .72, .09); blush(c, r)
def f_dino(c, r):
    x, y, w, h = r
    eyes(c, r, .38, .24, .075)
    for s in (-1, 1): ell(c, x + w*(.5 + s*.1), y + h*.62, w*.025, w*.018, C('1E5E2D'))
    rect(c, x + w*.22, y + h*.8, w*.56, h*.06, WHITE)
    for i in range(6): poly(c, [(x + w*(.22 + i*.093), y + h*.8), (x + w*(.268 + i*.093), y + h*.8), (x + w*(.244 + i*.093), y + h*.87)], WHITE)
def f_wizard(c, r):
    x, y, w, h = r
    eyes(c, r, .4, .2, .07); nose(c, r, .5, C('E8A48A'), .06)
    poly(c, [(x, y + h*.62), (x + w, y + h*.62), (x + w, y + h), (x, y + h)], WHITE)
    poly(c, [(x + w*.12, y + h*.62), (x + w*.88, y + h*.62), (x + w*.5, y + h*.98)], WHITE)
    arc_smile(c, x + w*.5, y + h*.7, w*.07, C('C58B70'))
def f_hero(c, r):
    x, y, w, h = r
    rect(c, x, y + h*.27, w, h*.24, C('FFD23F')); eyes(c, r, .39, .22, .075); smile(c, r, .72, .09); blush(c, r, .6)
def f_astro(c, r):
    x, y, w, h = r
    rect(c, x + w*.1, y + h*.22, w*.8, h*.55, C('1E3A8A')); rect(c, x + w*.1, y + h*.22, w*.8, h*.55, C('1E3A8A'))
    poly(c, [(x + w*.16, y + h*.28), (x + w*.5, y + h*.28), (x + w*.3, y + h*.7), (x + w*.16, y + h*.7)], C('3C6AD6'))
    eyes(c, r, .5, .18, .06, WHITE); smile(c, r, .62, .07, WHITE)
def f_explorer(c, r):
    eyes(c, r, .5, .22, .07); nose(c, r, .6, C('E0A47C'), .04); smile(c, r, .72, .09); blush(c, r, .64)
def f_monkey(c, r):
    x, y, w, h = r
    ell(c, x + w*.5, y + h*.55, w*.34, w*.3, C('F2D3AE')); ell(c, x + w*.28, y + h*.42, w*.1, w*.1, C('F2D3AE')); ell(c, x + w*.72, y + h*.42, w*.1, w*.1, C('F2D3AE'))
    eyes(c, r, .42, .18, .065); ell(c, x + w*.46, y + h*.58, w*.015, w*.015, C('7A4B2A')); ell(c, x + w*.54, y + h*.58, w*.015, w*.015, C('7A4B2A')); smile(c, r, .72, .09)
def f_fire(c, r):
    x, y, w, h = r
    ell(c, x + w*.5, y + h*.58, w*.32, w*.34, C('FFD23F')); eyes(c, r, .52, .15, .065); smile(c, r, .72, .08, C('B8321E')); blush(c, r, .66, .24, C('F28B30'))
def f_ship(c, r):
    x, y, w, h = r
    rect(c, x + w*.1, y + h*.1, w*.8, h*.55, WHITE); rect(c, x + w*.1, y + h*.28, w*.8, h*.1, C('E5484D'))
    ell(c, x + w*.5, y + h*.52, w*.07, w*.07, BLACK); line(c, x + w*.5, y + h*.05, x + w*.5, y + h*.1, C('7A4B2A'), 1.2)
    rect(c, x, y + h*.7, w, h*.3, C('7A4B2A'))
    for i in range(3): ell(c, x + w*(.25 + i*.25), y + h*.84, w*.045, w*.045, C('F5D78A'), BLACK)
def f_dog(c, r):
    x, y, w, h = r
    ell(c, x + w*.5, y + h*.62, w*.2, w*.15, WHITE); eyes(c, r, .42, .2, .07); nose(c, r, .56, BLACK, .06)
    smile(c, r, .72, .08); poly(c, [(x + w*.46, y + h*.76), (x + w*.54, y + h*.76), (x + w*.54, y + h*.86), (x + w*.46, y + h*.86)], C('E5607A'))
    ell(c, x + w*.25, y + h*.32, w*.1, w*.1, C('9A6A3C'))

def belly(col, ys=(.3, .85), xs=(.25, .75)):
    def f(c, r):
        x, y, w, h = r; ell(c, x + w/2, y + h*(ys[0] + ys[1])/2, w*(xs[1] - xs[0])/2, h*(ys[1] - ys[0])/2, col)
    return f
def belt(col, buckle=None, y=.78):
    def f(c, r):
        x, yy, w, h = r; rect(c, x, yy + h*y, w, h*.1, col)
        if buckle: rect(c, x + w*.42, yy + h*y, w*.16, h*.1, buckle)
    return f
def both(*fns):
    def f(c, r):
        for fn in fns: fn(c, r)
    return f

def sides_ears(col, inner):
    def f(c, r, which):
        x, y, w, h = r; ell(c, x + w*.5, y + h*.2, w*.28, w*.28, col); ell(c, x + w*.5, y + h*.2, w*.16, w*.16, inner)
    return f

RED = C('E5484D'); BLUE = C('2F6FD6'); YEL = C('FFD23F'); GREEN = C('3DAA55'); ORG = C('F28B30'); BRN = C('7A4B2A'); GRY = C('9AA5B5'); PUR = C('7A4CC2'); PINK = C('F77FB5')

CH = [
 ('León', 'leon', S(head=C('F6B72E'), cover=(C('D9701C'), 'hair'), front=f_lion, torso=C('F6B72E'), torso_front=belly(C('FFE9B8')), legs=C('F6B72E'), arm=C('F6B72E'), arm_tip=C('7A4B2A'), leg=C('F6B72E'), leg_tip=C('7A4B2A'))),
 ('Panda', 'panda', S(head=WHITE, front=f_panda, side_fn=sides_ears(BLACK, BLACK), torso=WHITE, torso_front=belly(C('EEEEEE')), arm=BLACK, arm_tip=BLACK, leg=BLACK, leg_tip=BLACK)),
 ('Tigre', 'tigre', S(head=ORG, front=f_tiger, side_fn=sides_ears(ORG, C('FFE0C0')), torso=ORG, torso_front=both(belly(C('FFE9D0')), lambda c, r: stripes(c, r, BLACK, (.08, .2, .84, .94), .06)), arm=ORG, arm_tip=WHITE, leg=ORG, leg_tip=WHITE)),
 ('Elefante', 'elefante', S(head=C('A8B3C2'), front=f_ele, side_fn=lambda c, r, w: (ell(c, r[0] + r[2]*.5, r[1] + r[3]*.5, r[2]*.42, r[3]*.42, C('8D99AB')), ell(c, r[0] + r[2]*.5, r[1] + r[3]*.5, r[2]*.28, r[3]*.28, C('F0B5C0'))), torso=C('A8B3C2'), torso_front=belly(C('C9D1DC')), arm=C('A8B3C2'), arm_tip=C('8D99AB'), leg=C('A8B3C2'), leg_tip=C('6E7A8C'))),
 ('Pirata', 'pirata', S(head=SKIN, cover=(RED, 'hat'), front=f_pirate, torso=WHITE, torso_front=lambda c, r: stripes(c, r, BLUE, (.1, .3, .5, .7), .1), arm=WHITE, arm_tip=SKIN, leg=C('6B3E1E'), leg_tip=BLACK, legs=C('6B3E1E'))),
 ('Robot', 'robot', S(head=C('9FB3C8'), front=f_robot, torso=C('C3CDD8'), torso_front=lambda c, r: [rect(c, r[0] + r[2]*.2, r[1] + r[3]*.18, r[2]*.6, r[3]*.4, C('3A4A66')), [ell(c, r[0] + r[2]*(.3 + i*.2), r[1] + r[3]*.75, r[2]*.05, r[2]*.05, [RED, YEL, GREEN][i]) for i in range(3)]], arm=C('9FB3C8'), arm_tip=C('E5484D'), leg=C('9FB3C8'), leg_tip=C('3A4A66'))),
 ('Princesa', 'princesa', S(head=SKIN, cover=(C('E0892B'), 'hair'), front=f_princess, torso=PINK, torso_front=lambda c, r: stripes(c, r, C('FFD2E8'), (.7, .85), .06), legs=PINK, arm=SKIN, arm_tip=SKIN, leg=PINK, leg_tip=C('FFC0DD'))),
 ('Hada', 'hada', S(head=SKIN, cover=(PUR, 'hair'), front=f_fairy, torso=C('B79BEB'), torso_back_fn=lambda c, r: [ell(c, r[0] + r[2]*.2, r[1] + r[3]*.4, r[2]*.35, r[3]*.4, C('BFE6FF')), ell(c, r[0] + r[2]*.8, r[1] + r[3]*.4, r[2]*.35, r[3]*.4, C('BFE6FF'))], torso_front=lambda c, r: stripes(c, r, C('E3D7FF'), (.75,), .08), arm=SKIN, arm_tip=SKIN, leg=C('B79BEB'), leg_tip=SKIN)),
 ('Caballero', 'caballero', S(head=C('B8C2CF'), front=f_knight, torso=C('B8C2CF'), torso_front=lambda c, r: [rect(c, r[0] + r[2]*.25, r[1] + r[3]*.15, r[2]*.5, r[3]*.6, WHITE), rect(c, r[0] + r[2]*.25, r[1] + r[3]*.15, r[2]*.25, r[3]*.3, RED), rect(c, r[0] + r[2]*.5, r[1] + r[3]*.45, r[2]*.25, r[3]*.3, RED)], arm=C('B8C2CF'), arm_tip=C('7C8796'), leg=C('9AA5B5'), leg_tip=C('7C8796'))),
 ('Cohete', 'cohete', S(head=WHITE, cover=(RED, 'hat'), front=f_rocket, torso=WHITE, torso_front=lambda c, r: [stripes(c, r, RED, (.1, .8), .1), ell(c, r[0] + r[2]*.5, r[1] + r[3]*.5, r[2]*.14, r[2]*.14, C('9ED8FF'), BLACK)], arm=RED, arm_tip=RED, leg=ORG, leg_tip=YEL)),
 ('Auto', 'auto', S(head=BLUE, front=f_car, torso=BLUE, torso_front=lambda c, r: [rect(c, r[0] + r[2]*.1, r[1] + r[3]*.15, r[2]*.8, r[3]*.3, C('A9DCF5')), line(c, r[0] + r[2]*.5, r[1] + r[3]*.15, r[0] + r[2]*.5, r[1] + r[3]*.8, BLACK, .4), rect(c, r[0] + r[2]*.15, r[1] + r[3]*.6, r[2]*.2, r[3]*.04, YEL)], arm=C('3A3F4A'), arm_tip=C('8A94A6'), leg=C('3A3F4A'), leg_tip=C('8A94A6'))),
 ('Castillo', 'castillo', S(head=C('A9B1BC'), front_pre=lambda c, r: bricks(c, r, C('7C8796')), front=f_castle, torso=C('A9B1BC'), torso_front=lambda c, r: [bricks(c, r, C('7C8796')), rect(c, r[0] + r[2]*.32, r[1] + r[3]*.45, r[2]*.36, r[3]*.55, C('8B5A2B')), rect(c, r[0] + r[2]*.4, r[1] + r[3]*.1, r[2]*.2, r[3]*.22, BLACK)], arm=C('A9B1BC'), arm_tip=C('7C8796'), leg=C('A9B1BC'), leg_tip=C('7C8796'))),
 ('Oso', 'oso', S(head=C('9A5B34'), front=f_bear, side_fn=sides_ears(C('9A5B34'), C('D9A066')), torso=C('9A5B34'), torso_front=belly(C('F0D2A8')), arm=C('9A5B34'), arm_tip=C('D9A066'), leg=C('9A5B34'), leg_tip=C('D9A066'))),
 ('Alienígena', 'alien', S(head=PUR, front=f_alien, torso=PUR, torso_front=belly(C('A98CE0')), arm=PUR, arm_tip=C('A98CE0'), leg=PUR, leg_tip=C('A98CE0'))),
 ('Vaquero', 'vaquero', S(head=SKIN, cover=(C('8B5A2B'), 'hat'), front=f_cowboy, torso=RED, torso_front=lambda c, r: [poly(c, [(r[0], r[1]), (r[0] + r[2]*.3, r[1]), (r[0] + r[2]*.3, r[1] + r[3]), (r[0], r[1] + r[3])], BLUE), poly(c, [(r[0] + r[2]*.7, r[1]), (r[0] + r[2], r[1]), (r[0] + r[2], r[1] + r[3]), (r[0] + r[2]*.7, r[1] + r[3])], BLUE), poly(c, [(r[0] + r[2]*.3, r[1]), (r[0] + r[2]*.7, r[1]), (r[0] + r[2]*.5, r[1] + r[3]*.22)], YEL)], arm=RED, arm_tip=SKIN, leg=C('243A72'), leg_tip=C('6B3E1E'), legs=C('243A72'))),
 ('Dinosaurio', 'dino', S(head=GREEN, front=f_dino, torso=GREEN, torso_front=belly(C('B9E27A')), torso_back_fn=lambda c, r: stripes(c, r, C('2A7A3E'), (.1, .3, .5, .7, .9), .06), arm=GREEN, arm_tip=C('B9E27A'), leg=GREEN, leg_tip=C('2A7A3E'))),
 ('Mago', 'mago', S(head=SKIN, cover=(BLUE, 'hat'), front=f_wizard, torso=BLUE, torso_front=lambda c, r: [stripes(c, r, YEL, (.62,), .08), [ell(c, r[0] + r[2]*x, r[1] + r[3]*y, r[2]*.03, r[2]*.03, YEL) for x, y in ((.25, .25), (.7, .4), (.4, .85))]], arm=BLUE, arm_tip=SKIN, leg=BLUE, leg_tip=BRN, legs=BLUE)),
 ('Superhéroe', 'superheroe', S(head=SKIN, cover=(C('2B2B2B'), 'hair'), front=f_hero, torso=ORG, torso_back=PUR, torso_front=lambda c, r: [poly(c, [(r[0] + r[2]*.5, r[1] + r[3]*.18), (r[0] + r[2]*.7, r[1] + r[3]*.38), (r[0] + r[2]*.5, r[1] + r[3]*.58), (r[0] + r[2]*.3, r[1] + r[3]*.38)], GREEN), rect(c, r[0], r[1] + r[3]*.78, r[2], r[3]*.1, YEL)], arm=ORG, arm_tip=GREEN, leg=GREEN, leg_tip=ORG, legs=GREEN)),
 ('Astronauta', 'astronauta', S(head=WHITE, front=f_astro, torso=WHITE, torso_front=lambda c, r: [rect(c, r[0] + r[2]*.2, r[1] + r[3]*.2, r[2]*.6, r[3]*.35, C('D5DCE6')), ell(c, r[0] + r[2]*.35, r[1] + r[3]*.37, r[2]*.05, r[2]*.05, RED), ell(c, r[0] + r[2]*.55, r[1] + r[3]*.37, r[2]*.05, r[2]*.05, BLUE)], arm=WHITE, arm_tip=C('9AA5B5'), leg=WHITE, leg_tip=C('9AA5B5'))),
 ('Explorador', 'explorador', S(head=SKIN, cover=(C('C9B27A'), 'hat'), front=f_explorer, torso=C('C9B27A'), torso_front=lambda c, r: [rect(c, r[0] + r[2]*.1, r[1] + r[3]*.5, r[2]*.3, r[3]*.25, C('B39A5E')), rect(c, r[0] + r[2]*.6, r[1] + r[3]*.5, r[2]*.3, r[3]*.25, C('B39A5E'))], arm=C('C9B27A'), arm_tip=SKIN, leg=C('7A5A35'), leg_tip=BRN, legs=C('7A5A35'))),
 ('Mono', 'mono', S(head=C('8B5A2B'), front=f_monkey, side_fn=sides_ears(C('8B5A2B'), C('F2D3AE')), torso=C('8B5A2B'), torso_front=belly(C('F2D3AE')), arm=C('8B5A2B'), arm_tip=C('F2D3AE'), leg=C('8B5A2B'), leg_tip=C('F2D3AE'))),
 ('Fuego', 'fuego', S(head=C('E8452C'), front=f_fire, torso=ORG, torso_front=belly(YEL), arm=C('E8452C'), arm_tip=YEL, leg=C('E8452C'), leg_tip=YEL)),
 ('Barco pirata', 'barco', S(head=WHITE, front=f_ship, torso=C('7A4B2A'), torso_front=lambda c, r: [stripes(c, r, C('5A361C'), (.3, .6), .05), [ell(c, r[0] + r[2]*(.25 + i*.25), r[1] + r[3]*.45, r[2]*.07, r[2]*.07, C('F5D78A'), BLACK) for i in range(3)]], arm=C('7A4B2A'), arm_tip=C('5A361C'), leg=C('5A361C'), leg_tip=C('3C2412'))),
 ('Perro', 'perro', S(head=WHITE, front=f_dog, side_fn=sides_ears(C('9A6A3C'), C('B58555')), torso=WHITE, torso_front=lambda c, r: ell(c, r[0] + r[2]*.7, r[1] + r[3]*.4, r[2]*.2, r[2]*.2, C('9A6A3C')), arm=WHITE, arm_tip=C('9A6A3C'), leg=WHITE, leg_tip=C('9A6A3C'))),
]

def cover_page(c):
    c.setFont('Helvetica-Bold', 24); c.drawString(20*mm, (PH - 30)*mm, 'Moldes de papel · 24 personajes')
    c.setFont('Helvetica', 11)
    lines = ['Colección Mundo Papel · diseños originales (caras ilustradas con IA).',
             '',
             'Cada personaje tiene 2 hojas A4: (1) cuerpo y (2) accesorios y sombrero.',
             'Imprimí al 100% (sin ajustar a la página), en papel de 150 a 200 g.',
             'Cortá por la línea negra, doblá por las punteadas y pegá las solapas grises.',
             'Armá primero la cabeza, después el torso, y por último brazos y piernas.',
             'Pegá la cabeza sobre el torso, los brazos y las piernas a los costados, y los accesorios por sus solapas.',
             '', 'Personajes:']
    for i, l in enumerate(lines): c.drawString(20*mm, (PH - 45 - i*6.5)*mm, l)
    c.setFont('Helvetica', 11)
    for i, (n, _, _) in enumerate(CH):
        col, row = i // 12, i % 12
        c.drawString((24 + col*80)*mm, (PH - 112 - row*7)*mm, f'{i+1:02d}  {n}')
    c.showPage()


# ===================== v2: caras con IA, accesorios planos con solapa y sombreros 3D =====================
import os
from PIL import Image
from reportlab.lib.utils import ImageReader

HERE = os.path.dirname(os.path.abspath(__file__))
FACES = os.path.join(HERE, 'caras', 'listas')
GREYTAB = C('D9D9D9')
SKIN_CHARS = {'pirata', 'vaquero', 'explorador', 'mago', 'superheroe', 'princesa', 'hada', 'caballero', 'astronauta'}

def border_color(slug):
    im = Image.open(os.path.join(FACES, slug + '.png')).convert('RGB').resize((64, 64))
    px = []
    for i in range(64):
        for j in (0, 1, 62, 63): px += [im.getpixel((i, j)), im.getpixel((j, i))]
    n = len(px); return tuple(sum(p[k] for p in px) / n / 255 for k in range(3))

FACE_CACHE = {}
def face_img(slug):
    if slug not in FACE_CACHE:
        FACE_CACHE[slug] = ImageReader(os.path.join(FACES, slug + '.png'))
    return FACE_CACHE[slug]

def draw_img(c, img, r):
    """imagen dentro del sistema invertido (y hacia abajo)"""
    x, y, w, h = r
    c.saveState(); c.translate(x, y + h); c.scale(1, -1)
    c.drawImage(img, 0, 0, w, h, mask=None); c.restoreState()

def caption(c, x, y, text, size=3.2, bold=False):
    c.saveState(); c.translate(x, y); c.scale(1, -1)
    c.setFillColorRGB(.15, .15, .15); c.setFont('Helvetica-Bold' if bold else 'Helvetica', size)
    c.drawString(0, 0, text); c.restoreState()

def stroke_poly(c, pts, w=.35):
    c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(w)
    p = c.beginPath(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; p.close(); c.drawPath(p, stroke=1, fill=0)

def U(ox, oy, w, h, pts): return [(ox + w*x, oy + h*y) for x, y in pts]
def half_ellipse(n=20):
    return [(.5 + .5*math.cos(math.pi*k/n), 1 - math.sin(math.pi*k/n)) for k in range(n + 1)]
def ellipse_pts(cx, cy, rx, ry, n=28):
    return [(cx + rx*math.cos(2*math.pi*k/n), cy + ry*math.sin(2*math.pi*k/n)) for k in range(n)]

def flat(c, ox, oy, w, h, shape, col, col2=None, tabside='bottom', tabh=7):
    """pieza plana con solapa de pegado. Devuelve (ancho, alto) totales."""
    col2 = col2 or col
    ty = oy + h if tabside == 'bottom' else oy - tabh
    if tabside == 'top': oy_shape = oy
    # solapa
    tw = w*.6; tx = ox + w*.2
    if tabside == 'bottom':
        tab(c, tx, oy + h, tx + tw, oy + h, 0, 1, tabh)
        fold(c, ox + w*.1, oy + h, ox + w*.9, oy + h)
    else:
        tab(c, tx, oy, tx + tw, oy, 0, -1, tabh)
        fold(c, ox + w*.1, oy, ox + w*.9, oy)
    P = lambda pts: U(ox, oy, w, h, pts)
    if shape in ('ear', 'ear_big'):
        pts = P(half_ellipse()); poly(c, pts, col); stroke_poly(c, pts)
        poly(c, U(ox + w*.2, oy + h*.35, w*.6, h*.65, half_ellipse()), col2)
    elif shape == 'ear_dog':
        pts = P([(.25, 0), (.8, 0), (1, .35), (.9, 1), (.1, 1), (0, .35)]); poly(c, pts, col); stroke_poly(c, pts)
    elif shape == 'antenna':
        pts = P([(.42, .3), (.58, .3), (.58, 1), (.42, 1)]); poly(c, pts, GRY); stroke_poly(c, pts)
        e = U(ox, oy, w, h, ellipse_pts(.5, .16, .24*1.0, .15)); poly(c, e, col); stroke_poly(c, e)
    elif shape == 'wing':
        pts = P([(.5, 1), (0, .62), (.04, .15), (.5, 0), (.95, .22), (1, .62)]); poly(c, pts, col); stroke_poly(c, pts)
        poly(c, P([(.5, .9), (.2, .62), (.24, .28), (.5, .16), (.76, .3), (.8, .62)]), col2)
    elif shape == 'fin':
        pts = P([(0, 1), (1, 1), (.15, 0)]); poly(c, pts, col); stroke_poly(c, pts)
    elif shape == 'tail':
        pts = P([(.4, 1), (.6, 1), (.65, .6), (.9, .3), (.8, .05), (.55, .1), (.55, .35), (.35, .65)]); poly(c, pts, col); stroke_poly(c, pts)
        poly(c, U(ox, oy, w, h, ellipse_pts(.68, .12, .14, .1)), col2)
    elif shape == 'flame':
        pts = P([(.1, 1), (0, .55), (.2, .3), (.3, .45), (.4, 0), (.6, .3), (.7, .15), (.9, .5), (1, 1)]); poly(c, pts, col); stroke_poly(c, pts)
        poly(c, P([(.3, 1), (.3, .65), (.5, .4), (.7, .65), (.7, 1)]), col2)
    elif shape == 'spike':
        pts = P([(0, 1), (1, 1), (.5, 0)]); poly(c, pts, col); stroke_poly(c, pts)
    elif shape == 'cape':
        pts = P([(.25, 0), (.75, 0), (1, 1), (0, 1)]); poly(c, pts, col); stroke_poly(c, pts)
        poly(c, P([(.4, 0), (.6, 0), (.7, .85), (.3, .85)]), col2)
    elif shape == 'plume':
        pts = P(ellipse_pts(.5, .5, .38, .5)); poly(c, pts, col); stroke_poly(c, pts)
    elif shape == 'flag':
        pts = P([(.1, 1), (.18, 1), (.18, 0), (.1, 0)]); poly(c, pts, BRN); stroke_poly(c, pts)
        pts = P([(.18, .05), (1, .25), (.18, .45)]); poly(c, pts, col); stroke_poly(c, pts)
    elif shape == 'shield':
        pts = P([(0, 0), (1, 0), (1, .55), (.5, 1), (0, .55)]); poly(c, pts, WHITE); stroke_poly(c, pts)
        poly(c, P([(0, 0), (.5, 0), (.5, .5), (0, .5), (0, .55), (.5, .78), (.5, .5)][:4]), col)
        poly(c, P([(.5, .5), (1, .5), (1, .55), (.5, 1)]), col)
    elif shape == 'wheel':
        pts = U(ox, oy, w, h, ellipse_pts(.5, .5, .5, .5)); poly(c, pts, col); stroke_poly(c, pts)
        poly(c, U(ox, oy, w, h, ellipse_pts(.5, .5, .24, .24)), col2)
    elif shape == 'star_wand':
        pts = P([(.46, .35), (.54, .35), (.54, 1), (.46, 1)]); poly(c, pts, BRN); stroke_poly(c, pts)
        star = []
        for k in range(10):
            a = -math.pi/2 + k*math.pi/5; r = .5 if k % 2 == 0 else .2
            star.append((ox + w*(.5 + r*math.cos(a)*1.0), oy + h*(.22 + r*math.sin(a)*.7)))
        poly(c, star, col); stroke_poly(c, star)
    elif shape == 'sword':
        pts = P([(.4, 0), (.6, 0), (.6, .7), (.4, .7)]); poly(c, pts, C('C9D2DE')); stroke_poly(c, pts)
        pts = P([(.15, .7), (.85, .7), (.85, .78), (.15, .78)]); poly(c, pts, YEL); stroke_poly(c, pts)
        pts = P([(.44, .78), (.56, .78), (.56, 1), (.44, 1)]); poly(c, pts, BRN)
    elif shape == 'knob':
        e = U(ox, oy, w, h, ellipse_pts(.5, .5, .5, .5)); poly(c, e, col); stroke_poly(c, e)
    return w, h + tabh

def crown_tube(c, ox, oy, w, h, teeth, tooth_h, col, col2, tri=True):
    """tubo con puntas (corona o almenas). 4 caras de ancho w"""
    for i in range(4):
        x = ox + i*w
        tab(c, x, oy + tooth_h + h, x + w, oy + tooth_h + h, 0, 1, 4)
    tab(c, ox + 4*w, oy + tooth_h, ox + 4*w, oy + tooth_h + h, 1, 0, 4)
    for i in range(4):
        x = ox + i*w
        poly(c, [(x, oy + tooth_h), (x + w, oy + tooth_h), (x + w, oy + tooth_h + h), (x, oy + tooth_h + h)], col)
        step = w / teeth
        for k in range(teeth):
            if tri: pts = [(x + k*step, oy + tooth_h), (x + (k + .5)*step, oy), (x + (k + 1)*step, oy + tooth_h)]
            else: pts = [(x + k*step + step*.15, oy + tooth_h), (x + k*step + step*.15, oy), (x + (k + 1)*step - step*.15, oy), (x + (k + 1)*step - step*.15, oy + tooth_h)] if k % 1 == 0 else []
            poly(c, pts, col); stroke_poly(c, pts)
        outline(c, (x, oy + tooth_h, w, h))
        if i: fold(c, x, oy + tooth_h, x, oy + tooth_h + h)
        if col2: ell(c, x + w*.5, oy + tooth_h + h*.5, 1.4, 1.4, col2)
    return 4*w + 4, tooth_h + h + 4

def lid(c, ox, oy, size, hh, col_top, col_side, deco=None, tabw=4):
    """tapa-sombrero: cuadrado superior + 4 solapas laterales (cae sobre la cabeza)"""
    x0, y0 = ox + hh, oy + hh
    # solapas de pegado en los 4 lados verticales de E y O
    for xs, sgn in ((x0, -1), (x0 + size, 1)):
        for yy in (y0 - hh, y0 + size):
            tab(c, xs, yy, xs, yy + hh, sgn, 0, 4) if False else None
    cells = {'top': (x0, y0, size, size), 'n': (x0, oy, size, hh), 's': (x0, y0 + size, size, hh),
             'w': (ox, y0, hh, size), 'e': (x0 + size, y0, hh, size)}
    # solapas: borde exterior de N y S hacia los lados
    tab(c, x0, oy, x0, oy + hh, -1, 0, 4); tab(c, x0 + size, oy, x0 + size, oy + hh, 1, 0, 4)
    tab(c, x0, y0 + size, x0, y0 + size + hh, -1, 0, 4); tab(c, x0 + size, y0 + size, x0 + size, y0 + size + hh, 1, 0, 4)
    for k, r in cells.items():
        rect(c, *r, col_top if k == 'top' else col_side); outline(c, r)
    if deco: deco(c, cells)
    for a, b, d, e in ((x0, y0, x0 + size, y0), (x0, y0 + size, x0 + size, y0 + size), (x0, y0, x0, y0 + size), (x0 + size, y0, x0 + size, y0 + size)):
        fold(c, a, b, d, e)
    return size + 2*hh + 8, size + 2*hh

def brim(c, ox, oy, outer, hole, col, col2=None):
    rect(c, ox, oy, outer, outer, col); outline(c, (ox, oy, outer, outer))
    m = (outer - hole)/2
    rect(c, ox + m, oy + m, hole, hole, WHITE)
    c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(.35); c.rect(ox + m, oy + m, hole, hole, stroke=1, fill=0)
    if col2: rect(c, ox + m*.45, oy + m*.45, outer - m*.9, m*.18, col2)
    caption(c, ox + 3, oy + outer + 4, 'Recortá el cuadro interior (queda el ala)', 2.8)
    return outer, outer + 5

def cone(c, ox, oy, R, circ, col, col2=None, stars=False):
    ang = circ / R
    n = 40
    pts = [(ox + R, oy + R)] + [(ox + R + R*math.cos(math.pi/2 - ang/2 + ang*k/n + math.pi), oy + R + R*math.sin(math.pi/2 - ang/2 + ang*k/n + math.pi)) for k in range(n + 1)]
    # centrado hacia arriba: reorientar el sector con el vértice abajo
    cx, cy = ox + R, oy + 2*R*0 + 2
    pts = [(cx, cy)] + [(cx + R*math.sin(-ang/2 + ang*k/n), cy + R*math.cos(-ang/2 + ang*k/n)) for k in range(n + 1)]
    poly(c, pts, col); stroke_poly(c, pts)
    # solapa lateral
    a = ang/2
    tx, ty = pts[-1]
    tab(c, cx, cy, tx, ty, 1, 0, 5)
    if stars:
        for (fx, fy) in ((.35, .45), (.65, .6), (.45, .8), (.6, .3), (.3, .7)):
            sx, sy = cx + R*fy*math.sin((fx - .5)*ang), cy + R*fy*math.cos((fx - .5)*ang)
            star = []
            for k in range(10):
                aa = -math.pi/2 + k*math.pi/5; r = 2.6 if k % 2 == 0 else 1.1
                star.append((sx + r*math.cos(aa), sy + r*math.sin(aa)))
            poly(c, star, YEL)
    caption(c, ox + 4, oy + R + 6, 'Doblar en cono y pegar la solapa', 2.8)
    return 2*R*math.sin(ang/2) + 8, R + 8

BRN = C('7A4B2A')

# ----- datos de accesorios por personaje -----
def acc_for(slug, spec):
    A = []          # (titulo, ancho, alto, shape, col, col2, cantidad, tabside)
    body = spec.get('arm', WHITE)
    hc = spec.get('head', WHITE)
    if slug == 'leon': A += [('Orejas', 14, 11, 'ear', C('F6B72E'), C('D9701C'), 2), ('Cola', 12, 32, 'tail', C('F6B72E'), C('D9701C'), 1)]
    elif slug == 'panda': A += [('Orejas', 15, 12, 'ear', BLACK, BLACK, 2), ('Colita', 10, 10, 'knob', WHITE, WHITE, 1)]
    elif slug == 'tigre': A += [('Orejas', 14, 11, 'ear', ORG, C('FFE0C0'), 2), ('Cola', 12, 32, 'tail', ORG, BLACK, 1)]
    elif slug == 'elefante': A += [('Orejas grandes', 28, 30, 'ear_big', C('8D99AB'), C('F0B5C0'), 2), ('Colita', 8, 18, 'tail', C('A8B3C2'), C('6E7A8C'), 1)]
    elif slug == 'pirata': A += [('Espada', 12, 36, 'sword', GRY, GRY, 1), ('Parche (decoración)', 9, 9, 'knob', BLACK, BLACK, 1)]
    elif slug == 'robot': A += [('Antena', 12, 24, 'antenna', RED, RED, 1), ('Tornillos laterales', 9, 9, 'knob', C('C3CDD8'), C('8A94A6'), 2)]
    elif slug == 'princesa': A += [('Varita', 18, 30, 'star_wand', YEL, YEL, 1)]
    elif slug == 'hada': A += [('Alas', 30, 34, 'wing', C('BFE6FF'), C('E6F5FF'), 2), ('Varita', 18, 30, 'star_wand', YEL, YEL, 1)]
    elif slug == 'caballero': A += [('Penacho', 12, 26, 'plume', RED, RED, 1), ('Escudo', 24, 28, 'shield', RED, RED, 1)]
    elif slug == 'cohete': A += [('Aletas', 22, 30, 'fin', RED, RED, 3), ('Punta del cohete', 16, 20, 'spike', RED, RED, 1)]
    elif slug == 'auto': A += [('Ruedas', 16, 16, 'wheel', C('2A2F3A'), C('B8C2CF'), 4)]
    elif slug == 'oso': A += [('Orejas', 14, 12, 'ear', C('9A5B34'), C('D9A066'), 2), ('Colita', 10, 10, 'knob', C('9A5B34'), C('9A5B34'), 1)]
    elif slug == 'alien': A += [('Antenas', 10, 28, 'antenna', C('B79BEB'), C('B79BEB'), 2)]
    elif slug == 'vaquero': A += [('Estrella de sheriff', 14, 14, 'star_wand', YEL, YEL, 1)]
    elif slug == 'dino': A += [('Cresta', 12, 14, 'spike', C('2A7A3E'), C('2A7A3E'), 4), ('Cola', 14, 40, 'tail', GREEN, C('2A7A3E'), 1)]
    elif slug == 'mago': A += [('Varita', 18, 30, 'star_wand', YEL, YEL, 1)]
    elif slug == 'superheroe': A += [('Capa', 36, 46, 'cape', PUR, C('B79BEB'), 1, 'top')]
    elif slug == 'astronauta': A += [('Antena', 10, 22, 'antenna', RED, RED, 1)]
    elif slug == 'explorador': A += [('Binoculares (decoración)', 16, 10, 'knob', BLACK, BLACK, 1)]
    elif slug == 'mono': A += [('Orejas', 14, 14, 'ear', C('8B5A2B'), C('F2D3AE'), 2), ('Cola larga', 12, 46, 'tail', C('8B5A2B'), C('F2D3AE'), 1)]
    elif slug == 'fuego': A += [('Llamas', 16, 24, 'flame', RED, YEL, 3)]
    elif slug == 'barco': A += [('Mástil con bandera', 26, 44, 'flag', RED, RED, 1), ('Bandera chica', 20, 24, 'flag', YEL, YEL, 1)]
    elif slug == 'perro': A += [('Orejas caídas', 14, 22, 'ear_dog', C('9A6A3C'), C('9A6A3C'), 2), ('Cola', 12, 28, 'tail', WHITE, C('9A6A3C'), 1)]
    elif slug == 'castillo': A += [('Banderines', 18, 26, 'flag', RED, RED, 2)]
    return A

def hat_pieces(c, slug, spec):
    """devuelve lista de piezas (titulo, ancho, alto, fn(ox,oy))"""
    P = []
    def add(title, wh, fn): P.append((title, wh[0], wh[1], fn))
    if slug == 'vaquero':
        col = C('8B5A2B'); band = YEL
        add('Sombrero · copa', (66, 66), lambda ox, oy: lid(c, ox, oy, 43, 12, col, col, lambda c_, cl: rect(c_, cl['n'][0], cl['n'][1] + cl['n'][3] - 3, cl['n'][2], 3, band)))
        add('Sombrero · ala (recortar el centro)', (68, 74), lambda ox, oy: brim(c, ox, oy, 66, 43, col, band))
    elif slug == 'explorador':
        col = C('C9B27A'); band = BRN
        add('Sombrero · copa', (66, 66), lambda ox, oy: lid(c, ox, oy, 43, 12, col, col, lambda c_, cl: rect(c_, cl['n'][0], cl['n'][1] + cl['n'][3] - 3, cl['n'][2], 3, band)))
        add('Sombrero · ala', (68, 74), lambda ox, oy: brim(c, ox, oy, 64, 43, col, band))
    elif slug == 'pirata':
        add('Pañuelo pirata', (66, 66), lambda ox, oy: lid(c, ox, oy, 43, 12, RED, RED, lambda c_, cl: [ell(c_, cl['top'][0] + cl['top'][2]*fx, cl['top'][1] + cl['top'][3]*fy, 1.8, 1.8, WHITE) for fx, fy in ((.2, .2), (.5, .3), (.8, .2), (.3, .6), (.7, .6), (.5, .85), (.15, .85), (.85, .85))]))
        add('Nudo (pegar atrás)', (20, 12), lambda ox, oy: flat(c, ox, oy, 16, 10, 'spike', RED, RED))
    elif slug == 'mago':
        add('Sombrero · cono', (126, 70), lambda ox, oy: cone(c, ox, oy, 62, 172, BLUE, YEL, True))
        add('Sombrero · ala (recortar el centro)', (68, 74), lambda ox, oy: brim(c, ox, oy, 64, 43, BLUE, YEL))
    elif slug == 'caballero':
        add('Casco · tapa', (66, 66), lambda ox, oy: lid(c, ox, oy, 43, 12, C('9AA5B5'), C('B8C2CF')))
    elif slug == 'princesa':
        add('Corona', (176, 30), lambda ox, oy: crown_tube(c, ox, oy, 42, 8, 3, 8, YEL, RED))
    elif slug == 'castillo':
        add('Almenas (se pegan arriba)', (176, 30), lambda ox, oy: crown_tube(c, ox, oy, 42, 8, 3, 8, C('A9B1BC'), None, tri=False))
    elif slug == 'astronauta':
        def pack(ox, oy):
            def paint(k, r):
                rect(c, *r, C('D5DCE6'))
                if k == 'front': rect(c, r[0] + r[2]*.2, r[1] + r[3]*.2, r[2]*.6, r[3]*.3, C('9AA5B5')); ell(c, r[0] + r[2]*.35, r[1] + r[3]*.7, 1.4, 1.4, RED); ell(c, r[0] + r[2]*.65, r[1] + r[3]*.7, 1.4, 1.4, BLUE)
            return cross(c, ox, oy, 22, 10, 28, paint)
        add('Mochila espacial (caja)', (42, 76), pack)
    elif slug == 'superheroe':
        pass
    return P

def pack_pieces(c, pieces, x0=14, y0=24, xmax=196, ymax=282, gap=8):
    """acomoda piezas en filas"""
    x, y, rowh = x0, y0, 0
    for title, w, h, fn in pieces:
        if x + w > xmax and x > x0: x = x0; y += rowh + gap; rowh = 0
        fn(x, y)
        caption(c, x, y - 3, title, 3.2, True)
        x += w + gap; rowh = max(rowh, h + 4)
    return y + rowh

def page_body(c, name, slug, spec, n, total):
    """hoja A: cabeza (con cara IA), torso y extremidades"""
    c.saveState(); c.translate(0, PH*mm); c.scale(mm, -mm)
    hs = 42
    def hp(k, r):
        draw_face_cell(c, spec, k, r)
        if k == 'front': draw_img(c, face_img(slug), r)
    hw, hh = cross(c, 14, 12, hs, hs, hs, hp)
    long_rocket = slug == 'cohete'
    th = 68 if long_rocket else 34
    if not long_rocket:
        torso(c, 22, 12 + hh + 10, 32, 18, th, spec)
    ox = 148
    limb(c, ox, 18, 11, 30, spec.get('arm', WHITE), spec.get('arm_tip', SKIN), .28)
    limb(c, ox, 62, 11, 30, spec.get('arm', WHITE), spec.get('arm_tip', SKIN), .28)
    limb(c, ox, 108, 11, 26, spec.get('leg', WHITE), spec.get('leg_tip', BLACK), .3)
    limb(c, ox, 148, 11, 26, spec.get('leg', WHITE), spec.get('leg_tip', BLACK), .3)
    c.restoreState()
    c.setFillColorRGB(.1, .1, .1); c.setFont('Helvetica-Bold', 16); c.drawString(104*mm, (PH - 232)*mm, name)
    c.setFont('Helvetica', 7.5)
    lines = ['Hoja 1 de 2: cuerpo.', 'Línea negra continua: cortar.', 'Línea punteada: doblar hacia adentro.', 'Solapas grises: llevan el pegamento.', 'Cabeza: 1 · Torso: 1 · Brazos: 2 · Piernas: 2', 'Papel ilustración 150–200 g, sin escalar.']
    if long_rocket: lines.insert(1, 'El torso largo del cohete está en la hoja 2.')
    for i, t in enumerate(lines): c.drawString(104*mm, (PH - 239 - i*4.4)*mm, t)
    c.setFont('Helvetica-Bold', 8); c.drawRightString(200*mm, 10*mm, f'{n:02d} / {total}')
    c.showPage()

def page_acc(c, name, slug, spec, n, total):
    """hoja B: accesorios planos con solapa, sombrero 3D y piezas extra"""
    c.saveState(); c.translate(0, PH*mm); c.scale(mm, -mm)
    pieces = []
    if slug == 'cohete':
        pieces.append(('Torso largo (doble)', 18*2 + 32, 18*2 + 68*2, lambda ox, oy: torso(c, ox, oy, 32, 18, 68, spec)))
    pieces += hat_pieces(c, slug, spec)
    for A in acc_for(slug, spec):
        title, w, h, shape, col, col2, cnt = A[:7]; side = A[7] if len(A) > 7 else 'bottom'
        for k in range(cnt):
            t = f'{title}' + (f' ({k+1}/{cnt})' if cnt > 1 else '')
            pieces.append((t, max(w, 18) + 4, h + 12, (lambda ox, oy, w=w, h=h, shape=shape, col=col, col2=col2, side=side: flat(c, ox, oy + (7 if side == 'top' else 0), w, h, shape, col, col2, side))))
    pack_pieces(c, pieces)
    c.restoreState()
    c.setFillColorRGB(.1, .1, .1); c.setFont('Helvetica-Bold', 14); c.drawString(14*mm, (PH - 12)*mm, f'{name} · accesorios')
    c.setFont('Helvetica', 7.5)
    c.drawString(14*mm, 10*mm, 'Hoja 2 de 2: piezas con solapa gris. Pegá cada pieza por su solapa (línea punteada = doblez).')
    c.setFont('Helvetica-Bold', 8); c.drawRightString(200*mm, 10*mm, f'{n:02d} / {total}')
    c.showPage()

def build_v2(path):
    c = canvas.Canvas(path, pagesize=(PW*mm, PH*mm))
    c.setTitle('Moldes de papel — 24 personajes'); c.setAuthor('Mundo Papel')
    cover_page(c)
    for i, (name, slug, spec) in enumerate(CH, 1):
        spec = Spec(spec)
        for k in ('front', 'front_pre', 'side_fn', 'back_fn'): spec.pop(k, None)
        if slug not in SKIN_CHARS and slug in [f[:-4] for f in os.listdir(FACES)]:
            spec['head'] = border_color(slug)
        if slug in ('pirata', 'vaquero', 'explorador', 'mago'):
            spec['cover'] = ({'pirata': C('5A3418'), 'vaquero': C('5A3418'), 'explorador': C('5A3418'), 'mago': WHITE}[slug], 'hair')
        if slug == 'castillo': spec['cover'] = None; spec.pop('cover')
        page_body(c, name, slug, spec, i, len(CH))
        page_acc(c, name, slug, spec, i, len(CH))
    c.save()

if __name__ == '__main__':
    import sys; build_v2(sys.argv[1] if len(sys.argv) > 1 else 'MOLDES-CAT02.pdf')
