import sys, math
sys.path.insert(0,'.')
from lib import *
from data import *
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader

OUT='../casita-de-munecas-de-tela-patron.pdf'
IMG='/home/user/claude/OUTPUTS/imagenes-cuentos-de-tela/web/'
W,H=21.0,29.7
c=canvas.Canvas(OUT,pagesize=(P(W),P(H)))
c.setTitle('Casita de Muñecas de Tela · Patrón paso a paso'); c.setAuthor('Mundo Pequeños')
c.setSubject('Colección de Cuentos de Tela · Libro 1')
pg=[0]
BOOKMARKS=[]
def footer():
    c.setFont('T',8.5); c.setFillColor(GREY)
    c.drawCentredString(P(W/2),P(1.0),f'Colección de Cuentos de Tela · Casita de Muñecas · Mundo Pequeños · {pg[0]}')
def bg():
    c.setFillColor(CREAM); c.rect(0,0,P(W),P(H),stroke=0,fill=1)
def newpage(title=None,sub=None,outline=None,check=False):
    if pg[0]>0: c.showPage()
    pg[0]+=1; bg()
    if outline:
        c.bookmarkPage(f'p{pg[0]}'); c.addOutlineEntry(outline,f'p{pg[0]}',level=0)
    if title:
        c.setFillColor(BLUE); c.setFont('H',22); c.drawString(P(1.6),P(H-2.3),title)
        c.setStrokeColor(PINK); c.setLineWidth(2); c.line(P(1.6),P(H-2.65),P(5.6),P(H-2.65))
        if sub: text(c,1.6,H-3.0,15,sub,size=11.5,color=GREY)
    if check: check_square()
    footer()
def check_square():
    c.setStrokeColor(INK); c.setLineWidth(.8); c.setFillColor(white); c.rect(P(16.9),P(H-4.3),P(3.0),P(3.0),stroke=1,fill=1)
    c.setFont('TB',8); c.setFillColor(INK); c.drawCentredString(P(18.4),P(H-2.55),'3 cm')
    c.setFont('T',6.5); c.setFillColor(GREY); c.drawCentredString(P(18.4),P(H-3.1),'Medí este cuadrado:')
    c.drawCentredString(P(18.4),P(H-3.55),'debe medir 3 cm')
def chip(x,y,t,col=BLUE,w=None):
    w=w or (len(t)*0.19+0.8)
    c.setFillColor(col); c.roundRect(P(x),P(y),P(w),P(0.55),P(0.27),stroke=0,fill=1)
    c.setFillColor(white); c.setFont('TB',8.5); c.drawString(P(x+0.35),P(y+0.17),t)
def box_note(x,ytop,w,title,html,col=SOFTBLUE,edge=BLUE,size=10.5):
    # measure
    p=Paragraph(html,style(size)); _,h=p.wrapOn(c,P(w-0.9),P(60)); hh=h/cm+1.45
    c.setFillColor(col); c.setStrokeColor(edge); c.setLineWidth(1)
    c.roundRect(P(x),P(ytop-hh),P(w),P(hh),P(0.3),stroke=1,fill=1)
    c.setFillColor(edge); c.setFont('TB',size+0.5); c.drawString(P(x+0.45),P(ytop-0.75),title)
    p.drawOn(c,P(x+0.45),P(ytop-1.1)-h)
    return ytop-hh-0.3

# ---------- paginado de moldes ----------
def pattern_pages(sec_title,pieces,outline=None):
    items=sorted(pieces,key=lambda p:-p['g'].bounds[3])
    AX0,AX1,AY0=1.0,20.0,3.4; TOP=H-4.6
    pages=[]   # cada página: dict(shelves=[dict(y,h,x)], placed=[])
    def newpg():
        pages.append(dict(shelves=[],placed=[],ybot=TOP)); return pages[-1]
    newpg()
    for p in items:
        w,h=p['g'].bounds[2],p['g'].bounds[3]
        bw=max(w,3.8)+0.5; bh=h+1.35
        done=False
        for pgd in pages:
            for sh in pgd['shelves']:
                if sh['x']+bw<=AX1+0.01 and bh<=sh['h']+0.01:
                    pgd['placed'].append((p,sh['x'],sh['y']-sh['h']+1.35)); sh['x']+=bw; done=True; break
            if done: break
            if pgd['ybot']-bh>=AY0 and bw<=AX1-AX0+0.01:
                sh=dict(y=pgd['ybot'],h=bh,x=AX0+bw); pgd['shelves'].append(sh)
                pgd['placed'].append((p,AX0,pgd['ybot']-bh+1.35)); pgd['ybot']-=bh; done=True; break
        if not done:
            pgd=newpg(); sh=dict(y=pgd['ybot'],h=bh,x=AX0+bw); pgd['shelves'].append(sh)
            pgd['placed'].append((p,AX0,pgd['ybot']-bh+1.35)); pgd['ybot']-=bh
    pages=[q['placed'] for q in pages]
    for i,pl in enumerate(pages):
        newpage(f'Moldes · {sec_title}'.replace(' (cuerpo, pelo y ropa)','') + (f' ({i+1}/{len(pages)})' if len(pages)>1 else ''),
                'Imprimí en tamaño real (100 %), sin «ajustar a página».',outline=(f'Moldes · {sec_title}' if i==0 else None),check=True)
        for p,x0,y0 in pl:
            g=p['g']; draw_piece(c,g,x0,y0,seam=(p['kind']=='C'))
            c.setFillColor(INK); c.setFont('TB',10)
            w=g.bounds[2]
            c.drawString(P(x0),P(y0-0.5),f"{p['id']} · {p['name']}")
            c.setFont('T',8.5); c.setFillColor(GREY)
            q=p['qty']; txt=f"Cortá {q}" + (' (' + ('con margen' if p['kind']=='C' else 'sin margen') + ')')
            c.drawString(P(x0),P(y0-0.95),txt)
        # leyenda
        text(c,1.6,2.9,17.8,'Línea negra: cortar. Línea punteada gris: por dónde se cose (la pieza ya trae 0,5 cm de margen). «Sin margen»: se pega con entretela y se corta justo por la línea.',size=8.5,color=GREY)

def fabric_list(pieces):
    rows=[(p['id'],p['name'],p['qty'],p['tela'],p['note']) for p in pieces]
    return rows

# ---------- mapa ----------
def draw_map(x0,y0,sc,sec,pieces,labels=True,rulers=True):
    byid={p['id']:p for p in pieces}
    FW,FH=20.0,22.0
    c.saveState(); c.translate(P(x0),P(y0)); c.scale(sc,sc)
    # lomo
    c.setFillColor(HexColor('#efe3cc')); c.rect(P(-1),0,P(1),P(FH),stroke=0,fill=1)
    c.setFillColor(HexColor('#fffdf8')); c.setStrokeColor(INK); c.setLineWidth(1.1/sc)
    c.rect(0,0,P(FW),P(FH),stroke=1,fill=1)
    c.setStrokeColor(GREY); c.setLineWidth(.6/sc); c.setDash(3,2); c.line(P(-1),0,P(-1),P(FH)); c.setDash()
    c.saveState(); c.translate(P(-0.45),P(FH/2)); c.rotate(90); c.setFont('T',6/sc if False else 7); c.setFillColor(GREY); c.drawCentredString(0,0,'lomo (1 cm)'); c.restoreState()
    colors={'A':HexColor('#cfe0f4'),'C':HexColor('#f8d6df')}
    for pid,(px,py) in MAP[sec]:
        p=byid[pid]; g=p['g']
        draw_poly(c,g,px,py,fill=colors[p['kind']],stroke=BLUE if p['kind']=='A' else PINK,lw=1.0/sc)
        if labels:
            cx,cy=g.centroid.x+px,g.centroid.y+py
            c.setFillColor(INK); c.setFont('TB',8/sc*0.88 if sc<1 else 8)
            c.drawCentredString(P(cx),P(cy)-3,pid)
    if rulers:
        c.setFont('T',7); c.setFillColor(GREY); c.setStrokeColor(GREY); c.setLineWidth(.5/sc)
        for k in range(0,21):
            L=0.35 if k%2==0 else 0.2
            c.line(P(k),P(-0.05),P(k),P(-0.05-L)); 
            if k%2==0: c.drawCentredString(P(k),P(-0.9),str(k))
        for k in range(0,23):
            L=0.35 if k%2==0 else 0.2
            c.line(P(20.05),P(k),P(20.05+L),P(k))
            if k%2==0: c.drawString(P(20.5),P(k)-2,str(k))
    c.restoreState()

def map_page(title,sec,pieces,outline):
    newpage(title,'Así se acomodan las piezas. Las reglas están en centímetros reales.',outline=outline)
    sc=0.88
    draw_map(1.6,4.6,sc,sec,pieces)
    chip(1.6,H-4.4,'Azul: se pega y se pespuntea',BLUE,5.2)
    chip(7.0,H-4.4,'Rosa: se cose y se rellena',PINK,4.8)
    text(c,1.6,3.4,18,'Mapa al 88 % del tamaño real. Los números son los códigos de los moldes. La línea cero de las reglas es el borde izquierdo de tu página, justo donde termina el lomo.',size=9.5,color=GREY)

def materials_table(y,pieces):
    # tabla de piezas
    rows=[('Molde','Qué es','Cant.','Tela')]
    x=[1.6,3.6,10.4,12.0]
    c.setFillColor(BLUE); c.roundRect(P(1.4),P(y-0.7),P(18.2),P(0.7),P(0.2),stroke=0,fill=1)
    c.setFillColor(white); c.setFont('TB',9.5)
    for xx,t in zip(x,rows[0]): c.drawString(P(xx),P(y-0.48),t)
    y-=0.7
    c.setFont('T',9.5)
    for i,p in enumerate(pieces):
        if i%2==0:
            c.setFillColor(HexColor('#f2ead9')); c.rect(P(1.4),P(y-0.62),P(18.2),P(0.62),stroke=0,fill=1)
        c.setFillColor(INK); c.setFont('TB',9.5); c.drawString(P(x[0]),P(y-0.42),p['id'])
        c.setFont('T',9.5); c.drawString(P(x[1]),P(y-0.42),p['name'])
        c.drawString(P(x[2]),P(y-0.42),str(p['qty'])); 
        t=p['tela']
        while pdfmetrics.stringWidth(t,'T',9.5)>P(7.5): t=t[:-2]
        c.drawString(P(x[3]),P(y-0.42),t if t==p['tela'] else t+'…')
        y-=0.62
    return y

# ======================================================================
# 1. PORTADA
# ======================================================================
newpage(outline='Portada')
c.setFillColor(BLUE); c.rect(0,P(H-7.6),P(W),P(7.6),stroke=0,fill=1)
c.setFillColor(HexColor('#f6dfe5')); c.setFont('TB',11); c.drawCentredString(P(W/2),P(H-1.8),'COLECCIÓN DE CUENTOS DE TELA  ·  LIBRO 1')
c.setFillColor(white); c.setFont('H',38); c.drawCentredString(P(W/2),P(H-4.0),'Casita de Muñecas')
c.drawCentredString(P(W/2),P(H-5.6),'de Tela')
c.setFont('T',13.5); c.drawCentredString(P(W/2),P(H-6.8),'Un libro para coser, jugar y regalar · con muñeca nena y muñeco nene')
c.drawImage(ImageReader(IMG+'04-casita-tapa-con-munecos.jpg'),P(4.2),P(5.6),P(12.6),P(12.6),preserveAspectRatio=True)
c.setFillColor(INK); c.setFont('H',15); c.drawCentredString(P(W/2),P(4.3),'Patrón paso a paso con moldes a tamaño real')
c.setFillColor(GREY); c.setFont('T',11); c.drawCentredString(P(W/2),P(3.5),'Se cose a máquina, a mano o se pega · Para imprimir en A4 o Carta')
c.setFillColor(PINK); c.setFont('TB',13); c.drawCentredString(P(W/2),P(2.4),'Mundo Pequeños')
footer()

# ======================================================================
# 2. BIENVENIDA
# ======================================================================
newpage('¡Bienvenida!','Qué vas a hacer y cómo recorrer este libro',outline='Bienvenida')
y=H-4.0
y=text(c,1.6,y,17.8,'Gracias por elegir este patrón. Con él vas a coser un <b>libro de tela con una casita de muñecas</b> adentro: una tapa con puerta y ventana, seis ambientes para jugar (dormitorio, baño, living, comedor, cuarto de hobbies y placard) y <b>dos muñecos</b> que se visten y se duermen en su camita.',size=12.5)-0.4
y=text(c,1.6,y,17.8,'Está pensado para que lo puedas hacer aunque nunca hayas cosido un libro de tela. Cada pieza tiene su molde, cada ambiente tiene su mapa y cada paso está explicado con palabras simples. Andá de a poco: un ambiente por tarde es un buen ritmo.',size=12.5)-0.5
c.drawImage(ImageReader(IMG+'05-casita-exterior-abierta.jpg'),P(11.3),P(11.0),P(8.4),P(8.4),preserveAspectRatio=True)
c.drawImage(ImageReader(IMG+'06-casita-interior-habitaciones.jpg'),P(11.3),P(2.4),P(8.4),P(8.4),preserveAspectRatio=True)
y0=y
chip(1.6,y0-0.5,'LO QUE VAS A TENER AL FINAL',PINK,6.6)
y=y0-1.2
y=bullets(c,1.6,y,9.2,['Un libro de <b>20 × 22 cm</b> que se cierra con una cinta.','Tapa con puerta arqueada, ventana de 4 vidrios y maceta.','<b>6 ambientes</b> con muebles y detalles de tela.','Una <b>muñeca nena</b> y un <b>muñeco nene</b> de 15 cm, con ropita.'],size=11.5)-0.3
chip(1.6,y-0.2,'CÓMO USAR ESTE LIBRO',BLUE,4.8)
y-=1.0
y=bullets(c,1.6,y,9.2,['<b>Páginas 4 a 6:</b> materiales, impresión y técnicas.','<b>Muñecos:</b> se cosen primero (así los probás en cada ambiente).','<b>Tapa y ambientes:</b> lista de piezas, moldes, mapa y paso a paso.','<b>Armado final:</b> unir todo y cerrar el libro.'],size=11.5)-0.3
box_note(1.6,y,9.2,'Tiempo estimado','Muñecos: 3 a 4 horas · Tapa: 2 horas · Cada ambiente: 2 a 3 horas · Armado final: 2 horas. Con máquina es más rápido; a mano lleva el doble, pero queda igual de lindo.')

# ======================================================================
# 3. MATERIALES
# ======================================================================
newpage('Qué necesitás','Todo se consigue en una mercería o sale de tus retazos y ropa vieja',outline='Materiales')
y=H-4.0
chip(1.6,y-0.2,'TELAS',PINK,2.4); y-=0.9
y=bullets(c,1.6,y,17.6,[
 '<b>Tapa y forro:</b> 50 cm de lino o algodón grueso (para afuera) y 50 cm de algodón liso (para adentro).',
 '<b>Base de las 6 páginas:</b> 50 cm de lino o algodón grueso, en crudo, beige o rosa suave (podés mezclar colores).',
 '<b>Piel de los muñecos:</b> 25 × 40 cm de lino o algodón color piel.',
 '<b>Retazos para los muebles:</b> algodones estampados (florcitas, lunares, vichy, rayas), jean o gabardina, corderoy, felpa o toalla, voile liviano. Con unos 1,5 m² en total alcanza; sirve la ropa vieja.',
 '<b>Fieltro</b> en verde, marrón, mostaza, beige, celeste y rojo (una plancha de cada uno).'],size=11)-0.2
chip(1.6,y-0.2,'OTROS MATERIALES',PINK,4.0); y-=0.9
y=bullets(c,1.6,y,17.6,[
 '<b>Entretela fusible doble faz</b> (la que se pega con plancha): 1,5 m.',
 '<b>Entretela termoadhesiva</b> o guata fina para darle cuerpo a las páginas: 1,2 m.',
 '<b>Relleno</b> siliconado: 100 g. Hilo del color de cada tela y hilo de bordar (marrón y negro).',
 '<b>Cinta</b> de raso de 1 cm: 1 m (cierre del libro y moños). <b>Cordón</b> fino: 30 cm. <b>Puntilla</b> de algodón: 30 cm.',
 '<b>Botones</b> (8 chicos y 1 mediano), abrojo (velcro) de 20 cm, cola vinílica o cola para tela.'],size=11)-0.2
chip(1.6,y-0.2,'HERRAMIENTAS',PINK,3.3); y-=0.9
y=bullets(c,1.6,y,17.6,[
 'Tijera para tela y tijera chica, alfileres, agujas, regla, lápiz o tiza para tela.',
 'Plancha, un palito de brochette (para dar vuelta las partes finitas) y pinzas o broches.',
 '<b>Máquina de coser</b>: ayuda, pero no es obligatoria. Toda la casita se puede coser a mano con punto atrás.'],size=11)-0.3
box_note(1.6,y,17.8,'Un consejo antes de comprar','Si recién empezás, comprá primero lo básico (tela de base, entretela, fieltro y relleno) y usá retazos para los muebles. Así probás sin gastar de más, y cada mueble puede tener la tela que tengas en casa.',col=SOFTPINK,edge=PINK)

# ======================================================================
# 4. IMPRESIÓN
# ======================================================================
newpage('Cómo imprimir y usar los moldes',None,outline='Impresión',check=True)
y=H-3.2
y=numbered(c,1.6,y,14.8,[
 'Abrí el PDF y elegí <b>Imprimir</b>. En «Escala» marcá <b>«Tamaño real» o «100 %»</b>. No uses «Ajustar a página».',
 'Imprimí una sola hoja y <b>medí el cuadrado de 3 cm</b> que está arriba a la derecha. Si mide 3 cm justos, seguí; si no, revisá la escala.',
 'Servís en <b>A4 o Carta</b>: los moldes entran en ambos tamaños, sin tocar los bordes.',
 'Recortá cada molde por la línea negra. Los moldes <b>«con margen»</b> ya incluyen 0,5 cm para la costura (línea punteada). Los <b>«sin margen»</b> se cortan justo por la línea y se pegan.',
 'Pasá el molde a la tela con lápiz o tiza. Si la pieza es de las lisas, podés calcar sobre el papel de la entretela.'],size=11.5)-0.3
y=box_note(1.6,y,17.8,'Los códigos','Cada molde tiene un código: <b>M</b> = muñecos, <b>T</b> = tapa, <b>D</b> = dormitorio, <b>B</b> = baño, <b>L</b> = living, <b>C</b> = comedor, <b>H</b> = hobbies, <b>P</b> = placard. El mismo código aparece en la lista de piezas, en el mapa y en el paso a paso.')
y=box_note(1.6,y,17.8,'Cantidades','Debajo de cada molde dice «Cortá 2» o «Cortá 4». Eso significa cuántas piezas necesitás de esa forma. Si una pieza es simétrica, dala vuelta para cortar la segunda.',col=SOFTPINK,edge=PINK)

# ======================================================================
# 5-6. TÉCNICAS
# ======================================================================
def fig_label(x,y,t):
    c.setFont('TB',9); c.setFillColor(BLUE); c.drawString(P(x),P(y),t)
def tech_page():
    newpage('Las técnicas que vas a usar','Son pocas y se repiten en toda la casita. Volvé acá cuando una te dé duda.',outline='Técnicas')
    y=H-4.2
    # A aplique
    fig_label(1.6,y,'A · Aplique con entretela fusible')
    c.setFillColor(HexColor('#fffdf8')); c.setStrokeColor(GREY); c.rect(P(14.2),P(y-4.2),P(5.4),P(4.2),stroke=1,fill=1)
    draw_poly(c,arch(2.4,3.0),15.0,y-3.8,fill=HexColor('#cfe0f4'),stroke=BLUE,lw=1.2)
    draw_poly(c,arch(2.4,3.0).buffer(-0.15),15.0+0.15,y-3.8+0.15,stroke=INK,lw=.8,dash=(2,1.5))
    draw_poly(c,rpoly(1.8,1.8,0.3),17.7,y-3.8,fill=HexColor('#f8d6df'),stroke=PINK,lw=1.2)
    yy=numbered(c,1.6,y-0.4,12.2,[
     'Planchá la entretela fusible (lado rugoso) sobre el <b>revés</b> de la tela, 5 segundos y sin vapor.',
     'Marcá el molde y cortá justo por la línea. Despegá el papel.',
     'Apoyá la pieza sobre la página con el derecho hacia arriba y planchá 10 segundos.',
     'Terminá con un <b>pespunte</b> (técnica B) a 2 mm del borde, para que no se despegue nunca.'],size=10.5,gap=0.18)
    y=min(yy,y-4.4)-0.3
    fig_label(1.6,y,'B · Pespunte de borde')
    c.setFillColor(HexColor('#fffdf8')); c.setStrokeColor(GREY); c.rect(P(14.2),P(y-3.6),P(5.4),P(3.6),stroke=1,fill=1)
    draw_poly(c,rpoly(4.2,2.6,0.5),14.8,y-3.1,fill=HexColor('#cfe0f4'),stroke=BLUE,lw=1.2)
    draw_poly(c,rpoly(4.2,2.6,0.5).buffer(-0.2),14.8+0.2,y-3.1+0.2,stroke=INK,lw=.9,dash=(2.5,1.5))
    yy=bullets(c,1.6,y-0.4,12.2,['A máquina: puntada recta de largo 3 y a <b>2 mm del borde</b>, dando una vuelta completa. Si querés un borde más vistoso, usá puntada zigzag angosta.','A mano: <b>punto atrás</b> (técnica E) con hilo doble.','Girá la tela con la aguja clavada para doblar las esquinas sin cortar el hilo.'],size=10.5)
    y=min(yy,y-3.8)-0.3
    fig_label(1.6,y,'C · Coser, dar vuelta y rellenar')
    c.setFillColor(HexColor('#fffdf8')); c.setStrokeColor(GREY); c.rect(P(14.2),P(y-3.6),P(5.4),P(3.6),stroke=1,fill=1)
    g=rpoly(3.8,2.6,0.5); draw_poly(c,g,14.7,y-3.1,fill=HexColor('#f8d6df'),stroke=PINK,lw=1.2)
    draw_poly(c,g.buffer(-0.3),15.0,y-2.8,stroke=INK,lw=.9,dash=(2.5,1.5))
    c.setStrokeColor(HexColor('#fffdf8')); c.setLineWidth(3); c.line(P(16.0),P(y-2.8),P(17.4),P(y-2.8)); c.setFont('TB',7); c.setFillColor(INK); c.drawCentredString(P(16.7),P(y-2.55),'abierto')
    yy=numbered(c,1.6,y-0.4,12.2,[
     'Poné las dos piezas con los <b>derechos enfrentados</b> y sujetalas con alfileres.',
     'Cosé por la línea punteada y dejá un tramo abierto (el que indica cada paso). Hacé 2 puntadas de remate en los extremos.',
     'Hacé <b>cortecitos en las curvas</b> (sin tocar la costura) para que se acomoden al dar vuelta.',
     'Dalo vuelta por la abertura, ayudándote con un palito, y planchá.',
     'Rellená de a pocos, empujando hasta las puntas. Cerrá con <b>puntada escondida</b> (técnica D).'],size=10.5,gap=0.16)
    return
tech_page()
newpage('Las técnicas (2)',None,outline=None)
y=H-3.4
fig_label(1.6,y,'D · Puntada escondida (para cerrar sin que se note)')
c.setFillColor(HexColor('#fffdf8')); c.setStrokeColor(GREY); c.rect(P(14.2),P(y-3.6),P(5.4),P(3.6),stroke=1,fill=1)
c.setStrokeColor(HexColor('#cfe0f4')); c.setLineWidth(6); c.line(P(14.6),P(y-1.0),P(19.2),P(y-1.0)); c.line(P(14.6),P(y-2.2),P(19.2),P(y-2.2))
c.setStrokeColor(INK); c.setLineWidth(.8)
for i in range(6):
    xx=14.9+i*0.75; c.line(P(xx),P(y-1.0),P(xx+0.4),P(y-2.2))
yy=numbered(c,1.6,y-0.4,12.2,['Doblá hacia adentro el margen de los dos bordes que quedaron abiertos.','Pasá la aguja por el doblez de un lado y salí por el doblez del lado opuesto, <b>enfrentada</b>, en tramos de 3 mm.','Tirá suavecito del hilo: la costura se cierra y desaparece. Rematá con un nudito escondido.'],size=10.5,gap=0.16)
y=min(yy,y-3.8)-0.3
fig_label(1.6,y,'E · Punto atrás (costura fuerte a mano)')
c.setFillColor(HexColor('#fffdf8')); c.setStrokeColor(GREY); c.rect(P(14.2),P(y-3.0),P(5.4),P(3.0),stroke=1,fill=1)
c.setStrokeColor(INK); c.setLineWidth(1.8)
for i in range(6): c.line(P(14.7+i*0.8),P(y-1.5),P(14.7+i*0.8+0.7),P(y-1.5))
yy=numbered(c,1.6,y-0.4,12.2,['Salí con la aguja y volvé un paso <b>hacia atrás</b>, clavando en el final de la puntada anterior.','Avanzá el doble y repetí. Queda una línea continua, firme como la de la máquina.'],size=10.5,gap=0.16)
y=min(yy,y-3.2)-0.3
fig_label(1.6,y,'F · Nudo francés (ojos) y sonrisa')
c.setFillColor(HexColor('#fffdf8')); c.setStrokeColor(GREY); c.rect(P(14.2),P(y-3.0),P(5.4),P(3.0),stroke=1,fill=1)
c.setFillColor(INK); c.circle(P(15.7),P(y-1.4),P(0.17),stroke=0,fill=1); c.circle(P(17.7),P(y-1.4),P(0.17),stroke=0,fill=1)
c.setStrokeColor(INK); c.setLineWidth(1.2); p=c.beginPath(); p.moveTo(P(16.1),P(y-2.2)); p.curveTo(P(16.5),P(y-2.6),P(17.1),P(y-2.6),P(17.4),P(y-2.2)); c.drawPath(p,stroke=1,fill=0)
yy=numbered(c,1.6,y-0.4,12.2,['Con hilo de bordar de 2 hebras, salí por donde va el ojo, enrollá el hilo 2 veces alrededor de la aguja y volvé a clavar al lado, tirando firme.','La sonrisa es una línea curva de <b>punto atrás</b> chiquito, de 1,4 cm de ancho.'],size=10.5,gap=0.16)
y=min(yy,y-3.2)-0.3
fig_label(1.6,y,'G · Bolsillo y botón')
yy=bullets(c,1.6,y-0.4,17.6,['<b>Bolsillo:</b> doblá 1 cm hacia el revés en el borde de arriba y cosé. Pegá la pieza sobre la página y pespuntea solo los costados y la base: el borde de arriba queda libre.','<b>Botón:</b> cosé con 6 puntadas pasando el hilo por los dos agujeros, y dá unas vueltas de hilo por debajo para hacer el piecito. Rematá por atrás.','<b>Abrojo (velcro):</b> el lado áspero va en la página y el suave en la pieza. Pespuntealo por los cuatro lados.'],size=10.5)

# ======================================================================
# 7. MUÑECOS
# ======================================================================
newpage('Los muñecos','Una nena y un nene de 15 cm para vivir en la casita',outline='Muñecos')
c.drawImage(ImageReader(IMG+'04-casita-tapa-con-munecos.jpg'),P(11.0),P(H-14.0),P(8.8),P(8.8),preserveAspectRatio=True)
y=H-4.0
y=text(c,1.6,y,9,'Los dos muñecos usan <b>el mismo cuerpo</b>: lo que cambia es el pelo y la ropa. Ambos miden <b>15 cm</b> y entran en la camita-bolsillo del dormitorio.',size=12)-0.4
chip(1.6,y-0.2,'MATERIALES (PARA LOS DOS)',PINK,6.0); y-=0.9
y=bullets(c,1.6,y,9.0,['Lino o algodón color piel: 25 × 40 cm.','Fieltro marrón (nena) y marrón oscuro (nene).','Retazo celeste con lunares (vestido), blanco (cuello), celeste liso o felpa (remera) y jean (short).','Relleno siliconado, hilo de bordar marrón y negro, 2 moños de cinta celeste de 15 cm.'],size=11)-0.3
y=H-14.9
chip(1.6,y-0.2,'PIEZAS',BLUE,2.0); y-=0.4
y=materials_table(y,DOLL)-0.4
box_note(1.6,y,17.8,'Cosido a mano o a máquina','Las partes de los muñecos son chiquitas: coser a mano con punto atrás da más control. Si usás máquina, bajá la velocidad y hacé puntadas cortas (2 mm).',col=SOFTPINK,edge=PINK)
pattern_pages('Muñecos (cuerpo, pelo y ropa)',DOLL,outline='Moldes · Muñecos')

# cara
newpage('La carita',None,outline=None)
text(c,1.6,H-3.0,17.8,'Bordá la cara <b>antes</b> de coser el cuerpo: es mucho más fácil con la tela abierta. Esta guía está a tamaño real (la cabeza mide 5,6 cm).',size=11.5)
hx,hy=7.2,16.2
draw_poly(c,ell(5.6,5.6),hx,hy,fill=HexColor('#f3dcc2'),stroke=INK,lw=1.2)
ccx,ccy=hx+2.8,hy+2.8
c.setStrokeColor(PINK); c.setFillColor(HexColor('#f1a7b8'))
for dx in (-1.85,1.85): c.circle(P(ccx+dx),P(ccy-0.85),P(0.32),stroke=0,fill=1)
c.setFillColor(INK)
for dx in (-1.1,1.1): c.circle(P(ccx+dx),P(ccy+0.05),P(0.11),stroke=0,fill=1)
c.setStrokeColor(INK); c.setLineWidth(1.2); p=c.beginPath(); p.moveTo(P(ccx-0.7),P(ccy-1.2)); p.curveTo(P(ccx-0.3),P(ccy-1.65),P(ccx+0.3),P(ccy-1.65),P(ccx+0.7),P(ccy-1.2)); c.drawPath(p,stroke=1,fill=0)
c.setStrokeColor(GREY); c.setLineWidth(.4); c.setDash(2,2); c.line(P(ccx),P(hy),P(ccx),P(hy+5.6)); c.line(P(hx),P(ccy),P(hx+5.6),P(ccy)); c.setDash()
y=hy-0.8
y=bullets(c,2.0,y,17,['<b>Ojos:</b> dos nudos franceses con hilo negro (técnica F), separados 2,2 cm, justo en la mitad de la cabeza.','<b>Sonrisa:</b> una curva chiquita de punto atrás, 1,4 cm de ancho, a 1,2 cm debajo de los ojos.','<b>Mejillas:</b> dos círculos de colorete o de punto relleno en rosa, a 1,85 cm de los costados y 0,85 por debajo de los ojos.','Para el <b>nene</b>, hacé los mismos ojos y la misma sonrisa; en la nena podés agregar dos pestañitas de 3 mm.'],size=11)

def doll_fig(kind,x,y,s,label):
    g=scale(doll_body(),s,s,origin=(0,0)); skin=HexColor('#f3dcc2')
    cw=4.2; ch=g.bounds[3]+1.5
    c.setFillColor(HexColor('#fffdf8')); c.setStrokeColor(GREY); c.setLineWidth(.6)
    c.roundRect(P(x-0.4),P(y-0.9),P(cw),P(ch),P(0.2),stroke=1,fill=1)
    ox=x+(cw-0.8-g.bounds[2])/2
    if kind=='sew':
        draw_poly(c,g,ox+0.25,y+0.15,fill=HexColor('#e8cfae'),stroke=GREY,lw=.8)
    draw_poly(c,g,ox,y,fill=skin,stroke=INK,lw=1.0)
    if kind in('sew','turn','stuff'):
        draw_poly(c,g.buffer(-0.5*s),ox,y,stroke=PINK,lw=.9,dash=(2,2))
    if kind=='sew':
        c.setFont('TB',7); c.setFillColor(PINK); c.drawString(P(ox+g.bounds[2]+0.1),P(y+2.0*s),'abierto')
    if kind=='stuff':
        c.setFillColor(white); c.setStrokeColor(GREY)
        for (px,py) in [(2.5,12),(2.5,10.3),(1.2,2.5),(3.8,2.5),(2.5,6.5),(2.5,8)]:
            c.circle(P(ox+px*s),P(y+py*s),P(0.12),stroke=1,fill=1)
    c.setFont('TB',8.5); c.setFillColor(BLUE); c.drawString(P(x-0.1),P(y-0.55),label)
def muñeco_steps():
    newpage('Muñecos · paso a paso','Hacé primero el cuerpo y los brazos, después el pelo y al final la ropa.',outline='Muñecos · paso a paso')
    # figuras
    fy=H-12.0
    doll_fig('cut',2.0,fy,0.5,'1 · Cortar'); doll_fig('sew',6.5,fy,0.5,'2 · Coser'); doll_fig('turn',11.0,fy,0.5,'3 · Dar vuelta'); doll_fig('stuff',15.5,fy,0.5,'4 · Rellenar')
    y=fy-1.5
    y=numbered(c,1.6,y,17.8,[
     '<b>Cortá</b> el cuerpo (M1) dos veces y los brazos (M2) cuatro veces, en tela color piel.',
     '<b>Brazos:</b> cosé de a dos (derechos enfrentados) por la línea punteada y dejá abierto el borde de arriba. Hacé cortecitos en las curvas, dalos vuelta con el palito y rellená hasta 1 cm del borde.',
     '<b>Cara:</b> bordá ojos, sonrisa y mejillas en el frente del cuerpo (página anterior).',
     '<b>Pelo de la nena:</b> pegá el gorro de pelo M3 sobre la cabeza, con el borde de abajo bien pegado al borde de la tela, y pespuntealo. <b>Pelo del nene:</b> hacé lo mismo con M5, de modo que quede un poquito de flequillo sobre la frente.',
     '<b>Coletas (solo nena):</b> cosé de a dos las piezas M4, dalas vuelta y rellenalas. Colocalas a los costados de la cabeza, sobre el frente, con el lado redondo hacia abajo, y cosé por el borde de arriba.',
     '<b>Armado:</b> poné los brazos sobre el frente, con la parte abierta hacia afuera y los pulgares hacia arriba. Tapá con la espalda (derechos enfrentados). Alfilerá.',
     'Cosé todo el contorno con 0,5 cm de margen. Dejá una <b>abertura de 3 cm en un costado de la cintura</b>.',
     'Dalo vuelta por la abertura, rellená (la cabeza bien firme, el cuerpo suave y las piernas firmes) y cerrá con puntada escondida.'],size=10.5,gap=0.14)
muñeco_steps()
newpage('La ropa de los muñecos','Se cose chiquita, pero es muy rápida',outline='La ropa')
y=H-4.0
chip(1.6,y-0.2,'VESTIDO DE LA NENA',PINK,4.5); y-=0.8
y=numbered(c,1.6,y,17.8,[
 '<b>Cuello:</b> cosé los dos M7 enfrentados por el borde curvo de afuera. Cortá los curvos, dalos vuelta y planchá.',
 'Con los derechos enfrentados, cosé los hombros de los dos M6. Abrí los márgenes.',
 'Poné el cuello sobre el escote del frente, con el derecho hacia arriba, y cosé a 0,3 cm del borde.',
 'Doblá el margen de las sisas y el escote hacia adentro y pespuntealo. Cosé los costados, dobladillá el borde de abajo y probalo.',
 'Para cerrar el vestido por atrás, coseles un botón o un trocito de abrojo.'],size=10.5,gap=0.14)-0.3
chip(1.6,y-0.2,'REMERA Y SHORT DEL NENE',BLUE,6.0); y-=0.8
y=numbered(c,1.6,y,17.8,[
 '<b>Remera:</b> cosé los hombros de los dos M8 con los derechos enfrentados. Dobladillá el escote y los bordes de las mangas.',
 'Cosé los costados y las mangas de una sola vez, de la manga a la cintura. Dobladillá abajo y dala vuelta.',
 '<b>Short:</b> cosé el centro de los dos M9 (entrepierna) y después los costados. Doblá 0,5 cm en la cintura y dobladillá las piernas.',
 'Si querés, agregá un botón o un moño de cinta celeste en la cintura.'],size=10.5,gap=0.14)-0.3
box_note(1.6,y,17.8,'Los moños de la nena','Cortá dos trocitos de cinta celeste de 15 cm, atá un moño en la base de cada coleta y cosé un par de puntadas por atrás para que no se desate.',col=SOFTPINK,edge=PINK)

# ======================================================================
# 8. TAPA, HOJAS Y AMBIENTES
# ======================================================================
def ambiente(code,title,sub,intro,materials,steps,pieces,note=None):
    newpage(title,sub,outline=title)
    y=H-4.0
    y=text(c,1.6,y,17.8,intro,size=12)-0.4
    chip(1.6,y-0.2,'PIEZAS DE ESTE AMBIENTE',BLUE,6.0); y-=0.9
    y=materials_table(y,pieces)-0.4
    if materials:
        chip(1.6,y-0.2,'ADEMÁS NECESITÁS',PINK,3.9); y-=0.9
        y=bullets(c,1.6,y,17.6,materials,size=10.5)-0.2
    if note: y=box_note(1.6,y,17.8,note[0],note[1])
    pattern_pages(title,pieces,outline=f'Moldes · {title}')
    map_page(f'{title} · mapa',code,pieces,outline=f'Mapa · {title}')
    newpage(f'{title} · paso a paso',None,outline=None)
    y=H-3.0
    draw_map(13.0,H-12.6,0.3,code,pieces,labels=False,rulers=False)
    c.setFont('T',7.5); c.setFillColor(GREY); c.drawString(P(13.0),P(H-13.1),'Así tiene que quedar (a escala)')
    numbered(c,1.6,y,11.2,steps[:3],size=10.5,gap=0.2)
    y=H-13.8
    y=numbered(c,1.6,y,17.8,steps[3:],size=10.5,gap=0.2,start=4)

PAGE_SETUP=('Base de la página: cortá un rectángulo de lino o algodón grueso de <b>22 × 23 cm</b> y pegale entretela termoadhesiva por el revés. Dibujá sobre el derecho un rectángulo de 20 × 22 cm, dejando <b>1,5 cm a la izquierda</b> (lomo y costura) y 0,5 cm en los otros tres lados: esa es tu página.')

ambiente('T','La tapa de la casita','Puerta arqueada, ventana de cuatro vidrios y una maceta',
 'La tapa es lo primero que ve quien recibe tu libro, así que está pensada para que se vea linda y sea simple. Se cose sobre un rectángulo de <b>lino o algodón grueso de 41 × 23 cm</b>: la mitad derecha es la tapa y la mitad izquierda es la contratapa.',
 ['Tela de la tapa (afuera): 41 × 23 cm, con entretela termoadhesiva por el revés.','Un botón mediano para la perilla de la puerta.','Cinta de raso de 1 cm: 2 tiras de 30 cm para el cierre.'],
 ['Cortá el rectángulo de la tapa (41 × 23 cm). Marcá la línea del lomo: es la línea del medio, a 20,5 cm de cada lado.',
  'Cortá las piezas T1 a T5 siguiendo los moldes (todas se pegan con entretela fusible: técnica A).',
  'Sobre la mitad derecha, <b>ubicá las piezas</b> como indica el mapa (las reglas empiezan en el borde derecho de la tapa, 0,5 cm hacia adentro del borde).',
  'Pegá con la plancha el marco de la ventana (T1) y encima los cuatro vidrios (T2), separados 0,6 cm. Pegá la puerta (T3), la maceta (T4) y las tres hojas (T5).',
  'Pespuntea todos los bordes a 2 mm (técnica B). En la puerta, usá hilo de otro color para que se vea el detalle.',
  'Cosé el botón en la puerta, a 1,5 cm del borde derecho y a media altura.',
  'Dejá la tapa a un lado: se une con el forro recién en el armado final.'],TAPA,
 note=('Ojo con el margen','Las medidas del mapa de la tapa se cuentan desde el borde <b>derecho</b> de la tapa, sin contar el lomo.'))
ambiente('D','Dormitorio','Una camita-bolsillo para que la muñeca duerma tapadita',
 'Acá duerme la muñeca. La camita tiene un <b>bolsillo</b> en el que se mete el cuerpo, y la almohada y la cabecera se ven como en una cama de verdad.',
 ['Puntilla de algodón de 20 cm (opcional, para decorar el borde de arriba).','Hilo de bordar para la ramita y un botón para cada cajón.',PAGE_SETUP.replace('<b>','<b>')],
 ['Preparás la página (ver arriba): rectángulo de 22 × 23 cm con entretela y marcado de 20 × 22 cm.',
  'Pegá y pespuntea la cabecera (D1) y la cómoda (D4), con los cajones (D5), las patas (D6) y el florero (D7).',
  'Pegá la ramita (D8), la cajita (D9), el estante (D10) y los tres libritos (D11). Pespuntea.',
  '<b>Almohada:</b> cosé las dos piezas D2 derechos enfrentados, dejá 2 cm abierto, dala vuelta, rellená y cerrá con puntada escondida. Cosela sobre la cabecera, un poquito inclinada.',
  '<b>Frazada-bolsillo (D3):</b> doblá 1 cm de margen en el borde de arriba y cosé. Ubicala sobre la cabecera como indica el mapa y pespuntea por los dos costados y la base, <b>dejando arriba libre</b> (técnica G).',
  'Cosé un botón en cada cajón de la cómoda.',
  'Probá si la muñeca entra en el bolsillo: tiene que quedar con la cabeza y los hombros afuera, apoyada en la almohada.'],DORM)
ambiente('B','Baño','Bañera con patitas, cortina liviana y una alfombrita',
 'El baño tiene una <b>bañera con patas</b>, una cortina que se corre y una toalla suave. La cortina de voile queda detrás de la bañera, colgada de un cordón.',
 ['Cordón o palito de 12 cm para la barra de la cortina.','Hilo de coser a tono. Toalla de felpa o polar chiquita.',PAGE_SETUP],
 ['Preparás la página (ver arriba).',
  'Pegá la bañera (B1) con las patas (B2) y pespuntea. Pegá las dos hojas largas (B8).',
  '<b>Cortina (B3):</b> doblá 1 cm el borde de arriba, cosé y pasá el cordón por el hueco, frunciendo la tela hasta que mida 7 cm de ancho. Cosé los extremos del cordón a la página.',
  '<b>Toalla (B4):</b> pegala sobre la bañera. Pespuntea solo el borde de abajo y dejá el resto suelto, así se puede levantar.',
  '<b>Alfombra (B5):</b> cosé las dos piezas derechos enfrentados, dejá 3 cm abierto, dala vuelta, planchá y cerrá a mano. Cosela sobre la página.',
  '<b>Bolsa (B6 y B7):</b> cosé las dos piezas por los costados y la base, dala vuelta, doblá el borde de arriba 1 cm y pegá el asa por dentro. Pegá la bolsa con abrojo.',
  'Repasá que ningún borde de aplique se esté levantando.'],BANO)
ambiente('L','Living','Un sillón mullido, una ventana con cortinas y una lámpara de pie',
 'El living es el ambiente más «de casa»: el sillón se arma con cuatro piezas y las cortinas se atan con un lazo para dejar ver la ventana.',
 ['Relleno para el cojín.','Hilo de bordar para una costura decorativa en el sillón.',PAGE_SETUP],
 ['Preparás la página (ver arriba).',
  'Pegá la ventana: marco (L1) y los 4 vidrios (L2). Pespuntea.',
  'Pegá las cortinas (L3) con la punta hacia arriba, de modo que caigan a los costados de la ventana. Pegá los lazos (L4) a media altura y pespunteá.',
  '<b>Sillón:</b> pegá primero el respaldo (L5) y las patas (L9). Después pegá los brazos (L6) a los costados y el asiento (L7) abajo, y pespuntea cada pieza.',
  '<b>Cojín (L8):</b> cosé las dos piezas derechos enfrentados, dejá 2 cm abierto, dalo vuelta, rellená y cerrá. Cosé el cojín en el sillón con unas pocas puntadas, así se mueve.',
  '<b>Lámpara:</b> pegá la base (L12), el pie (L11) y la pantalla (L10). Pespuntea.',
  'Probá sentar a la muñeca en el sillón.'],LIVING)
ambiente('C','Comedor','Mesa con mantel, dos sillas y un libro para leer',
 'En el comedor siempre hay algo para hacer: tomar el té, leer un cuento o dibujar. La mesa lleva un mantel que cae por los costados.',
 ['Hilo de bordar para la ramita del cuadro.',PAGE_SETUP],
 ['Preparás la página (ver arriba).',
  'Pegá la mesa con mantel (C1) y las patas (C2). Pespuntea.',
  'Pegá las sillas: respaldo (C3), asiento (C4) y patas (C5). Hacé dos sillas iguales, enfrentadas.',
  '<b>Libro (C6):</b> cosé las dos piezas derechos enfrentados, dejá 2 cm abierto, dalo vuelta y cerrá. Pegalo sobre la mesa con unas puntadas del lado del lomo.',
  'Pegá el marco del cuadro (C7) y la lámina (C8); bordá una ramita en la lámina antes de pegarla.',
  'Pegá los platos (C9) sobre la mesa y la pantalla colgante (C10). Pespuntea todos.',
  'Revisá que la muñeca entre sentada en la silla.'],COMEDOR)
ambiente('H','Cuarto de hobbies','Caballete, canasta con ovillos y banderines',
 'Este cuarto es para las cosas que más nos gustan hacer: pintar, tejer y jugar. Tiene un <b>caballete con su pintura</b>, una canasta con ovillos y una guirnalda de banderines.',
 ['Hilo de lana o de bordar de colores (ovillos).','Cordón de 20 cm para la guirnalda.',PAGE_SETUP],
 ['Preparás la página (ver arriba).',
  'Pegá las patas (H3) y el travesaño (H4); sobre ellos, el lienzo (H1) y la pintura (H2) (bordá o pintá la pintura antes de pegarla).',
  'Pegá el estante (H7) y los tres frascos (H8).',
  'Pegá la canasta (H5) y, encima, los tres ovillos (H6) levemente superpuestos. Pespuntea.',
  'Pegá las dos pelotas (H10) y los banderines (H9) colgados del cordón arriba.',
  'Cosé el cordón de los banderines a la página, por los extremos.',
  'Pespuntea todos los bordes.'],HOBBIES)
ambiente('P','Placard','Un armario de verdad, con puertas que se abren',
 'El placard tiene <b>dos puertas que se abren</b>, percheros para colgar la ropa de los muñecos y un cajón. Es el ambiente que más les gusta a quienes juegan: pueden cambiar a la muñeca todas las veces que quieran.',
 ['Abrojo (velcro) de 10 cm para colgar la ropa.','Botones chicos para las puertas. Los vestiditos y remeras de los muñecos (moldes M6 a M9) para colgar.',PAGE_SETUP],
 ['Preparás la página (ver arriba).',
  'Pegá el interior del placard (P1) sobre la página y pespuntea.',
  '<b>Puertas:</b> cosé de a dos las piezas P2 con derechos enfrentados, dejando abierto solo el lado del medio (el que va hacia el centro). Dalas vuelta, planchá y pespuntea.',
  'Cosé cada puerta a la página por el borde exterior, con una costura de 0,5 cm, para que abra como una puerta. Agregales un botón.',
  'Pegá las tres perchas (P3) dentro del placard, con abrojo en la punta para colgar ropita.',
  'Pegá el cajón (P4) en la base y cosele un botón.',
  'Pegá los zapatitos (P5) en la base del placard.'],PLACARD)

# ======================================================================
# 9. ARMADO FINAL
# ======================================================================
newpage('Armado final','Se unen las tres hojas y la tapa: es la parte más linda',outline='Armado final')
y=H-4.0
y=text(c,1.6,y,17.8,'Ya tenés la tapa, los 6 ambientes y los muñecos. Falta darle forma de libro. Antes de empezar, revisá que todos los apliques estén bien pegados.',size=12)-0.3
y=numbered(c,1.6,y,17.8,[
 '<b>Hojas:</b> unís las páginas de a dos: <b>hoja 1 = dormitorio + baño</b>, <b>hoja 2 = living + comedor</b>, <b>hoja 3 = hobbies + placard</b>. Enfrentá los derechos (con los ambientes hacia adentro), alfilerá y cosé los cuatro lados a 0,5 cm, dejando 6 cm abierto en el costado derecho.',
 'Cortá las esquinas, dalas vuelta con cuidado, planchá y cerrá la abertura con puntada escondida. Pespuntea todo el borde a 2 mm.',
 '<b>Tapa:</b> cortá el forro (41 × 23 cm). Poné la cinta de cierre (30 cm) en el medio del borde derecho de la tapa, apuntando hacia adentro, y la otra en el borde izquierdo.',
 'Poné el forro sobre la tapa con los derechos enfrentados, alfilerá y cosé todo el contorno, dejando 8 cm abierto abajo. Dalo vuelta, planchá y cerrá la abertura.',
 '<b>Unir el libro:</b> poné las hojas 1, 2 y 3 una sobre otra, con el lomo de 1 cm hacia la izquierda, y centralas sobre la línea del medio de la tapa (el lomo del libro).',
 'Cosé de arriba hacia abajo, sobre la línea del lomo, atravesando todo. Si tu máquina no pasa, cosé a mano con punto atrás y hilo doble: queda aún más firme.',
 'Cerrá el libro y atá las cintas con un moño. Poné los muñecos adentro: ¡listo!'],size=10.5,gap=0.17)
box_note(1.6,y-0.2,17.8,'Si te quedan dudas','Con paciencia todo se arregla: si un aplique se despega, volvé a planchar; si una costura queda mal, descosé y repetí. Las piezas tienen margen suficiente.',col=SOFTPINK,edge=PINK)

# ======================================================================
# 10. VENDER Y CUIDADOS
# ======================================================================
newpage('Cuidados, usos y licencia',None,outline='Cuidados y licencia')
y=H-3.2
chip(1.6,y-0.2,'CUIDADOS Y SEGURIDAD',BLUE,5.2); y-=0.9
y=bullets(c,1.6,y,17.6,['Lavado a mano en agua fría y secado a la sombra. Evitá el centrifugado fuerte.','Los muñecos y las piezas chicas (botones, ovillos) <b>no son aptos para menores de 3 años</b> sin supervisión. Para esa edad, bordá los ojos y no uses botones.','Si vas a regalarlo a un bebé, reemplazá los botones por apliques bordados.'],size=11)-0.3
chip(1.6,y-0.2,'PODÉS VENDER LO QUE COSAS',PINK,5.8); y-=1.0
y=bullets(c,1.6,y,17.6,['Podés <b>coser y vender</b> los libros y muñecos que hagas con este patrón, en ferias, redes y tu propia tienda.','Si lo vendés, podés usar las fotos de tus propias piezas. Nos encantaría que cuentes que está hecho con el patrón de Mundo Pequeños.','Mirá el bono de <b>etiquetas y tarjetas</b> de la colección: sirve para presentar tu producto como una tienda.'],size=11)-0.3
chip(1.6,y-0.2,'LO QUE NO ESTÁ PERMITIDO',BLUE,5.4); y-=1.0
y=bullets(c,1.6,y,17.6,['Compartir, reenviar, subir o revender este PDF o sus moldes, ni en parte ni completos.','Vender el patrón o copiarlo y presentarlo como propio.'],size=11)-0.3
box_note(1.6,y,17.8,'Mundo Pequeños','© Mundo Pequeños. Todos los derechos reservados. Patrón diseñado para uso personal y para la venta de piezas cosidas a mano. Las imágenes de este libro son ilustraciones de referencia: tu casita puede verse un poco distinta según las telas que uses, y eso la hace única.',col=SOFTPINK,edge=PINK)
y-=3.4
c.setFillColor(BLUE); c.setFont('H',20); c.drawCentredString(P(W/2),P(5.5),'¡Gracias por coser con nosotras!')
c.setFillColor(GREY); c.setFont('T',11); c.drawCentredString(P(W/2),P(4.7),'Contanos cómo te quedó: Mundo Pequeños en Facebook')
c.showPage(); c.save()
print('pages',pg[0])
