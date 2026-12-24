# Billetes, monedas, etiquetas de precio y carteles de tienda para jugar. Diseños 100% originales.
# El dinero es de fantasía («pesitos de juguete»): no imita ninguna moneda real.
import math
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

PW, PH = 210, 297
def C(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16)/255 for i in (0, 2, 4))
def fill(c, col): c.setFillColorRGB(*col)
def stroke(c, col, w=.4): c.setStrokeColorRGB(*col); c.setLineWidth(w*mm)
INK = C('2B2B2B'); WHITE = C('FFFFFF')

def mix(a, b, t): return tuple(a[i]*(1-t) + b[i]*t for i in range(3))
def rr(c, x, y, w, h, r, col=None, line=None, lw=.4):
    if col: fill(c, col)
    if line: stroke(c, line, lw)
    c.roundRect(x*mm, y*mm, w*mm, h*mm, r*mm, stroke=1 if line else 0, fill=1 if col else 0)
def circ(c, cx, cy, r, col=None, line=None, lw=.4):
    if col: fill(c, col)
    if line: stroke(c, line, lw)
    c.circle(cx*mm, cy*mm, r*mm, stroke=1 if line else 0, fill=1 if col else 0)
def poly(c, pts, col, line=None, lw=.3):
    p = c.beginPath(); p.moveTo(pts[0][0]*mm, pts[0][1]*mm)
    for q in pts[1:]: p.lineTo(q[0]*mm, q[1]*mm)
    p.close(); fill(c, col)
    if line: stroke(c, line, lw)
    c.drawPath(p, stroke=1 if line else 0, fill=1)
def text(c, x, y, s, size, col=INK, font='Helvetica-Bold', anchor='c'):
    fill(c, col); c.setFont(font, size)
    {'c': c.drawCentredString, 'l': c.drawString, 'r': c.drawRightString}[anchor](x*mm, y*mm, s)

# ---------- íconos de fruta (centro cx, cy; escala s en mm) ----------
def icon(c, name, cx, cy, s):
    if name == 'manzana':
        circ(c, cx - s*.22, cy, s*.5, C('E5484D')); circ(c, cx + s*.22, cy, s*.5, C('E5484D'))
        stroke(c, C('6B3E1E'), .6); c.line(cx*mm, (cy + s*.45)*mm, (cx + s*.05)*mm, (cy + s*.8)*mm)
        poly(c, [(cx + s*.08, cy + s*.7), (cx + s*.5, cy + s*.85), (cx + s*.3, cy + s*.5)], C('3DAA55'))
    elif name == 'banana':
        pts = []
        for k in range(0, 21):
            a = math.pi*(1.1 + .8*k/20); pts.append((cx + s*.7*math.cos(a), cy + s*.7*math.sin(a) + s*.6))
        for k in range(20, -1, -1):
            a = math.pi*(1.1 + .8*k/20); pts.append((cx + s*.45*math.cos(a), cy + s*.45*math.sin(a) + s*.6))
        poly(c, pts, C('F7D23F'), C('B8871A'), .3)
    elif name == 'zanahoria':
        poly(c, [(cx - s*.3, cy + s*.4), (cx + s*.3, cy + s*.4), (cx, cy - s*.8)], C('F28B30'), C('B8561A'), .3)
        for dx in (-.25, 0, .25): poly(c, [(cx + s*dx*.4, cy + s*.4), (cx + s*dx, cy + s*.95), (cx + s*dx*.4 + s*.12, cy + s*.4)], C('3DAA55'))
    elif name == 'frutilla':
        poly(c, [(cx - s*.5, cy + s*.35), (cx + s*.5, cy + s*.35), (cx, cy - s*.7)], C('E5484D'), C('B02A30'), .3)
        circ(c, cx - s*.25, cy + s*.35, s*.27, C('E5484D')); circ(c, cx + s*.25, cy + s*.35, s*.27, C('E5484D'))
        poly(c, [(cx - s*.35, cy + s*.6), (cx, cy + s*.4), (cx + s*.35, cy + s*.6), (cx, cy + s*.85)], C('3DAA55'))
        for dx, dy in ((-.2, .1), (.2, .1), (0, -.15), (-.1, .3), (.12, .3)): circ(c, cx + s*dx, cy + s*dy, s*.04, C('FFF0A0'))
    elif name == 'sandia':
        p = c.beginPath(); pts = [(cx + s*.8*math.cos(math.pi + math.pi*k/30), cy + s*.8*math.sin(math.pi + math.pi*k/30) + s*.4) for k in range(31)]
        poly(c, [(cx - s*.8, cy + s*.4)] + pts[::-1][:0] + pts + [(cx + s*.8, cy + s*.4)], C('3DAA55'))
        pts2 = [(cx + s*.66*math.cos(math.pi + math.pi*k/30), cy + s*.66*math.sin(math.pi + math.pi*k/30) + s*.4) for k in range(31)]
        poly(c, pts2 + [(cx + s*.66, cy + s*.4)], C('E5484D'))
        for dx, dy in ((-.3, .15), (0, .0), (.3, .15), (-.1, .3), (.15, .3)): circ(c, cx + s*dx, cy + s*(dy - .25), s*.05, BLACK if False else INK)
    elif name == 'cerezas':
        stroke(c, C('3DAA55'), .5); c.line((cx - s*.3)*mm, (cy - s*.1)*mm, (cx + s*.1)*mm, (cy + s*.8)*mm); c.line((cx + s*.3)*mm, (cy - s*.1)*mm, (cx + s*.1)*mm, (cy + s*.8)*mm)
        circ(c, cx - s*.32, cy - s*.35, s*.32, C('C8283A')); circ(c, cx + s*.32, cy - s*.35, s*.32, C('C8283A'))
        circ(c, cx - s*.42, cy - s*.25, s*.07, C('FFB0B8')); circ(c, cx + s*.22, cy - s*.25, s*.07, C('FFB0B8'))

# ---------- billetes ----------
DEN = [(1, 'UN PESITO', C('3DAA55'), 'manzana'), (5, 'CINCO PESITOS', C('F28B30'), 'zanahoria'), (10, 'DIEZ PESITOS', C('2F6FD6'), 'banana'),
       (20, 'VEINTE PESITOS', C('7A4CC2'), 'cerezas'), (50, 'CINCUENTA PESITOS', C('E5484D'), 'frutilla'), (100, 'CIEN PESITOS', C('1FA79B'), 'sandia')]
def bill(c, x, y, w, h, den, name, col, ic):
    light = mix(col, WHITE, .82); mid = mix(col, WHITE, .55)
    rr(c, x, y, w, h, 3, light, col, .8)
    rr(c, x + 2, y + 2, w - 4, h - 4, 2, None, mid, .35)
    # guilloche: ondas
    stroke(c, mid, .2)
    for k in range(7):
        p = c.beginPath()
        for i in range(0, 101):
            xx = x + 6 + (w - 12)*i/100; yy = y + h/2 + (k - 3)*2.6 + 2.2*math.sin(i/100*math.pi*6 + k*.7)
            (p.moveTo if i == 0 else p.lineTo)(xx*mm, yy*mm)
        c.drawPath(p, stroke=1, fill=0)
    circ(c, x + w/2, y + h/2, h*.3, WHITE, col, .7)
    icon(c, ic, x + w/2, y + h/2 - h*.05, h*.19)
    for cx in (x + 11, x + w - 11):
        circ(c, cx, y + h - 10, 6.5, col); text(c, cx, y + h - 12.2, str(den), 10 if den < 100 else 8.5, WHITE)
    text(c, x + w/2, y + h - 7, 'MUNDO PAPEL', 7, col)
    text(c, x + w/2, y + 6.5, name, 6.8, col)
    text(c, x + w/2, y + 3.4, 'BILLETE DE JUGUETE · SOLO PARA JUGAR', 4.2, mix(col, INK, .3), 'Helvetica')
    text(c, x + 5, y + 5, str(den), 8, col, anchor='l'); text(c, x + w - 5, y + 5, str(den), 8, col, anchor='r')

def pages_bills(c):
    bw, bh, gx, gy = 95, 48, 5, 3.5
    x0 = (PW - (2*bw + gx))/2; y0 = 297 - 14 - bh
    for pair in ((0, 1), (2, 3), (4, 5)):
        for row in range(5):
            for col_ in range(2):
                for k, di in enumerate(pair):
                    pass
        # cada página: 5 filas; fila 0-4: col izquierda = 1.ª denominación, derecha = 2.ª
        for row in range(5):
            for k, di in enumerate(pair):
                den, name, col, ic = DEN[di]
                bill(c, x0 + k*(bw + gx), y0 - row*(bh + gy), bw, bh, den, name, col, ic)
        text(c, PW/2, 7, f'Billetes de ${DEN[pair[0]][0]} y ${DEN[pair[1]][0]} · Cortá por el borde redondeado', 8, INK, 'Helvetica')
        c.showPage()

# ---------- monedas ----------
COINS = [(1, C('E0B04A'), C('B88A2A')), (5, C('C9D0D8'), C('8A94A6')), (10, C('D9894E'), C('A8602A'))]
def coin_front(c, cx, cy, r, den, col, dark):
    circ(c, cx, cy, r, col, dark, .6); circ(c, cx, cy, r - 2, None, dark, .3)
    for k in range(24):
        a = 2*math.pi*k/24; circ(c, cx + (r - 1)*math.cos(a), cy + (r - 1)*math.sin(a), .22, dark)
    text(c, cx, cy - 2.6, str(den), 11 if den < 10 else 9.5, dark)
def coin_back(c, cx, cy, r, col, dark):
    circ(c, cx, cy, r, col, dark, .6); circ(c, cx, cy, r - 2, None, dark, .3)
    star = []
    for k in range(10):
        a = -math.pi/2 + k*math.pi/5; rr_ = (r - 4)*(1 if k % 2 == 0 else .45); star.append((cx + rr_*math.cos(a), cy + rr_*math.sin(a)))
    poly(c, star, dark)
def page_coins(c):
    r = 11; step = 26; cols = 7
    x0 = (PW - cols*step)/2 + step/2; y0 = PH - 22 - r
    items = []
    for den, col, dark in COINS:
        for _ in range(11): items += [('f', den, col, dark), ('b', den, col, dark)]
    for i, (k, den, col, dark) in enumerate(items):
        cx = x0 + (i % cols)*step; cy = y0 - (i // cols)*step
        (coin_front(c, cx, cy, r, den, col, dark) if k == 'f' else coin_back(c, cx, cy, r, col, dark))
    text(c, PW/2, 10, 'Monedas de $1, $5 y $10 · Cada moneda son 2 discos (número y estrella): pegalos espalda con espalda', 8, INK, 'Helvetica')
    text(c, PW/2, PH - 12, 'MONEDAS DE JUGUETE', 14, INK)
    c.showPage()

# ---------- etiquetas de precio: cartelitos plegables al medio (se paran solos) ----------
def tent_tag(c, x, y, w, h, label, sub, col):
    """w x h mm; se dobla por la mitad. La mitad de arriba va girada 180° para que ambas caras se lean derechas al pararlo."""
    half = h/2; tint = mix(col, WHITE, .78); dark = mix(col, INK, .4)
    for k, (yy, rot) in enumerate(((y + half, True), (y, False))):        # panel superior (y+half) girado, inferior derecho
        rr(c, x, yy, w, half, 0, tint, None)
        cx, cy = x + w/2, yy + half/2
        c.saveState(); c.translate(cx*mm, cy*mm)
        if rot: c.rotate(180)
        # franja de color junto al borde libre (la base al pararlo) y carita de precio
        fill(c, col); c.rect(-w/2*mm, (-half/2)*mm, w*mm, 4.2*mm, stroke=0, fill=1)
        text(c, 0, -half/2 + 1.2, 'MUNDO PAPEL', 3.4, WHITE)
        rr(c, -w/2 + 3, -half/2 + 6.5, w - 6, half - 10.5, 2.5, WHITE, col, .5)
        size = (15 if sub else 18) if len(label) <= 3 else 15 if len(label) <= 4 else 10.5
        text(c, 0, -half/2 + 6.5 + (half - 10.5)/2 - size*.13 + (2.0 if sub else 0), label, size, dark)
        if sub: text(c, 0, -half/2 + 8.6, sub, 7.5, dark, 'Helvetica')
        c.restoreState()
    # contorno de corte y pliegue al medio
    rr(c, x, y, w, h, 2.2, None, INK, .45)
    stroke(c, (.35, .35, .35), .3); c.setDash(1.4*mm, 1.2*mm); c.line(x*mm, (y + half)*mm, (x + w)*mm, (y + half)*mm); c.setDash()

def page_tags(c):
    tw, th = 38, 48; cols = 4; gx, gy = 4, 3.5
    x0 = (PW - (cols*tw + (cols - 1)*gx))/2; y0 = PH - 26 - th
    pal = [C('F7B731'), C('5CB85C'), C('3B8EDB'), C('E8508F'), C('F28B30')]
    pages = [
        [('$1', ''), ('$2', ''), ('$3', ''), ('$5', ''), ('$8', ''), ('$10', ''), ('$12', ''), ('$15', ''), ('$20', ''), ('$25', ''),
         ('$30', ''), ('$40', ''), ('$50', ''), ('$60', ''), ('$80', ''), ('$100', ''), ('OFERTA', ''), ('2x1', ''), ('NUEVO', ''), ('FRESCO', '')],
        [('$1', 'c/u'), ('$2', 'c/u'), ('$3', 'c/u'), ('$5', 'c/u'), ('$10', 'c/u'), ('$15', 'c/u'), ('$20', 'c/u'), ('$30', 'c/u'),
         ('$5', 'el kilo'), ('$10', 'el kilo'), ('$15', 'el kilo'), ('$20', 'el kilo'), ('$25', 'el kilo'), ('$30', 'el kilo'), ('$40', 'el kilo'), ('$50', 'el kilo'),
         ('$1', ''), ('$2', ''), ('$5', ''), ('$10', '')]]
    for pi, items in enumerate(pages, 1):
        for i, (lab, sub) in enumerate(items):
            tent_tag(c, x0 + (i % cols)*(tw + gx), y0 - (i // cols)*(th + gy*1), tw, th, lab, sub, pal[i % 5])
        text(c, PW/2, PH - 12, f'ETIQUETAS DE PRECIO · hoja {pi} de {len(pages)}', 14, INK)
        text(c, PW/2, PH - 18.5, 'Cartelitos plegables: se paran solos sobre la mesa', 8.5, INK, 'Helvetica')
        text(c, PW/2, 10, 'Cortá por el contorno, doblá por la línea punteada del medio y apoyalo sobre sus dos bordes: se lee de los dos lados.', 7.8, INK, 'Helvetica')
        c.showPage()

def tent_sign(c, x, y, w, h, label, col):
    """cartel plegable al medio (w x h, mitad = h/2). La mitad de arriba va girada 180° para leerse derecha al pararlo."""
    half = h/2; dark = mix(col, INK, .45)
    rr(c, x, y, w, h, 4, col, None)
    for yy, rot in ((y + half, True), (y, False)):
        c.saveState(); c.translate((x + w/2)*mm, (yy + half/2)*mm)
        if rot: c.rotate(180)
        rr(c, -w/2 + 3, -half/2 + 3, w - 6, half - 6, 3, None, WHITE, .7)
        size = 46
        from reportlab.pdfbase.pdfmetrics import stringWidth
        while stringWidth(label, 'Helvetica-Bold', size) > (w - 18)*mm and size > 8: size -= 1
        fill(c, WHITE); c.setFont('Helvetica-Bold', size); c.drawCentredString(0, (-size*.13 + 1.2)*mm, label)
        fill(c, mix(col, WHITE, .65)); c.setFont('Helvetica', 6); c.drawCentredString(0, (-half/2 + 6)*mm, 'MUNDO PAPEL')
        c.restoreState()
    rr(c, x, y, w, h, 4, None, mix(col, INK, .5), .7)
    stroke(c, (.9, .9, .9), .35); c.setDash(1.4*mm, 1.2*mm); c.line(x*mm, (y + half)*mm, (x + w)*mm, (y + half)*mm); c.setDash()

def page_signs(c):
    labels = [('FRUTAS', C('E5484D')), ('VERDURAS', C('3DAA55')), ('PANADERÍA', C('D9894E')), ('HELADERÍA', C('F77FB5')),
              ('SUPERMERCADO', C('2F6FD6')), ('CAJA', C('7A4CC2')), ('ABIERTO', C('3DAA55')), ('CERRADO', C('E5484D')),
              ('COMIDITA', C('F28B30')), ('OFERTAS', C('F2A33A')), ('BIENVENIDOS', C('1FA79B')), ('¡GRACIAS!', C('E8508F'))]
    sw, sh = 95, 74; gx, gy = 5, 6
    x0 = (PW - (2*sw + gx))/2; y0 = PH - 30 - sh
    for pi in range(2):
        for i, (lab, col) in enumerate(labels[pi*6:(pi + 1)*6]):
            tent_sign(c, x0 + (i % 2)*(sw + gx), y0 - (i // 2)*(sh + gy), sw, sh, lab, col)
        text(c, PW/2, PH - 12, f'CARTELES PARA LA TIENDA · hoja {pi + 1} de 2', 14, INK)
        text(c, PW/2, PH - 18.5, 'Carteles plegables: se paran solos sobre la mesa', 8.5, INK, 'Helvetica')
        text(c, PW/2, 10, 'Cortá por el contorno, doblá por la línea punteada del medio y apoyalo sobre sus dos bordes: se lee de los dos lados.', 7.8, INK, 'Helvetica')
        c.showPage()

def cover(c):
    text(c, PW/2, PH - 40, 'TIENDITA DE PAPEL', 28, INK)
    text(c, PW/2, PH - 52, 'Dinero, etiquetas y carteles para jugar al súper, a la tienda y a la comidita', 11, INK, 'Helvetica')
    ys = PH - 80
    for l in ['Contenido:', '· 3 hojas de billetes ($1, $5, $10, $20, $50 y $100) — 5 de cada uno', '· 1 hoja de monedas ($1, $5 y $10) — 11 de cada una', '· 2 hojas con 40 cartelitos de precio plegables (se paran solos)', '· 2 hojas con 12 carteles de tienda plegables (se paran solos)', '',
              'Imprimí al 100% (sin ajustar a la página), en papel común o de 90–120 g.', 'Los pesitos son dinero de juguete y no se parecen a ninguna moneda real.', 'Las frutas, verduras y comidas de papel vienen en otro archivo.']:
        text(c, 25, ys, l, 11 if l != 'Contenido:' else 13, INK, 'Helvetica' if l != 'Contenido:' else 'Helvetica-Bold', 'l'); ys -= 8
    c.showPage()

def main(path):
    c = canvas.Canvas(path, pagesize=(PW*mm, PH*mm)); c.setTitle('Tiendita de papel — dinero, etiquetas y carteles'); c.setAuthor('Mundo Papel')
    cover(c); pages_bills(c); page_coins(c); page_tags(c); page_signs(c); c.save()

if __name__ == '__main__':
    import sys; main(sys.argv[1] if len(sys.argv) > 1 else 'TIENDITA-dinero-etiquetas-carteles.pdf')
