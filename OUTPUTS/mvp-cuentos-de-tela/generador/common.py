import sys, math
sys.path.insert(0,'.')
from lib import *
from data import *
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader

import os
OUT=os.environ['OUT']; BOOK=os.environ.get('BOOK','Casita de Muñecas')
IMG='/home/user/claude/OUTPUTS/imagenes-cuentos-de-tela/web/'
W,H=21.0,29.7
c=canvas.Canvas(OUT,pagesize=(P(W),P(H)))
c.setTitle(os.environ.get('TITLE','Patrón')); c.setAuthor('Mundo Pequeños')
c.setSubject('Colección de Cuentos de Tela')
pg=[0]
BOOKMARKS=[]
def footer():
    c.setFont('T',8.5); c.setFillColor(GREY)
    c.drawCentredString(P(W/2),P(1.0),f'Colección de Cuentos de Tela · {BOOK} · Mundo Pequeños · {pg[0]}')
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
def draw_map(x0,y0,sc,sec,pieces,labels=True,rulers=True,mp=None,lomo='L'):
    mp=mp or MAP
    byid={p['id']:p for p in pieces}
    FW,FH=20.0,22.0
    c.saveState(); c.translate(P(x0),P(y0)); c.scale(sc,sc)
    # lomo
    lx=-1 if lomo=='L' else 20
    c.setFillColor(HexColor('#efe3cc')); c.rect(P(lx),0,P(1),P(FH),stroke=0,fill=1)
    c.setFillColor(HexColor('#fffdf8')); c.setStrokeColor(INK); c.setLineWidth(1.1/sc)
    c.rect(0,0,P(FW),P(FH),stroke=1,fill=1)
    c.setStrokeColor(GREY); c.setLineWidth(.6/sc); c.setDash(3,2); c.line(P(lx if lomo=='L' else 21),0,P(lx if lomo=='L' else 21),P(FH)); c.setDash()
    c.saveState(); c.translate(P(lx+0.55),P(FH/2)); c.rotate(90); c.setFont('T',7); c.setFillColor(GREY); c.drawCentredString(0,0,'lomo (1 cm)'); c.restoreState()
    colors={'A':HexColor('#cfe0f4'),'C':HexColor('#f8d6df')}
    for pid,pos in mp[sec]:
        px=pos
        if pid=='~':
            c.setStrokeColor(HexColor('#e08a1e')); c.setLineWidth(1.4); c.setDash(3,2)
            pp=c.beginPath(); pp.moveTo(P(px[0][0]),P(px[0][1]))
            for qx,qy in px[1:]: pp.lineTo(P(qx),P(qy))
            c.drawPath(pp,stroke=1,fill=0); c.setDash(); continue
        p=byid[pid]; g=p['g']
        px,py=pos[0],pos[1]
        if len(pos)>2:
            rot=pos[2]
            from shapely.affinity import rotate as _rot, scale as _sc
            g=norm(_sc(g,-1,1,origin='center')) if rot=='M' else norm(_rot(g,rot,origin='center'))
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

def map_page(title,sec,pieces,outline,mp=None,lomo='L'):
    newpage(title,'Así se acomodan las piezas. Las reglas están en centímetros reales.',outline=outline)
    sc=0.88
    draw_map(1.6+(0 if lomo=='L' else 0.0),4.6,sc,sec,pieces,mp=mp,lomo=lomo)
    chip(1.6,H-4.4,'Azul: se pega y se pespuntea',BLUE,5.2)
    chip(7.0,H-4.4,'Rosa: se cose y se rellena',PINK,4.8); chip(12.2,H-4.4,'Naranja: bordado o cordón',HexColor('#e08a1e'),4.6)
    text(c,1.6,3.4,18,'Mapa al 88 % del tamaño real. Los números son los códigos de los moldes. La línea cero de las reglas es el borde izquierdo de tu página (el lomo queda sombreado, del lado indicado).',size=9.5,color=GREY)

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

def tech_pages():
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

def doll_section(sub='Una nena y un nene de 15 cm para vivir en el libro',img='04-casita-tapa-con-munecos.jpg'):
    # ======================================================================
    # 7. MUÑECOS
    # ======================================================================
    newpage('Los muñecos',sub,outline='Muñecos')
    c.drawImage(ImageReader(IMG+img),P(11.0),P(H-14.0),P(8.8),P(8.8),preserveAspectRatio=True)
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

def ambiente(code,title,sub,intro,materials,steps,pieces,note=None,mp=None,lomo='L'):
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
    map_page(f'{title} · mapa',code,pieces,outline=f'Mapa · {title}',mp=mp,lomo=lomo)
    newpage(f'{title} · paso a paso',None,outline=None)
    y=H-3.0
    draw_map(13.0,H-12.6,0.3,code,pieces,labels=False,rulers=False,mp=mp,lomo=lomo)
    c.setFont('T',7.5); c.setFillColor(GREY); c.drawString(P(13.0),P(H-13.1),'Así tiene que quedar (a escala)')
    numbered(c,1.6,y,11.2,steps[:3],size=10.5,gap=0.2)
    y=H-13.8
    y=numbered(c,1.6,y,17.8,steps[3:],size=10.5,gap=0.2,start=4)

PAGE_SETUP=('Base de la página: cortá un rectángulo de lino o algodón grueso de <b>22 × 23 cm</b> y pegale entretela termoadhesiva por el revés. Dibujá sobre el derecho un rectángulo de 20 × 22 cm, dejando <b>1,5 cm a la izquierda</b> (lomo y costura) y 0,5 cm en los otros tres lados: esa es tu página.')
