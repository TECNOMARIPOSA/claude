import math
from lib import *
from shapely.affinity import rotate
from data import pc, doll_body  # noqa
from data import DOLL

def cloud(w,h):
    r=h*0.5
    parts=[box(0,0,w,h*0.45)]
    n=4
    for i in range(n):
        cx=w*(i+0.5)/n; rr=h*(0.38+0.12*(1 if i in(1,2) else 0))
        parts.append(Point(cx,h*0.45).buffer(rr,32))
    g=unary_union(parts).intersection(box(0,0,w,h*1.0))
    return norm(g)
def hill(w,h): return norm(scale(Point(0,0).buffer(1,64),w/2,h).intersection(box(-w,0,w,h)))
def wave(w,h,amp=0.45,flat_bottom=True,n=30):
    top=[(w*i/n,h-amp+amp*math.sin(i/n*math.pi*4)) for i in range(n+1)]
    return Polygon([(0,0),(w,0)]+top[::-1])
def wave2(w,h,amp=0.4,n=30):
    top=[(w*i/n,h-amp+amp*math.sin(i/n*math.pi*4)) for i in range(n+1)]
    bot=[(w*i/n,amp+amp*math.sin(i/n*math.pi*4+1.2)) for i in range(n+1)]
    return Polygon(bot+top[::-1])
def tri_up(w,h): return Polygon([(0,0),(w,0),(w/2,h)])
def rtri(w,h,left=True): return Polygon([(0,0),(w,0),(w,h)] if left else [(0,0),(w,0),(0,h)])
def casco(w,h): return Polygon([(0,h),(w,h),(w*0.82,0),(w*0.18,0)])
def flag(w,h): return Polygon([(0,h),(w,h),(w/2,0)])

TAPA=[
 pc('TA1','Panel de la carpa',2,'Algodón estampado floral','C',rtri(5.6,7.6),'Una pieza espejada de la otra'),
 pc('TA2','Interior de la carpa',1,'Tela rayada','A',tri_up(4.4,6.0)),
 pc('TA3','Copa del árbol',1,'Fieltro verde','A',cloud(8.0,5.0)),
 pc('TA4','Tronco',1,'Fieltro marrón','A',trap(2.6,2.0,10.5)),
 pc('TA5','Banderín',5,'Retazos de colores','A',flag(2.2,2.8)),
 pc('TA6','Pastito',3,'Fieltro verde','A',leaf(2.6,1.0)),
]
COLINAS=[
 pc('S1','Sol',1,'Fieltro amarillo','A',ell(5.0,5.0)),
 pc('S2','Colina grande',1,'Corderoy o fieltro verde','A',hill(18.2,7.0)),
 pc('S3','Colina de atrás',1,'Vichy verde','A',hill(12.0,5.0)),
 pc('S4','Río',1,'Jean o tela azul','A',wave(18.2,3.2)),
 pc('S5','Pastito',3,'Fieltro verde','A',leaf(2.4,1.0)),
]
CARPA=[
 pc('K1','Copa del árbol',2,'Felpa o fieltro verde','A',cloud(7.0,4.5)),
 pc('K2','Tronco',2,'Corderoy o fieltro marrón','A',box(0,0,2.4,11.5)),
 pc('K3','Banderín',5,'Retazos de colores','A',flag(2.4,3.0)),
 pc('K4','Panel de la carpa',2,'Algodón estampado floral','C',rtri(6.2,8.5),'Una pieza espejada de la otra'),
 pc('K5','Interior de la carpa',1,'Tela rayada','A',tri_up(5.0,7.0)),
 pc('K6','Pastito',3,'Fieltro verde','A',leaf(2.6,1.0)),
]
PLAYA=[
 pc('Y1','Sol',1,'Tela amarilla','A',ell(4.0,4.0)),
 pc('Y2','Olas',1,'Jean o tela azul','A',wave2(18.2,3.6)),
 pc('Y3','Arena',1,'Fieltro o lienzo color arena','A',wave(18.2,6.2)),
 pc('Y4','Casco del barco',1,'Tela a rayas rojas','A',casco(10.0,4.2)),
 pc('Y5','Vela',1,'Blonda o algodón claro','A',rtri(4.8,7.4,left=False)),
 pc('Y6','Tronco de la palmera',1,'Corderoy marrón','A',trap(2.8,2.0,11.8)),
 pc('Y7','Hoja de la palmera',5,'Felpa o fieltro verde','A',leaf(5.6,2.0)),
 pc('Y8','Coco',2,'Fieltro marrón','A',ell(1.8,1.8)),
]
ARBOL=[
 pc('A1','Copa grande',1,'Vichy verde','A',cloud(13.0,9.5)),
 pc('A2','Tronco',1,'Corderoy marrón','A',trap(3.6,3.0,18.0)),
 pc('A3','Pared de la casita',1,'Lienzo crudo','A',box(0,0,6.0,4.6)),
 pc('A4','Techo',1,'Tela a rayas marrones','A',tri_up(7.2,3.0)),
 pc('A5','Puerta',1,'Vichy azul','A',arch(2.4,3.6)),
 pc('A6','Plataforma-bolsillo',1,'Jean','C',rpoly(12.0,4.4,tl=0.5),'Acá se guarda el almohadón'),
 pc('A7','Peldaño',3,'Fieltro o jean','A',box(0,0,4.4,0.9)),
 pc('A8','Pastito',2,'Fieltro verde','A',leaf(2.6,1.0)),
]
HAMACA=[
 pc('J1','Tronco',2,'Corderoy o fieltro marrón','A',box(0,0,2.2,15.0)),
 pc('J2','Copa del árbol',2,'Vichy o lunares verdes','A',cloud(7.0,4.5)),
 pc('J3','Hamaca',1,'Vichy rojo o rosa','A',semicircle(14.0,6.4)),
 pc('J4','Pasto',1,'Felpa o toalla verde','A',wave(18.2,2.8)),
 pc('J5','Hojita',4,'Fieltro verde','A',leaf(2.4,1.0)),
]
COLUMPIO=[
 pc('G1','Follaje',1,'Fieltro verde','A',cloud(8.0,4.0)),
 pc('G2','Rama',1,'Fieltro marrón','A',box(0,0,12.0,1.0)),
 pc('G3','Asiento del columpio',1,'Tela rayada celeste','A',rpoly(8.0,2.2,tl=0.5)),
 pc('G4','Tallo de la flor',2,'Fieltro verde','A',box(0,0,0.5,9.0)),
 pc('G5','Flor',2,'Fieltro lila o rosa','A',ell(2.0,2.0)),
 pc('G6','Hojita',4,'Fieltro verde','A',leaf(2.8,1.0)),
]
PICNIC=[
 pc('N1','Sol',1,'Fieltro amarillo','A',ell(4.0,4.0)),
 pc('N2','Copa del árbol',1,'Fieltro verde','A',cloud(9.0,6.0)),
 pc('N3','Tronco',1,'Fieltro marrón','A',trap(2.6,2.0,9.0)),
 pc('N4','Manta de picnic',1,'Vichy o cuadritos','C',rpoly(12.0,8.0,tl=0.4),'Se cose y se da vuelta, sin relleno'),
 pc('N5','Cesta',1,'Tela rústica o yute','A',rpoly(5.5,4.0,tl=0.3,tr=0.3,br=1.2,bl=1.2)),
 pc('N6','Fruta',3,'Fieltro rojo, amarillo y verde','A',ell(1.6,1.6)),
 pc('N7','Plato',2,'Fieltro blanco','A',ell(3.0,3.0)),
]
MOCHILA=[
 pc('Q1','Bolsillo grande',1,'Algodón celeste con lunares','C',rpoly(15.0,10.5,tl=0.5,tr=0.5,br=1.2,bl=1.2),'Acá viven los accesorios'),
 pc('Q2','Solapa',1,'Jean','A',rpoly(15.0,5.2,tl=0.5,tr=0.5,br=2.6,bl=2.6)),
 pc('Q3','Correa',2,'Fieltro marrón','A',box(0,0,1.6,4.0)),
 pc('Q4','Bolsillito del frente',1,'Vichy azul','C',rpoly(6.0,4.6,tl=0.3)),
 pc('Q5','Etiqueta',1,'Lienzo crudo','A',rpoly(5.5,2.6,tl=0.4),'Bordá «Aventuras»'),
]
ACCES=[
 pc('X1','Mapa del tesoro',2,'Lienzo crudo','C',rpoly(7.0,5.5,tl=0.3),'Frente y dorso'),
 pc('X2','Libro de cuentos',2,'Algodón estampado','C',rpoly(5.0,4.0,tl=0.3),'Frente y dorso'),
 pc('X3','Bolso grande',2,'Algodón floral','C',rpoly(6.0,7.0,tl=0.3,br=0.6,bl=0.6),'Frente y dorso'),
 pc('X4','Asa del bolso',2,'Tira de tela (doblá en 4)','A',box(0,0,1.6,14.0)),
 pc('X5','Bolso chico',2,'Algodón con lunares','C',rpoly(4.4,5.0,tl=0.3,br=0.6,bl=0.6),'Frente y dorso'),
 pc('X6','Almohadón',2,'Algodón cuadrillé','C',rpoly(5.5,5.5,tl=0.8),'Frente y dorso, se rellena'),
 pc('X7','Manta enrollable',2,'Tela a rayas','C',rpoly(14.0,9.0,tl=0.4),'Frente y dorso, sin relleno'),
]

# ---------- posiciones ----------
def center_pos(g,cx,cy,rot):
    gr=rotate(g,rot,origin='center'); x0,y0,x1,y1=gr.bounds
    return (cx-(x1-x0)/2, cy-(y1-y0)/2, rot)
def rays(cx,cy,r0,r1,n=9,a0=10,a1=170):
    out=[]
    for i in range(n):
        a=math.radians(a0+(a1-a0)*i/(n-1))
        out.append(('~',[(cx+r0*math.cos(a),cy+r0*math.sin(a)),(cx+r1*math.cos(a),cy+r1*math.sin(a))]))
    return out
leaf7=leaf(5.6,2.0)
palm=[]
for ang in (15,50,90,130,165):
    th=math.radians(ang)
    cx,cy=14.2+2.5*math.cos(th),15.4+2.5*math.sin(th)
    palm.append(('Y7',center_pos(leaf7,cx,cy,ang-90)))
MAP_AV={
 'T':[('TA3',(11.0,15.6)),('TA4',(14.0,5.5)),('TA2',(5.1,3.5)),('TA1',(2.0,3.5)),('TA1',(7.0,3.5,'M')),
      ('TA6',(1.6,2.2)),('TA6',(9.0,2.4)),('TA6',(12.0,2.2)),
      ('~',[(1.5,14.8),(13.8,14.6)]),('TA5',(2.0,12.0)),('TA5',(4.3,12.0)),('TA5',(6.6,12.0)),('TA5',(8.9,12.0)),('TA5',(11.2,12.0))],
 'S':[('S1',(3.0,12.2)),('S3',(7.5,8.4)),('S2',(0.9,8.4)),('S4',(0.9,5.0))]+rays(5.5,14.7,3.0,4.6)+[('S5',(4.0,2.5)),('S5',(9.0,2.0)),('S5',(14.5,2.6))],
 'K':[('K2',(2.2,5.0)),('K2',(15.8,5.0)),('K1',(1.0,16.3)),('K1',(12.4,16.5)),
      ('~',[(4.6,15.4),(10.0,14.2),(15.8,15.4)]),
      ('K3',(5.0,12.2)),('K3',(7.0,11.7)),('K3',(9.0,11.5)),('K3',(11.0,11.7)),('K3',(13.0,12.2)),
      ('K5',(8.0,3.0)),('K4',(4.6,3.0)),('K4',(10.2,3.0,'M')),('K6',(2.0,2.6)),('K6',(16.2,2.6)),('K6',(6.2,2.0))],
 'Y':[('Y3',(0.9,1.2)),('Y2',(0.9,8.0)),('Y4',(1.6,8.0)),('Y5',(5.4,12.2)),('~',[(5.4,12.2),(5.4,19.6)]),('Y1',(1.2,15.8)),
      ('Y6',(12.8,4.0))]+[('Y7',pp) for _,pp in palm]+[('Y8',(13.3,14.3)),('Y8',(14.9,14.3))]+rays(3.2,17.8,2.4,3.1,7),
 'A':[('A1',(2.0,11.5)),('A2',(13.6,2.0)),('A3',(4.8,12.6)),('A4',(4.2,17.2)),('A5',(6.4,12.6)),('A6',(3.2,8.0)),
      ('~',[(5.2,8.0),(5.2,1.8)]),('~',[(8.2,8.0),(8.2,1.8)]),('A7',(4.0,2.6)),('A7',(4.0,4.4)),('A7',(4.0,6.2)),('A8',(10.0,1.8)),('A8',(17.8,2.0))],
 'J':[('J4',(0.9,1.0)),('J1',(1.4,4.0)),('J1',(16.6,4.0)),('J3',(3.0,8.0)),('~',[(3.0,14.4),(17.0,14.4)]),
      ('J2',(0.9,16.5)),('J2',(12.2,16.5)),('J5',(4.5,4.0)),('J5',(6.5,4.3)),('J5',(12.5,4.0)),('J5',(14.0,4.3))],
 'G':[('G4',(2.0,2.0)),('G4',(17.2,2.0)),('G5',(1.2,11.0)),('G5',(16.4,11.0)),('G6',(2.6,4.0)),('G6',(3.6,6.0)),('G6',(16.2,4.0)),('G6',(14.6,6.0)),
      ('G2',(4.0,16.6)),('G1',(10.8,16.8)),('~',[(7.0,16.6),(7.0,8.8)]),('~',[(13.0,16.6),(13.0,8.8)]),('G3',(6.0,6.6))],
 'N':[('N2',(0.9,13.5)),('N3',(3.8,4.5)),('N1',(14.0,17.0)),('N4',(6.8,2.0)),('N5',(8.2,6.0)),('N6',(8.8,10.0)),('N6',(10.4,10.2)),('N6',(9.6,11.4)),('N7',(13.6,6.4)),('N7',(16.0,6.4))]
     +rays(16.0,19.0,2.4,3.1,7),
 'Q':[('Q1',(3.0,2.4)),('Q4',(4.0,4.0)),('Q2',(3.0,12.4)),('Q3',(4.6,17.4)),('Q3',(13.4,17.4)),('Q5',(7.2,13.4))],
}
