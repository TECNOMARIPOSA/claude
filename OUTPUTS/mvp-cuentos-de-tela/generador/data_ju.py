import math
from lib import *
from shapely.geometry import LineString
from shapely.affinity import rotate
from data import pc, DOLL
from data_av import cloud, hill, wave, wave2, tri_up, rtri, flag, rays, center_pos

def star(R=2.6,r=1.1,n=5):
    pts=[]
    for i in range(2*n):
        a=math.pi/2+i*math.pi/n; rad=R if i%2==0 else r
        pts.append((rad*math.cos(a),rad*math.sin(a)))
    return norm(Polygon(pts))
def crown(w=8.0,h=4.6):
    return Polygon([(0,0),(w,0),(w,h),(w*0.75,h*0.55),(w*0.5,h),(w*0.25,h*0.55),(0,h)])
def guitar():
    body=unary_union([translate(ell(5.2,4.6),0,0),translate(ell(3.8,3.6),0.7,3.7)])
    neck=translate(box(0,0,1.0,5.4),2.1,6.0)
    head=translate(box(0,0,1.5,1.4),1.85,11.2)
    return norm(unary_union([body,neck,head]))
def paleta():
    g=ell(6.0,4.2).difference(translate(ell(1.7,1.7),0.4,0.2))
    return norm(g)
def bear():
    parts=[translate(ell(4.6,4.0),0.0,4.6),translate(ell(5.0,5.4),-0.2,0.0),
           translate(ell(1.6,1.6),-0.4,8.0),translate(ell(1.6,1.6),3.4,8.0),
           translate(ell(1.8,3.2),-1.6,1.6),translate(ell(1.8,3.2),4.6,1.6),
           translate(ell(2.0,2.2),-0.2,-0.9),translate(ell(2.0,2.2),2.8,-0.9)]
    return norm(unary_union(parts))
def mitten():
    return norm(unary_union([rpoly(2.8,3.6,tl=1.4,tr=1.4,br=0.2,bl=0.2),translate(ell(1.2,1.8),-0.8,0.9)]))
def cape(r0=2.2,r1=8.6,ang=120):
    a0=math.radians(90-ang/2); a1=math.radians(90+ang/2); n=40
    out=[(r1*math.cos(a0+(a1-a0)*i/n),r1*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
    inn=[(r0*math.cos(a1-(a1-a0)*i/n),r0*math.sin(a1-(a1-a0)*i/n)) for i in range(n+1)]
    return norm(Polygon(out+inn))
def wings():
    up=[rotate(translate(ell(3.2,6.0),0,0),a,origin=(0,0)) for a in (40,-40)]
    up=[translate(g,dx,0) for g,dx in zip(up,(-1.6,1.6))]
    lo=[rotate(ell(2.4,4.2),a,origin=(0,0)) for a in (-30,30)]
    lo=[translate(g,dx,-2.6) for g,dx in zip(lo,(-1.2,1.2))]
    return norm(unary_union(up+lo+[ell(2.0,3.2)]))
def apron():
    return norm(Polygon([(2.2,0),(3.6,0),(3.8,3.0),(6.0,3.0),(6.4,0.6),(6.4,-4.8),(0,-4.8),(0,0.6),(0.4,3.0),(2.2,3.0)])) if False else norm(unary_union([box(0.9,0,3.9,3.4),Polygon([(0,0),(4.8,0),(5.4,-5.0),(-0.6,-5.0)])]))
def shirt():
    body=box(0,0,5.0,6.0); arms=box(-2.4,3.0,7.4,5.4)
    return norm(unary_union([body,arms]))
def cake(): return Polygon([(0,0),(4.0,0),(4.0,2.4),(0,3.0)])
def bow(): return norm(unary_union([tri_up(3.4,3.0).__class__([(0,0),(3.4,1.5),(0,3.0)]),Polygon([(6.4,0),(3.4,1.5),(6.4,3.0)]),box(2.9,1.0,3.9,2.0)]))
def ring(d_out,d_in): return norm(Point(0,0).buffer(d_out/2,48).difference(Point(0,0).buffer(d_in/2,48)))
def bike_frame():
    A=(0,0);B=(9.0,0);C=(3.2,4.6);D=(8.0,5.4);E=(4.6,0.0)
    segs=[(A,C),(C,E),(E,A),(C,D),(E,D),(D,B)]
    g=unary_union([LineString(s).buffer(0.42,cap_style=1) for s in segs])
    return norm(g)

TAPA=[
 pc('TJ1','Estante',1,'Fieltro beige','A',box(0,0,8.0,1.0)),
 pc('TJ2','Libro',3,'Retazos de colores','A',rpoly(1.4,3.4,tl=0.2)),
 pc('TJ3','Maceta',1,'Tela a rayas','A',trap(3.0,2.2,2.6)),
 pc('TJ4','Hoja de la planta',3,'Fieltro verde','A',leaf(3.2,1.2)),
 pc('TJ5','Cartel «Hora de jugar»',1,'Lienzo crudo','A',rpoly(11.0,3.6,tl=0.4),'Bordá el título'),
 pc('TJ6','Banderín',5,'Retazos estampados','A',flag(2.2,2.8)),
]
CAJA=[
 pc('C1','Caja de disfraces (bolsillo)',1,'Corderoy mostaza','C',rpoly(15.0,9.0,tl=0.5),'Acá se guardan los disfraces'),
 pc('C2','Cenefa del borde',1,'Tela a rayas celestes','A',box(0,0,15.0,1.4)),
 pc('C3','Cartel',1,'Lienzo crudo','A',rpoly(11.0,3.6,tl=0.4),'Bordá una estrella'),
 pc('C4','Estante',1,'Fieltro beige','A',box(0,0,8.0,1.0)),
 pc('C5','Libro',3,'Retazos de colores','A',rpoly(1.4,3.4,tl=0.2)),
 pc('C6','Maceta',1,'Tela a rayas','A',trap(3.0,2.2,2.6)),
 pc('C7','Hoja de la planta',3,'Fieltro verde','A',leaf(3.2,1.2)),
]
MUSICA=[
 pc('U1','Radiograbador',1,'Tela a rayas celestes','A',rpoly(9.5,5.5,tl=1.2)),
 pc('U2','Asa del radio',1,'Fieltro beige','A',rpoly(7.0,1.2,tl=0.5)),
 pc('U3','Parlante',2,'Vichy rojo','A',ell(2.6,2.6)),
 pc('U4','Visor',1,'Fieltro amarillo','A',rpoly(3.2,1.6,tl=0.3)),
 pc('U5','Tapa de la mesa',1,'Fieltro verde','A',box(0,0,12.0,1.2)),
 pc('U6','Pata de la mesa',2,'Fieltro verde','A',box(0,0,1.1,5.5)),
 pc('U7','Alfombra ovalada',1,'Vichy celeste','A',ell(14.0,5.0)),
 pc('U8','Bola de disco',1,'Tela plateada o a cuadros','A',ell(5.0,5.0)),
]
TE=[
 pc('E1','Mesa ovalada',1,'Algodón floral rosa','A',ell(12.0,4.2)),
 pc('E2','Pata de la mesa',2,'Fieltro rosa','A',box(0,0,1.4,4.5)),
 pc('E3','Alfombra',1,'Felpa o toalla amarilla','A',ell(17.0,5.2)),
 pc('E4','Estante',1,'Fieltro beige','A',box(0,0,10.0,1.0)),
 pc('E5','Pie de la lámpara',1,'Jean','A',rpoly(1.6,2.2,tl=0.3)),
 pc('E6','Pantalla de la lámpara',1,'Algodón floral','A',trap(4.0,2.2,2.6)),
 pc('E7','Librito',3,'Retazos de colores','A',rpoly(1.4,3.2,tl=0.2)),
 pc('E8','Banderín',5,'Retazos estampados','A',flag(2.6,3.2)),
 pc('E9','Taza',2,'Fieltro lila y blanco','A',rpoly(2.0,1.6,tl=0.3,br=0.8,bl=0.8)),
]
TOBOGAN=[
 pc('O1','Copa del árbol',1,'Vichy verde','A',cloud(6.5,4.5)),
 pc('O2','Tronco',1,'Corderoy marrón','A',box(0,0,2.2,13.0)),
 pc('O3','Rampa del tobogán',1,'Fieltro amarillo con borde rosa','A',wave(12.5,2.8,0.35)),
 pc('O4','Larguero de la escalera',2,'Fieltro azul','A',box(0,0,0.9,8.5)),
 pc('O5','Peldaño',4,'Fieltro azul','A',box(0,0,3.1,0.8)),
 pc('O6','Sol',1,'Vichy amarillo','A',ell(4.0,4.0)),
 pc('O7','Pastito',3,'Fieltro verde','A',leaf(2.2,1.0)),
]
PILETA=[
 pc('L1','Borde de la pileta',1,'Vichy celeste y blanco','A',rpoly(15.0,7.5,tl=3.7)),
 pc('L2','Agua',1,'Felpa o toalla celeste','A',ell(12.6,4.6)),
 pc('L3','Pared de la pileta',1,'Jean','A',rpoly(15.0,4.0,tl=0.4,tr=0.4,br=3.4,bl=3.4)),
 pc('L4','Sombrilla',1,'Retazos estampados','A',hill(10.0,4.5)),
 pc('L5','Palo de la sombrilla',1,'Fieltro marrón','A',box(0,0,0.7,7.5)),
 pc('L6','Hoja',2,'Fieltro verde','A',leaf(4.4,1.6)),
 pc('L7','Pastito',3,'Fieltro verde','A',leaf(2.2,1.0)),
]
ATELIER=[
 pc('R1','Marco de la ventana',1,'Algodón floral verde','A',box(0,0,7.0,6.0)),
 pc('R2','Vidrios',4,'Tela celeste a rayas','A',box(0,0,2.6,2.2)),
 pc('R3','Pata del caballete',2,'Fieltro marrón','A',box(0,0,1.1,8.5)),
 pc('R4','Travesaño',1,'Fieltro marrón','A',box(0,0,5.5,0.9)),
 pc('R5','Lienzo',1,'Lienzo crudo','A',box(0,0,7.0,6.0),'Bordá sol, árbol y flores'),
 pc('R6','Asiento del taburete',1,'Vichy azul','A',ell(5.5,1.8)),
 pc('R7','Pata del taburete',2,'Fieltro marrón','A',box(0,0,0.9,3.0)),
 pc('R8','Alfombra ovalada',1,'Algodón rojo con flores','A',ell(12.0,4.0)),
 pc('R9','Vela',1,'Fieltro blanco','A',rpoly(1.8,2.0,tl=0.3)),
]
RINCON=[
 pc('N1','Panel de la carpita',2,'Fieltro azul y mostaza','C',rtri(6.8,9.5),'Uno azul y otro mostaza, espejados'),
 pc('N2','Interior de la carpita',1,'Algodón floral','A',tri_up(6.0,8.0)),
 pc('N3','Maceta',1,'Jean','A',trap(4.0,3.0,3.2)),
 pc('N4','Hoja grande',3,'Fieltro verde','A',leaf(5.5,2.4)),
 pc('N5','Marco del cuadro',1,'Tela con florcitas rojas','A',rpoly(4.2,5.2,tl=0.3)),
 pc('N6','Lámina del cuadro',1,'Lienzo crudo','A',box(0,0,3.0,4.0)),
 pc('N7','Manta de toalla',1,'Toalla a rayas','C',rpoly(9.0,6.5,tl=0.4),'Sin relleno'),
]
BICI=[
 pc('B1','Rueda',2,'Fieltro gris','A',ring(6.6,5.0)),
 pc('B2','Cuadro de la bici',1,'Fieltro celeste','A',bike_frame()),
 pc('B3','Manubrio',1,'Fieltro marrón','A',box(0,0,2.4,0.7)),
 pc('B4','Asiento',1,'Fieltro marrón','A',rpoly(2.8,0.9,tl=0.4)),
 pc('B5','Canasta',1,'Algodón con lunares','A',rpoly(3.6,3.0,tl=0.3,br=1.4,bl=1.4)),
 pc('B6','Sol',1,'Fieltro amarillo','A',ell(3.4,3.4)),
 pc('B7','Pastito',4,'Fieltro verde','A',leaf(1.8,0.8)),
]
ACCES=[
 pc('X1','Corona',2,'Fieltro amarillo','C',crown(),'Frente y dorso'),
 pc('X2','Guitarra (ukelele)',2,'Fieltro o corderoy marrón','C',guitar(),'Frente y dorso, se rellena apenas'),
 pc('X3','Paleta de pintura',2,'Fieltro verde azulado','C',paleta(),'Frente y dorso'),
 pc('X4','Pincel',1,'Fieltro marrón','A',box(0,0,0.7,6.5)),
 pc('X5','Lámina de pintura',2,'Lienzo crudo','C',rpoly(7.0,5.0,tl=0.3),'Bordá sol, casita y tulipanes'),
 pc('X6','Osito',2,'Tela peluche o polar color miel','C',bear(),'Frente y dorso'),
 pc('X7','Panza del osito',1,'Vichy marrón','A',ell(3.0,3.4)),
 pc('X8','Almohadón',2,'Algodón floral rosa','C',rpoly(5.5,5.5,tl=0.8),'Frente y dorso, se rellena'),
 pc('X9','Gorro de fiesta',2,'Algodón rojo con lunares','C',tri_up(6.0,8.0),'Frente y dorso'),
 pc('X10','Estrella de la varita',2,'Fieltro dorado','C',star(),'Frente y dorso'),
 pc('X11','Moño',1,'Cinta o tela rosa','A',bow()),
 pc('X12','Porción de torta',2,'Fieltro marrón y blanco','C',cake(),'Frente y dorso'),
 pc('X13','Mitón',4,'Algodón estampado','C',mitten(),'Dos pares'),
 pc('X14','Capa reversible',2,'Lino violeta + algodón de lunares','C',cape(),'Una de cada tela, con cintas al cuello'),
 pc('X15','Alas de hada',2,'Algodón rosa estampado','C',wings(),'Frente y dorso, con 2 ojalitos de elástico'),
 pc('X16','Delantal de pintor',2,'Lienzo crudo','C',apron(),'Frente y forro. Bolsillo: cuadrado de vichy de 2,5 × 2,5 cm'),
 pc('X18','Camisita floreada',2,'Algodón floreado','C',shirt(),'Frente y forro'),
]

# ---------- posiciones ----------
def rot_at(g,cx,cy,rot): return center_pos(g,cx,cy,rot)
rampa=wave(12.5,2.8,0.35)
MAP_JU={
 'T':[('TJ5',(4.4,12.0)),('TJ1',(3.0,8.0)),('TJ2',(3.8,9.0)),('TJ2',(5.5,9.0)),('TJ2',(7.2,9.0)),('TJ3',(11.5,3.4)),('TJ4',(11.9,6.0)),('TJ4',(12.9,6.1)),('TJ4',(13.9,6.0)),
      ('~',[(2.0,19.0),(9.5,17.8),(17.0,19.0)]),('TJ6',(3.0,16.2)),('TJ6',(6.0,15.8)),('TJ6',(9.0,15.7)),('TJ6',(12.0,15.8)),('TJ6',(15.0,16.2))],
 'C':[('C1',(2.5,3.0)),('C2',(2.5,10.6)),('C3',(4.5,5.0)),('C4',(3.0,15.6)),('C5',(4.0,16.6)),('C5',(5.7,16.6)),('C5',(7.4,16.6)),
      ('C6',(13.0,15.6)),('C7',(13.3,18.1)),('C7',(14.3,18.2)),('C7',(15.3,18.1))],
 'U':[('U7',(1.8,1.4)),('U6',(6.8,2.7)),('U6',(16.1,2.7)),('U5',(6.0,8.2)),('U1',(7.6,9.4)),('U2',(8.4,14.9)),('U3',(8.7,10.4)),('U3',(13.2,10.4)),('U4',(11.1,10.9)),
      ('U8',(1.6,15.0)),('~',[(4.1,20.0),(4.1,21.2)]),('~',[(4.1,20.0),(4.1,15.0)])],
 'E':[('E3',(1.2,1.8)),('E1',(3.5,5.6)),('E2',(4.5,2.0)),('E2',(13.3,2.0)),('E9',(6.0,9.8)),('E9',(10.5,9.8)),
      ('E4',(6.5,14.0)),('E5',(8.0,15.0)),('E6',(7.3,17.2)),('E7',(13.5,15.0)),('E7',(15.2,15.0)),('E7',(16.9,15.0)),
      ('~',[(1.5,20.4),(10.0,18.2),(18.5,20.4)]),('E8',(2.2,17.2)),('E8',(5.0,16.4)),('E8',(14.2,17.4)),('E8',(16.4,18.0))],
 'O':[('O2',(1.4,3.0)),('O1',(0.9,15.6)),('O4',(5.2,3.0)),('O4',(7.4,3.0)),('O5',(5.2,4.0)),('O5',(5.2,6.0)),('O5',(5.2,8.0)),('O5',(5.2,10.0)),
      ('O3',rot_at(rampa,12.6,9.2,-32)),('O6',(13.8,15.4)),('O7',(10.0,2.4)),('O7',(14.0,2.0)),('O7',(17.0,2.6))]+rays(15.8,17.4,2.4,3.1,7),
 'L':[('L1',(1.5,3.0)),('L2',(2.8,5.2)),('L3',(1.5,3.0)),('L5',(10.4,10.6)),('L4',(5.4,15.6)),
      ('L6',rot_at(leaf(4.4,1.6),17.2,5.8,20)),('L6',rot_at(leaf(4.4,1.6),16.9,8.0,-12)),('L7',(2.0,1.2)),('L7',(8.0,1.0)),('L7',(14.0,1.2))],
 'R':[('R1',(1.3,15.0)),('R2',(1.9,15.5)),('R2',(4.6,15.5)),('R2',(1.9,17.9)),('R2',(4.6,17.9)),
      ('R8',(1.0,1.2)),('R3',(10.6,2.5)),('R3',(15.4,2.5)),('R4',(10.0,9.6)),('R5',(10.0,10.6)),
      ('R6',(2.6,7.0)),('R7',(3.4,4.1)),('R7',(6.0,4.1)),('R9',(4.6,8.8))],
 'N':[('N2',(5.2,3.0)),('N1',(3.6,3.0)),('N1',(8.8,3.0,'M')),('N3',(2.0,12.2)),('N4',(2.0,15.2)),('N4',(3.2,15.2)),('N4',(4.4,15.2)),
      ('N5',(13.2,15.0)),('N6',(13.8,15.6)),('N7',(10.2,2.8))],
 'B':[('B2',(4.9,5.2)),('B1',(2.0,2.3)),('B1',(11.0,2.3)),('B3',(12.0,10.4)),('B4',(7.0,10.8)),('B5',(14.8,7.4)),('B6',(14.0,15.8)),
      ('B7',(1.0,1.4)),('B7',(7.0,1.2)),('B7',(12.0,1.3)),('B7',(17.0,1.4))]+rays(15.7,17.5,2.1,2.8,7),
}
