from lib import *

# ------------------ MUÑECA ------------------
def doll_body():
    head=translate(ell(5.6,5.6),-0.3,9.4)
    neck=box(1.4,8.6,3.6,10.0)
    torso=translate(rpoly(5.0,5.2,tl=1.3,tr=1.3,br=0.2,bl=0.2),0,4.4)
    legL=rpoly(2.35,4.9,tl=0.3,tr=0.3,br=1.1,bl=1.1)
    legR=translate(legL,2.65,0)
    return norm(unary_union([head,neck,torso,legL,legR]))
def arm(): return rpoly(2.2,6.0,tl=1.1,tr=1.1,br=1.1,bl=1.1)
def hair_girl(): return rpoly(6.0,3.6,tl=3.0,tr=3.0,br=0.4,bl=0.4)
def hair_boy():  return rpoly(6.0,4.0,tl=3.0,tr=3.0,br=0.3,bl=0.8)
def coleta(): return ell(2.0,3.4)
def dress():
    L=[(0,0),(9.2,0),(7.2,4.8),(6.2,5.1),(6.4,6.8)]
    neck=[(5.5,6.8),(4.6,5.9),(3.7,6.8)]
    R=[(2.8,6.8),(3.0,5.1),(2.0,4.8)]
    return norm(Polygon(L+neck+R))
def collar(): return ring_half(5.0,3.6,2.8,2.0)
def shirt():
    return norm(Polygon([(1.9,0),(7.3,0),(7.3,4.2),(9.3,3.6),(9.8,5.2),(7.3,6.7),(5.9,6.7),(4.9,5.8),(3.9,6.7),(2.5,6.7),(0.0,5.2),(0.5,3.6),(1.9,4.2)]))
def shorts():
    return norm(Polygon([(0,0),(2.8,0),(3.1,2.0),(3.4,0),(6.2,0),(5.9,4.4),(0.3,4.4)]))

# ------------------ piezas por sección ------------------
# (id, nombre, cantidad, tela, tipo('A' aplique sin margen / 'C' cosida con margen), geometría)
def pc(i,n,q,t,k,g,note=''): return dict(id=i,name=n,qty=q,tela=t,kind=k,g=norm(g),note=note)

DOLL=[
 pc('M1','Cuerpo',2,'Lino o algodón color piel','C',doll_body(),'Frente y espalda'),
 pc('M2','Brazo',4,'Lino o algodón color piel','C',arm(),'Dos pares'),
 pc('M3','Pelo de la nena',1,'Fieltro marrón','A',hair_girl(),'Se cose sobre la cabeza'),
 pc('M4','Coleta',4,'Fieltro marrón','C',coleta(),'Dos coletas, cada una de 2 piezas'),
 pc('M5','Pelo del nene',1,'Fieltro marrón oscuro','A',hair_boy(),''),
 pc('M6','Vestido',2,'Algodón celeste con lunares','C',dress(),'Frente y espalda'),
 pc('M7','Cuello redondo',2,'Algodón blanco','C',collar(),'Dos medias lunas'),
 pc('M8','Remera',2,'Felpa o algodón celeste','C',shirt(),'Frente y espalda'),
 pc('M9','Short',2,'Jean o gabardina azul','C',shorts(),'Frente y espalda'),
]

TAPA=[
 pc('T1','Marco de la ventana',1,'Vichy celeste','A',box(0,0,8.4,8.4)),
 pc('T2','Vidrios de la ventana',4,'Algodón estampado floral','A',box(0,0,3.0,3.0)),
 pc('T3','Puerta',1,'Jean o tela rayada azul','A',arch(7.6,13.0)),
 pc('T4','Maceta',1,'Tela a rayas','A',trap(5.2,3.8,4.2)),
 pc('T5','Hoja de la planta',3,'Fieltro verde','A',leaf(5.5,2.0)),
]
DORM=[
 pc('D1','Cabecera de la cama',1,'Algodón celeste con lunares','A',rpoly(10,16,tl=2.4,tr=2.4,br=0.5,bl=0.5)),
 pc('D2','Almohada',2,'Algodón crudo','C',rpoly(6.4,4.6,tl=1.8),'Frente y dorso, se rellena'),
 pc('D3','Frazada-bolsillo',1,'Algodón floral','C',rpoly(9.0,9.5,tl=0.6,tr=0.6,br=1.0,bl=1.0),'Acá se mete la muñeca'),
 pc('D4','Cómoda',1,'Algodón estampado chiquito','A',rpoly(8.0,6.5,tl=0.5)),
 pc('D5','Cajón',2,'Jean celeste','A',rpoly(6.4,2.4,tl=0.3)),
 pc('D6','Pata de la cómoda',2,'Fieltro marrón','A',box(0,0,1.4,1.2)),
 pc('D7','Florero',1,'Fieltro mostaza','A',rpoly(2.4,3.4,tl=0.9,tr=0.9,br=0.3,bl=0.3)),
 pc('D8','Hoja de la ramita',4,'Fieltro verde','A',leaf(2.6,1.2)),
 pc('D9','Cajita',1,'Vichy rosa','A',rpoly(3.6,2.6,tl=0.3)),
 pc('D10','Estante',1,'Fieltro marrón','A',box(0,0,8.0,1.0)),
 pc('D11','Librito',3,'Retazos lisos o estampados','A',rpoly(1.4,3.0,tl=0.2)),
]
BANO=[
 pc('B1','Bañera',1,'Algodón floral','A',rpoly(13,6.8,tl=0.5,tr=0.5,br=3.3,bl=3.3)),
 pc('B2','Pata de la bañera',2,'Fieltro marrón','A',trap(1.8,1.2,2.0)),
 pc('B3','Cortina de ducha',1,'Tela liviana lila (voile o satén)','C',curtain(9.0,6.4),'Se frunce arriba con el cordón'),
 pc('B4','Toalla',1,'Toalla de felpa o polar','A',rpoly(5.0,5.5,tl=0.4)),
 pc('B5','Alfombrita ovalada',2,'Lienzo con rayas','C',ell(8.0,3.6),'Frente y dorso, sin relleno'),
 pc('B6','Bolsa',2,'Algodón celeste con lunares','C',rpoly(4.0,4.8,tl=0.3,br=0.5,bl=0.5),'Frente y dorso'),
 pc('B7','Asa de la bolsa',1,'Cinta o tira de tela','A',box(0,0,4.0,0.8)),
 pc('B8','Hoja larga',2,'Vichy verde','A',leaf(6.5,2.0)),
]
LIVING=[
 pc('L1','Marco de la ventana',1,'Lino claro','A',box(0,0,6.0,6.0)),
 pc('L2','Vidrios',4,'Algodón floral celeste','A',box(0,0,2.2,2.2)),
 pc('L3','Cortina',2,'Corderoy o algodón rojo','A',curtain(2.6,7.0,0.4)),
 pc('L4','Lazo de la cortina',2,'Cinta o fieltro crudo','A',box(0,0,1.0,3.0)),
 pc('L5','Respaldo del sillón',1,'Algodón crudo con lunares verdes','A',rpoly(11,8.5,tl=4.0,tr=4.0,br=0.8,bl=0.8)),
 pc('L6','Brazo del sillón',2,'Algodón crudo con lunares verdes','A',rpoly(2.4,4.8,tl=1.2,tr=1.2,br=0.4,bl=0.4)),
 pc('L7','Asiento del sillón',1,'Algodón crudo con lunares verdes','A',rpoly(6.4,3.4,tl=0.8)),
 pc('L8','Cojín',2,'Algodón floral rojo','C',rpoly(3.6,3.6,tl=0.8),'Frente y dorso, se rellena'),
 pc('L9','Pata del sillón',2,'Fieltro marrón','A',box(0,0,1.2,1.0)),
 pc('L10','Pantalla de la lámpara',1,'Vichy rosa','A',trap(4.8,3.0,3.6)),
 pc('L11','Pie de la lámpara',1,'Tela rayada celeste','A',box(0,0,0.9,8.6)),
 pc('L12','Base de la lámpara',1,'Jean','A',norm(ell(4.8,1.8).intersection(box(0,0,4.8,1.8)))),
]
COMEDOR=[
 pc('C1','Mesa con mantel',1,'Vichy azul','A',rpoly(13,7.0,tl=0.3,tr=0.3,br=0.6,bl=0.6)),
 pc('C2','Pata de la mesa',2,'Fieltro beige','A',box(0,0,1.3,4.5)),
 pc('C3','Respaldo de la silla',2,'Corderoy mostaza','A',rpoly(3.8,5.5,tl=0.9)),
 pc('C4','Asiento de la silla',2,'Corderoy mostaza','A',rpoly(4.8,1.8,tl=0.5)),
 pc('C5','Pata de la silla',4,'Fieltro beige','A',box(0,0,1.0,3.0)),
 pc('C6','Libro: tapa',2,'Algodón mostaza con lunares','C',rpoly(4.4,3.4,tl=0.3),'Frente y dorso'),
 pc('C7','Marco del cuadro',1,'Vichy azul','A',rpoly(4.2,5.2,tl=0.3)),
 pc('C8','Lámina del cuadro',1,'Lienzo crudo (bordá una ramita)','A',box(0,0,3.0,4.0)),
 pc('C9','Plato',2,'Fieltro blanco o crudo','A',ell(2.6,2.6)),
 pc('C10','Pantalla colgante',1,'Vichy rosa','A',semicircle(4.6,2.4)),
]
HOBBIES=[
 pc('H1','Lienzo del caballete',1,'Lienzo crudo','A',rpoly(7.0,8.0,tl=0.4)),
 pc('H2','Pintura',1,'Retazos (bordá o pintá con fibra para tela)','A',box(0,0,5.5,6.5)),
 pc('H3','Pata del caballete',2,'Fieltro marrón','A',box(0,0,1.1,9.0)),
 pc('H4','Travesaño',1,'Fieltro marrón','A',box(0,0,5.0,0.9)),
 pc('H5','Canasta',1,'Tela rústica o yute','A',rpoly(7.0,5.0,tl=0.4,tr=0.4,br=2.0,bl=2.0)),
 pc('H6','Ovillo',3,'Fieltros de colores','A',ell(3.2,3.2)),
 pc('H7','Estante',1,'Fieltro marrón','A',box(0,0,8.0,1.0)),
 pc('H8','Frasco',3,'Fieltro celeste (o tela transparente)','A',rpoly(1.8,3.0,tl=0.5,tr=0.5,br=0.3,bl=0.3)),
 pc('H9','Banderín',5,'Retazos estampados','A',tri(2.8,3.4)),
 pc('H10','Pelota',2,'Fieltro rojo y amarillo','A',ell(3.0,3.0)),
]
PLACARD=[
 pc('P1','Interior del placard',1,'Algodón estampado chiquito','A',rpoly(15.6,18.0,tl=0.6)),
 pc('P2','Puerta del placard',2,'Jean o gabardina celeste','C',rpoly(7.8,16.0,tl=0.6),'Cada puerta: 2 piezas (frente y dorso)'),
 pc('P3','Percha',3,'Fieltro marrón','A',trap(4.0,0.6,2.0)),
 pc('P4','Cajón de abajo',1,'Jean','A',rpoly(13.0,3.4,tl=0.4)),
 pc('P5','Zapatito',4,'Fieltro rojo y mostaza','A',rpoly(2.8,1.8,tl=0.8,tr=0.8,br=0.2,bl=0.2)),
]

# ------------------ posiciones en la página (20 × 22 cm, origen abajo-izq) ------------------
def at(lst): return {k:v for k,v in lst}
MAP={
 'T':[('T3',(10.6,2.0)),('T1',(1.6,11.5)),('T4',(3.4,2.4)),('T5',(3.2,6.2)),('T5',(4.5,6.5)),('T5',(5.8,6.2)),
      ('T2',(2.5,12.4)),('T2',(6.1,12.4)),('T2',(2.5,16.0)),('T2',(6.1,16.0))],
 'D':[('D1',(9.0,2.6)),('D2',(10.8,15.2)),('D3',(9.5,2.9)),('D4',(1.0,2.8)),('D5',(1.8,3.3)),('D5',(1.8,6.1)),
      ('D6',(1.6,1.6)),('D6',(6.0,1.6)),('D7',(1.8,9.4)),('D8',(2.4,12.6)),('D9',(5.0,9.4)),
      ('D10',(1.0,14.4)),('D11',(1.8,15.4)),('D11',(3.4,15.4)),('D11',(5.0,15.4))],
 'B':[('B1',(3.0,7.2)),('B2',(4.6,5.4)),('B2',(12.6,5.4)),('B3',(5.5,13.8)),('B4',(10.2,8.3)),('B5',(5.5,1.6)),
      ('B6',(15.2,1.8)),('B7',(15.6,6.8)),('B8',(1.2,14.5)),('B8',(16.6,14.0))],
 'L':[('L1',(7.0,15.0)),('L2',(7.5,15.5)),('L2',(10.2,15.5)),('L2',(7.5,18.0)),('L2',(10.2,18.0)),
      ('L3',(4.4,14.0)),('L3',(12.8,14.0)),('L4',(3.2,15.0)),('L4',(15.8,15.0)),
      ('L5',(1.0,4.4)),('L6',(1.0,4.4)),('L6',(9.6,4.4)),('L7',(3.8,4.4)),('L8',(5.8,8.4)),
      ('L9',(2.2,3.4)),('L9',(9.6,3.4)),('L10',(14.6,11.6)),('L11',(16.55,3.0)),('L12',(14.6,1.4))],
 'C':[('C1',(1.0,6.2)),('C2',(2.2,1.7)),('C2',(10.8,1.7)),('C3',(15.2,7.8)),('C4',(14.6,6.0)),
      ('C5',(14.8,3.0)),('C5',(18.0,3.0)),('C6',(3.5,12.0)),('C7',(5.2,15.5)),('C8',(5.8,16.1)),
      ('C9',(8.5,13.2)),('C9',(10.0,13.2)),('C10',(12.0,18.0))],
 'H':[('H1',(2.2,9.5)),('H2',(2.9,10.2)),('H3',(2.8,1.4)),('H3',(6.4,1.4)),('H4',(2.2,6.2)),
      ('H5',(11.0,2.2)),('H6',(11.2,6.6)),('H6',(14.5,6.6)),('H6',(12.9,9.4)),
      ('H7',(10.5,14.0)),('H8',(11.2,15.0)),('H8',(13.4,15.0)),('H8',(15.6,15.0)),
      ('H9',(2.0,18.0)),('H9',(5.2,18.0)),('H9',(8.4,18.0)),('H9',(11.6,18.0)),('H9',(14.8,18.0)),
      ('H10',(8.0,1.4)),('H10',(8.6,4.8))],
 'P':[('P1',(2.2,2.0)),('P2',(2.2,3.0)),('P2',(10.0,3.0)),('P3',(4.0,14.0)),('P3',(8.0,14.0)),('P3',(12.0,14.0)),
      ('P4',(3.5,3.2)),('P5',(4.2,1.0)),('P5',(7.5,1.0)),('P5',(11.0,1.0)),('P5',(14.2,1.0))],
}
