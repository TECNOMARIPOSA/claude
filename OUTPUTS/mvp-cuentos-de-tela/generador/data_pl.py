import math
from lib import *
from shapely.affinity import rotate
from data import pc, shorts
from data_av import cloud, hill, wave, tri_up, rtri, flag, rays, center_pos
from data_ju import star
from data_na import mid

def wedge(w,h): return Polygon([(0,h),(w,h),(w/2,0)])
def trajeb():
    return norm(Polygon([(0.2,0),(5.0,0),(4.8,4.8),(4.0,4.8),(3.7,7.0),(1.5,7.0),(1.2,4.8),(0.4,4.8)]))
def sombrero():
    return norm(unary_union([ell(9.0,2.6),translate(rpoly(4.6,3.4,tl=1.8,tr=1.8,br=0.2,bl=0.2),2.2,1.3)]))
def balde(): return trap(6.0,4.6,4.6)
def conchita(): return norm(semicircle(3.2,2.8))

TAPA=[
 pc('TP1','Mar',1,'Algodón o lino celeste','A',wave(17.2,7.0,0.6)),
 pc('TP2','Arena',1,'Toalla o felpa crema','A',wave(17.2,5.0,0.6)),
 pc('TP3','Sol',1,'Fieltro amarillo','A',ell(4.2,4.2)),
 pc('TP4','Nube',1,'Fieltro blanco','A',cloud(6.0,2.8)),
 pc('TP5','Cartel «Verano»',1,'Lienzo crudo','A',rpoly(8.0,3.0,tl=0.4),'Escribí con marcador'),
 pc('TP6','Sombrilla',1,'Vichy celeste','A',hill(7.0,3.2)),
 pc('TP7','Palo de la sombrilla',1,'Fieltro marrón','A',box(0,0,0.5,5.0)),
]
BOLSA=[
 pc('B1','Bolso (bolsillo)',1,'Algodón a rayas celestes','C',rpoly(13.0,10.0,tl=0.8),'Abre por arriba'),
 pc('B2','Asa',1,'Cinta o fieltro beige','A',ring_half(9.0,7.0,7.6,5.8)),
 pc('B3','Franja',3,'Algodón blanco','A',box(0,0,13.0,1.0)),
 pc('B4','Estrella de mar',1,'Fieltro amarillo','A',star(2.6,1.2)),
 pc('B5','Caracola',1,'Fieltro rosa claro','A',conchita()),
 pc('B6','Pelota',1,'Fieltro rojo','A',ell(3.6,3.6)),
 pc('B7','Arena',1,'Toalla o felpa crema','A',wave(17.2,1.8,0.4)),
]
SOMBRILLA=[
 pc('S1','Sombrilla',1,'Algodón celeste a rayas','A',hill(12.0,5.0)),
 pc('S2','Gajo',3,'Algodón blanco','A',wedge(3.2,5.0)),
 pc('S3','Palo',1,'Fieltro marrón','A',box(0,0,0.7,9.5)),
 pc('S4','Sol',1,'Vichy amarillo','A',ell(3.4,3.4)),
 pc('S5','Nube',1,'Fieltro blanco','A',cloud(5.0,2.4)),
 pc('S6','Arena',1,'Toalla o felpa crema','A',wave(17.6,6.5,0.6)),
 pc('S7','Manta',1,'Vichy azul','A',rpoly(9.0,5.8,tl=0.3)),
 pc('S8','Pedacito de mar',1,'Algodón celeste','A',wave(3.4,8.0,0.5)),
]
MAR=[
 pc('M1','Mar',1,'Algodón celeste y azul','A',wave(17.2,9.5,0.8)),
 pc('M2','Espuma',1,'Toalla blanca','A',wave(17.2,1.6,0.5)),
 pc('M3','Arena',1,'Toalla o felpa crema','A',wave(17.2,6.5,0.7)),
 pc('M4','Castillo',1,'Fieltro arena','A',rpoly(8.0,4.6,tl=0.3)),
 pc('M5','Torre',2,'Fieltro arena','A',rpoly(2.4,6.2,tl=0.3)),
 pc('M6','Puerta',1,'Fieltro marrón','A',arch(2.4,3.2)),
 pc('M7','Bandera del castillo',1,'Algodón amarillo','A',flag(1.8,2.2)),
 pc('M8','Palito de la bandera',1,'Fieltro marrón','A',box(0,0,0.35,2.8)),
 pc('M9','Casco del velero',1,'Fieltro azul marino','A',trap(8.0,5.6,2.2)),
 pc('M10','Vela grande',1,'Algodón floreado','A',rtri(3.8,5.0)),
 pc('M11','Vela chica',1,'Algodón blanco','A',rtri(2.8,4.0,left=False)),
 pc('M12','Mástil',1,'Fieltro marrón','A',box(0,0,0.35,5.5)),
 pc('M13','Bandera del velero',1,'Fieltro azul','A',flag(1.6,1.8)),
 pc('M14','Nube',1,'Fieltro blanco','A',cloud(5.0,2.4)),
 pc('M15','Estrella de mar',1,'Fieltro amarillo','A',star(1.9,0.85)),
 pc('M16','Caracola',1,'Fieltro rosa claro','A',conchita()),
]
ATARDECER=[
 pc('A1','Sol',1,'Fieltro naranja','A',hill(10.0,5.0)),
 pc('A2','Mar',1,'Algodón azul','A',wave(17.6,6.8,0.7)),
 pc('A3','Reflejo del sol',3,'Fieltro amarillo','A',box(0,0,6.0,0.6)),
 pc('A4','Tronco de la palmera',1,'Fieltro marrón','A',rpoly(1.0,8.0,tl=0.5)),
 pc('A5','Hoja de la palmera',5,'Fieltro verde','A',leaf(4.6,1.4)),
 pc('A6','Nube',2,'Fieltro rosa claro','A',cloud(4.6,2.0)),
 pc('A7','Arena',1,'Toalla o felpa crema','A',wave(17.6,3.0,0.5)),
 pc('A8','Cartel «Fin»',1,'Lienzo crudo','A',rpoly(5.0,2.4,tl=0.3),'Escribí «Fin»'),
]
ACCES=[
 pc('X1','Bolso de playa',2,'Algodón a rayas','C',rpoly(7.0,6.0,tl=0.5),'Frente y dorso'),
 pc('X2','Sombrero de playa',2,'Lienzo o algodón crudo','C',sombrero(),'Frente y dorso'),
 pc('X3','Balde',2,'Fieltro rojo o amarillo','C',balde(),'Frente y dorso'),
 pc('X4','Pelota',2,'Fieltro de colores','C',ell(4.4,4.4),'Frente y dorso, se rellena'),
 pc('X5','Toalla',2,'Toalla o felpa','C',rpoly(9.0,6.0,tl=0.3),'Frente y dorso'),
 pc('X6','Traje de baño',2,'Algodón estampado','C',trajeb(),'Frente y espalda (muñeca)'),
 pc('X7','Short de baño',2,'Algodón celeste','C',shorts(),'Frente y espalda (muñeco)'),
]
MAP_PL={
 'TP':[('TP1',(1.6,5.4)),('TP2',(1.6,1.0)),('TP3',(12.4,15.6)),('TP4',(2.6,16.6)),('TP5',(2.8,1.8)),('TP7',(15.4,2.6)),('TP6',(11.9,7.6))]+rays(14.5,17.7,2.5,3.4,10,0,324),
 'B':[('B7',(1.6,0.9)),('B1',(3.5,2.2)),('B2',(5.5,12.0)),('B3',(4.5,4.0)),('B3',(4.5,6.4)),('B3',(4.5,8.8)),('B4',(1.8,14.8)),('B5',(15.0,14.6)),('B6',(5.8,17.0))],
 'S':[('S6',(0.8,0.9)),('S1',(4.4,13.4)),('S2',(5.0,14.0)),('S2',(8.0,14.0)),('S2',(11.0,14.0)),('S3',(10.0,3.9)),('S4',(1.2,16.6)),('S5',(13.4,18.4)),('S7',(1.6,2.6)),('S8',(14.6,4.6))]+rays(2.9,18.3,2.1,2.9,8,0,300),
 'M':[('M1',(1.6,6.8)),('M2',(1.6,6.2)),('M3',(1.6,0.9)),('M5',(4.6,2.2)),('M5',(12.6,2.2)),('M4',(5.8,2.2)),('M6',(8.6,2.4)),('M8',(9.4,6.6)),('M7',(9.7,9.2)),
      ('M9',(10.8,13.0)),('M12',(14.5,15.2)),('M10',(10.6,15.6)),('M11',(15.0,15.6)),('M13',(14.4,20.2)),('M14',(2.8,18.4)),('M15',(15.0,1.8)),('M16',(1.8,1.6))],
 'A':[('A1',(4.2,8.6)),('A2',(0.8,3.2)),('A3',(6.0,8.2)),('A3',(6.8,7.2)),('A3',(7.5,6.2)),('A7',(0.8,0.9)),('A4',(14.2,4.4)),('A6',(2.4,16.0)),('A6',(8.0,17.6)),('A8',(2.6,1.4)),
      ('A5',mid(leaf(4.6,1.4),14.0,14.0,150)),('A5',mid(leaf(4.6,1.4),16.4,14.3,30)),('A5',mid(leaf(4.6,1.4),12.2,13.0,115)),('A5',mid(leaf(4.6,1.4),16.8,12.5,60)),('A5',mid(leaf(4.6,1.4),14.7,15.2,90)),
      ('~',[(2.0,20.0),(2.8,20.5),(3.6,20.0)]),('~',[(5.0,19.4),(5.8,19.9),(6.6,19.4)]),('~',[(10.5,20.6),(11.3,21.1),(12.1,20.6)])],
}
