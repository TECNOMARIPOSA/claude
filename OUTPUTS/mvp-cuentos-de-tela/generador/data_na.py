import math
from lib import *
from lib import tri
from shapely.geometry import LineString
from shapely.affinity import rotate
from data import pc, DOLL
from data_av import wave, tri_up, flag, center_pos
from data_ju import star, crown, shirt, bow, ring

def fir(w=9.0):
    t=4.6; parts=[tri_up(w,t),translate(tri_up(w*0.8,t),w*0.1,3.0),translate(tri_up(w*0.6,t),w*0.2,6.0)]
    return norm(unary_union(parts))
def flame(w=3.6,h=5.0):
    return norm(unary_union([ell(w,h*0.7),translate(tri_up(w*0.8,h*0.6),w*0.1,h*0.45)]))
def antler():
    segs=[((0,0),(0.5,3.4)),((0.2,1.5),(1.7,2.8)),((0.45,3.0),(-0.8,4.2))]
    return norm(unary_union([LineString(s).buffer(0.38,cap_style=1) for s in segs]))
def sleigh():
    return norm(Polygon([(0,3.8),(0.9,1.8),(2.0,1.0),(11.0,1.0),(12.2,2.0),(13.2,4.4),(11.6,3.7),(10.4,2.6),(2.4,2.6),(1.4,4.2)]).buffer(0.3).buffer(-0.3))
def ginger():
    return norm(unary_union([translate(ell(2.4,2.4),1.4,3.8),translate(ell(2.8,3.4),1.2,1.4),translate(ell(5.2,1.1),0,2.9),translate(ell(1.1,2.2),1.2,0),translate(ell(1.1,2.2),2.9,0)]))
def sock():
    body=box(0,2.4,3.2,8.4); foot=rpoly(6.4,3.4,tl=1.4,tr=1.4,br=0.8,bl=0.8)
    return norm(unary_union([body,foot]).buffer(0.3).buffer(-0.3))
def santahat():
    return norm(Polygon([(0,0),(6.4,0),(5.2,5.4),(4.0,8.6),(3.0,8.8),(1.8,5.0)]))
def bow2(): return scale(bow(),0.5,0.5)
def lights_bulb(): return ell(1.0,1.5)

TAPA=[
 pc('TN1','Nieve',1,'Felpa o toalla blanca','A',wave(16.8,1.9,0.35)),
 pc('TN2','Marco de la ventana',1,'Algodón crudo','A',rpoly(6.8,6.8,tl=0.4)),
 pc('TN3','Vidrio de la ventana',4,'Algodón rojo con copos','A',rpoly(2.6,2.6,tl=0.2)),
 pc('TN4','Puerta',1,'Algodón rayado rojo','A',arch(5.6,9.4)),
 pc('TN5','Corona de la puerta',1,'Fieltro verde','A',ring(3.8,2.0)),
 pc('TN6','Moño de la corona',1,'Cinta o fieltro rojo','A',bow2()),
 pc('TN7','Cartel «Feliz Navidad»',1,'Lienzo crudo','A',rpoly(6.4,3.2,tl=0.4),'Escribí el título con marcador'),
 pc('TN8','Poste del cartel',1,'Fieltro marrón','A',box(0,0,0.9,3.6)),
 pc('TN9','Bombita de luces',6,'Retazos de colores','A',lights_bulb()),
]
CARTA=[
 pc('V1','Sobre (bolsillo)',1,'Lienzo crudo','C',rpoly(15.0,10.0,tl=0.6),'Abre por arriba'),
 pc('V2','Tarjeta «Para Papá Noel»',1,'Lienzo crudo','A',rpoly(9.4,6.2,tl=0.4),'Escribí la dirección con marcador'),
 pc('V3','Sello',1,'Fieltro rojo','A',rpoly(1.8,2.2,tl=0.2)),
 pc('V4','Hoja de acebo',2,'Fieltro verde','A',leaf(2.6,1.1)),
 pc('V5','Baya de acebo',3,'Fieltro rojo','A',ell(0.8,0.8)),
 pc('V6','Cenefa del borde',1,'Tela de lunares verdes','A',box(0,0,15.0,1.2)),
 pc('V7','Solapa del sobre',1,'Lienzo crudo','A',tri(15.0,4.2)),
]
ARBOL=[
 pc('A1','Marco de la ventana',1,'Vichy azul o rojo','A',rpoly(6.8,6.8,tl=0.4)),
 pc('A2','Vidrio de la ventana',4,'Fieltro celeste','A',rpoly(2.6,2.6,tl=0.2)),
 pc('A3','Árbol',1,'Algodón verde con florcitas','A',fir(9.4)),
 pc('A4','Tronco',1,'Fieltro marrón','A',box(0,0,1.6,2.2)),
 pc('A5','Maceta',1,'Vichy rojo','A',trap(4.6,3.6,3.0)),
 pc('A6','Estrella de la punta',1,'Fieltro dorado','A',star(1.9,0.85)),
 pc('A7','Banderín',3,'Retazos estampados','A',flag(2.0,2.6)),
 pc('A8','Bolsillo «Christmas box»',1,'Algodón rosa o rojo','C',rpoly(5.2,4.4,tl=0.4),'Acá se guarda la estrella'),
]
CHIMENEA=[
 pc('H1','Cuerpo de la chimenea',1,'Corderoy o fieltro marrón','A',rpoly(14.0,11.6,tl=0.3)),
 pc('H2','Hueco del hogar',1,'Fieltro azul marino','A',rpoly(6.4,6.8,tl=0.3)),
 pc('H3','Llama grande',1,'Fieltro naranja','A',flame(4.2,5.6)),
 pc('H4','Llama chica',1,'Fieltro amarillo','A',flame(2.4,3.4)),
 pc('H5','Repisa',1,'Corderoy bordó','A',box(0,0,15.4,1.3)),
 pc('H6','Base del hogar',1,'Fieltro marrón claro','A',trap(15.4,13.4,1.5)),
 pc('H7','Tronco',2,'Fieltro marrón','A',rpoly(4.6,1.2,tl=0.5)),
 pc('H8','Hoja de la guirnalda',5,'Fieltro verde','A',leaf(4.2,1.3)),
 pc('H9','Baya',3,'Fieltro rojo','A',ell(0.9,0.9)),
 pc('H10','Ladrillito',6,'Fieltro caramelo','A',rpoly(2.0,0.9,tl=0.15)),
 pc('H11','Presilla de la media',2,'Cinta roja','A',box(0,0,0.7,1.8)),
 pc('H12','Bombita de luces',6,'Retazos de colores','A',lights_bulb()),
]
SALITA=[
 pc('S1','Alfombra',1,'Vichy verde','A',ell(9.0,5.0)),
 pc('S2','Respaldo del sillón',1,'Corderoy rojo','A',rpoly(9.4,5.6,tl=2.0,tr=2.0,br=0.3,bl=0.3)),
 pc('S3','Asiento del sillón',1,'Corderoy rojo','A',rpoly(10.4,2.6,tl=0.6)),
 pc('S4','Almohadón',1,'Algodón estampado','A',rpoly(3.2,3.2,tl=0.5)),
 pc('S5','Marco del cuadro',1,'Fieltro verde','A',rpoly(4.0,5.0,tl=0.3)),
 pc('S6','Lámina del cuadro',1,'Lienzo crudo','A',box(0,0,3.0,4.0),'Bordá una flor de Pascua'),
 pc('S7','Tapa de la mesita',1,'Fieltro marrón','A',box(0,0,4.0,0.7)),
 pc('S8','Pata de la mesita',2,'Fieltro marrón','A',box(0,0,0.55,3.2)),
 pc('S9','Vela',1,'Fieltro rojo','A',box(0,0,0.9,2.2)),
 pc('S10','Llama de la vela',1,'Fieltro amarillo','A',ell(0.9,1.4)),
]
REGALOS=[
 pc('R1','Bolsillo de regalos',1,'Algodón rojo con copos','C',rpoly(15.0,4.4,tl=2.2,tr=2.2,br=2.2,bl=2.2),'Abre por arriba'),
 pc('R2','Regalo grande',1,'Vichy rojo','A',rpoly(5.0,5.0,tl=0.3)),
 pc('R3','Regalo mediano',1,'Vichy verde','A',rpoly(4.0,4.4,tl=0.3)),
 pc('R4','Regalo chico',1,'Algodón mostaza','A',rpoly(3.4,3.0,tl=0.3)),
 pc('R5','Moñito',3,'Cinta o fieltro','A',bow2()),
 pc('R6','Estrellita',1,'Fieltro dorado','A',star(1.2,0.55)),
 pc('R7','Bolsillo «Christmas box»',1,'Algodón de estrellas','C',rpoly(5.2,4.4,tl=0.4),'Acá se guarda la estrella'),
 pc('R8','Etiqueta de regalo',2,'Lienzo crudo','A',rpoly(2.0,3.2,tl=0.2),'Escribí un nombre'),
]
RENO=[
 pc('E1','Cuerpo del reno',1,'Fieltro o corderoy color arena','A',ell(9.0,4.6)),
 pc('E2','Cuello',1,'Fieltro o corderoy color arena','A',rpoly(2.4,5.2,tl=0.6)),
 pc('E3','Cabeza',1,'Fieltro o corderoy color arena','A',ell(4.2,2.8)),
 pc('E4','Pata',4,'Fieltro marrón','A',rpoly(1.1,4.6,tl=0.4)),
 pc('E5','Cuerno',2,'Retazos marrones con florcitas','A',antler()),
 pc('E6','Oreja',1,'Fieltro color arena','A',leaf(1.6,0.8)),
 pc('E7','Nariz roja',1,'Fieltro rojo','A',ell(1.0,1.0)),
 pc('E8','Collar',1,'Vichy verde','A',box(0,0,2.2,0.7)),
 pc('E9','Cartel «Polo Norte»',1,'Lienzo crudo','A',rpoly(3.8,2.8,tl=0.3),'Escribí con marcador'),
 pc('E10','Poste del cartel',1,'Fieltro marrón y blanco','A',box(0,0,0.7,3.6)),
 pc('E11','Nieve',1,'Felpa o toalla blanca','A',wave(16.8,1.8,0.35)),
]
TRINEO=[
 pc('Z1','Trineo',1,'Algodón verde con copos','A',sleigh()),
 pc('Z2','Patín',1,'Fieltro marrón o rayas rojas','A',rpoly(13.4,1.0,tl=0.5)),
 pc('Z3','Cuerpo de Papá Noel',1,'Vichy rojo','A',rpoly(3.8,4.4,tl=1.5)),
 pc('Z4','Cabeza',1,'Algodón color piel','A',ell(2.4,2.4)),
 pc('Z5','Gorro',1,'Fieltro rojo','A',tri_up(3.6,3.4)),
 pc('Z6','Pompón',1,'Felpa blanca','A',ell(1.0,1.0)),
 pc('Z7','Barba',1,'Felpa blanca','A',ell(2.8,2.4)),
 pc('Z8','Brazo',1,'Vichy rojo','A',box(0,0,3.2,0.9)),
 pc('Z9','Guante',1,'Fieltro negro','A',ell(1.2,1.2)),
 pc('Z10','Saco de regalos',1,'Algodón estampado','A',ell(4.6,5.4)),
 pc('Z11','Moño del saco',1,'Cinta verde','A',bow2()),
 pc('Z12','Nieve',1,'Felpa o toalla blanca','A',wave(16.8,1.8,0.35)),
]
NIEVE=[
 pc('N1','Base del muñeco',1,'Felpa o toalla blanca','A',ell(6.4,6.0)),
 pc('N2','Cuerpo del muñeco',1,'Felpa o toalla blanca','A',ell(4.8,4.6)),
 pc('N3','Cabeza del muñeco',1,'Felpa o toalla blanca','A',ell(3.4,3.4)),
 pc('N4','Sombrero',1,'Fieltro negro','A',rpoly(2.4,2.6,tl=0.3)),
 pc('N5','Ala del sombrero',1,'Fieltro negro','A',rpoly(3.8,0.6,tl=0.25)),
 pc('N6','Bufanda',1,'Vichy rojo','A',box(0,0,3.6,0.9)),
 pc('N7','Zanahoria',1,'Fieltro naranja','A',tri_up(0.9,1.8)),
 pc('N8','Pino',2,'Fieltro verde oscuro','A',fir(5.2)),
 pc('N9','Estrella del cielo',5,'Fieltro amarillo','A',star(0.9,0.4)),
 pc('N10','Luna',1,'Fieltro crema','A',ell(2.6,2.6)),
 pc('N11','Nieve',1,'Felpa o toalla blanca','A',wave(16.8,1.8,0.35)),
]
ACCES=[
 pc('X1','Gorro de Papá Noel',2,'Fieltro o algodón rojo','C',santahat(),'Frente y dorso'),
 pc('X2','Pompón del gorro',2,'Felpa blanca','C',ell(2.0,2.0),'Frente y dorso, relleno'),
 pc('X3','Puño del gorro',2,'Felpa blanca','C',rpoly(6.6,1.8,tl=0.3),'Se cose en el borde de abajo'),
 pc('X4','Corona verde',2,'Algodón verde estampado','C',crown(),'Frente y dorso, con cinta'),
 pc('X5','Media navideña',4,'Vichy verde y algodón rojo','C',sock(),'Dos medias, frente y dorso'),
 pc('X6','Puño de la media',2,'Felpa blanca','C',rpoly(3.6,1.4,tl=0.3)),
 pc('X7','Galletita de jengibre',2,'Fieltro caramelo','C',ginger(),'Bordala con puntito'),
 pc('X8','Regalito',2,'Algodón de copos','C',rpoly(4.2,4.2,tl=0.5),'Frente y dorso, relleno'),
 pc('X9','Libro de villancicos',2,'Vichy rojo y lienzo crudo','C',rpoly(4.4,3.2,tl=0.3),'Frente y dorso'),
 pc('X10','Suéter navideño',2,'Algodón rojo o verde','C',shirt(),'Frente y forro'),
]

def mid(g,cx,cy,rot=0): return center_pos(g,cx,cy,rot)
_lf=leaf(4.2,1.3)
MAP_NA={
 'TN':[('TN1',(1.6,1.0)),('TN2',(2.4,13.0)),('TN3',(2.9,13.5)),('TN3',(6.0,13.5)),('TN3',(2.9,16.6)),('TN3',(6.0,16.6)),
       ('TN4',(11.4,2.6)),('TN5',(12.5,7.4)),('TN6',(12.6,9.6)),('TN7',(2.6,6.6)),('TN8',(4.0,3.0)),
       ('~',[(10.0,20.6),(12.5,19.3),(15.0,19.6),(17.5,20.6)]),('TN9',(10.4,18.0)),('TN9',(11.9,17.6)),('TN9',(13.4,17.4)),('TN9',(14.9,17.6)),('TN9',(16.4,18.0)),('TN9',(17.2,18.6))],
 'V':[('V1',(2.6,3.0)),('V7',(2.6,13.0)),('V6',(2.6,11.5)),('V2',(5.2,5.4)),('V3',(15.4,9.0)),('V4',(3.0,8.0)),('V4',(3.9,8.3)),('V5',(3.3,7.4)),('V5',(4.1,7.5)),('V5',(3.7,6.9))],
 'A':[('A1',(1.6,9.6)),('A2',(2.1,10.1)),('A2',(5.2,10.1)),('A2',(2.1,13.2)),('A2',(5.2,13.2)),
      ('A3',(8.2,5.6)),('A4',(12.0,3.6)),('A5',(10.9,0.9)),('A6',(11.5,16.2)),
      ('~',[(1.8,20.8),(4.6,19.6),(7.4,20.8)]),('A7',(2.0,18.0)),('A7',(4.2,17.6)),('A7',(6.4,18.0)),('A8',(2.0,2.4))],
 'H':[('H1',(3.2,3.4)),('H2',(6.6,3.4)),('H6',(2.4,1.8)),('H3',(8.2,4.6)),('H4',(9.1,5.2)),('H7',(6.8,3.7,12)),('H7',(9.4,3.5,-8)),
      ('H5',(2.4,15.0)),
      ('H8',mid(_lf,4.4,16.9,90)),('H8',mid(_lf,6.9,16.9,90)),('H8',mid(_lf,9.4,16.9,90)),('H8',mid(_lf,11.9,16.9,90)),('H8',mid(_lf,14.4,16.9,90)),
      ('H9',(8.4,17.0)),('H9',(9.3,17.3)),('H9',(8.8,17.8)),
      ('H10',(4.0,12.0)),('H10',(7.0,12.4)),('H10',(10.0,12.0)),('H10',(13.0,12.4)),('H10',(4.4,8.6)),('H10',(14.2,8.8)),
      ('H11',(4.6,13.4)),('H11',(13.6,13.4)),
      ('~',[(2.0,20.8),(7.0,19.9),(11.0,20.2),(18.0,20.8)]),('H12',(4.0,18.6)),('H12',(6.6,18.4)),('H12',(9.0,18.6)),('H12',(12.0,18.8)),('H12',(14.6,18.6)),('H12',(17.0,19.0))],
 'S':[('S1',(3.0,0.9)),('S2',(2.6,6.0)),('S3',(2.0,3.8)),('S4',(3.2,6.6)),('S5',(7.0,14.0)),('S6',(7.5,14.5)),('S7',(13.6,8.6)),('S8',(14.0,5.4)),('S8',(16.6,5.4)),('S9',(15.0,9.4)),('S10',(15.1,11.7))],
 'R':[('R1',(3.0,2.6)),('R2',(4.0,7.0)),('R3',(8.8,7.0)),('R4',(5.5,12.2)),('R5',(5.6,12.9)),('R5',(4.9,9.4)),('R5',(9.2,9.9)),
      ('R6',(10.6,13.4)),('R7',(13.6,13.2)),('R8',(13.5,8.2)),('R8',(15.9,8.2))],
 'E':[('E11',(1.2,0.9)),('E1',(5.6,7.2)),('E2',(6.4,10.4)),('E3',(4.0,13.6)),('E4',(12.7,2.8)),('E4',(11.4,2.8)),('E4',(6.5,2.8)),('E4',(5.1,2.8)),
      ('E5',(4.4,15.6,'M')),('E5',(2.2,15.6,'M')),('E6',(8.2,14.6,'M')),('E7',(3.2,13.7)),('E8',(5.8,10.2)),('E9',(14.2,6.4)),('E10',(15.7,3.0)),
      ('~',[(14.4,9.8),(16.4,10.9),(18.2,10.3)])],
 'Z':[('Z12',(1.6,0.9)),('Z2',(3.0,2.0)),('Z1',(4.0,3.6)),('Z3',(9.5,5.2)),('Z4',(10.3,9.2)),('Z7',(10.0,8.4)),('Z5',(10.2,11.2)),('Z6',(13.2,14.2)),('Z8',(6.6,7.8)),('Z9',(5.5,7.7)),('Z10',(13.5,5.6)),('Z11',(14.6,10.4)),
      ('~',[(5.5,8.2),(3.8,8.6),(2.0,8.4)])],
 'N':[('N11',(0.9,0.9)),('N1',(4.0,2.4)),('N2',(4.7,7.8)),('N3',(5.4,11.4)),('N4',(5.9,14.6)),('N5',(5.2,14.1)),('N6',(5.4,11.0)),('N7',mid(tri_up(0.9,1.8),7.6,12.9,-90)),
      ('N8',(9.8,2.2)),('N8',(13.2,3.8)),('N10',(13.6,16.6)),('N9',(2.4,17.0)),('N9',(5.2,19.0)),('N9',(8.8,18.2)),('N9',(11.2,20.0)),('N9',(16.6,13.8))],
}
