from lib import *
from data import pc, shirt, dress, doll_body, arm, hair_girl, hair_boy, coleta
from data_av import cloud, hill
from data_ju import bow
from data_na import bow2
def overol():
    return norm(Polygon([(0,0),(2.8,0),(3.1,2.0),(3.4,0),(6.2,0),(6.2,4.4),(5.4,4.4),(5.4,9.0),(4.6,9.0),(4.6,7.0),(1.6,7.0),(1.6,9.0),(0.8,9.0),(0.8,4.4),(0,4.4)]))
def pantalon():
    return norm(Polygon([(0,0),(2.5,0),(3.1,5.2),(3.7,0),(6.2,0),(6.2,8.6),(0,8.6)]))
def piloto():
    return norm(unary_union([box(0,0,6.8,8.2),box(-2.6,3.2,9.4,6.8)]))
def capucha(): return rpoly(5.0,5.2,tl=2.5,tr=2.5,br=0.5,bl=0.5)
def bota():
    return norm(unary_union([box(0,1.6,2.0,5.2),rpoly(3.8,1.8,tl=0.8,tr=0.9,br=0.5,bl=0.5)]).buffer(0.2).buffer(-0.2))
def paraguas():
    return norm(unary_union([hill(5.4,2.4),translate(box(0,0,0.3,3.0),2.55,-3.0)]))
def pelo_largo(): return rpoly(6.4,8.2,tl=3.2,tr=3.2,br=0.8,bl=0.8)
def flequillo(): return rpoly(5.6,1.8,tl=0.8)
def rodete(): return ell(3.4,3.4)
def pelo_corto(): return rpoly(6.2,4.4,tl=3.0,tr=3.0,br=0.4,bl=0.4)

PELO=[
 pc('H1','Pelo largo (por detrás)',1,'Fieltro del color del pelo','A',pelo_largo(),'Se pega atrás de la cabeza'),
 pc('H2','Flequillo',1,'Fieltro del color del pelo','A',flequillo(),'Se pega sobre la frente'),
 pc('H3','Rodete',2,'Fieltro del color del pelo','C',rodete(),'Frente y dorso, relleno'),
 pc('H4','Pelo corto',1,'Fieltro del color del pelo','A',pelo_corto(),'Para nene o nena con pelo corto'),
 pc('H5','Moño para el pelo',1,'Cinta o fieltro','A',bow2()),
]
ROPA=[
 pc('R1','Overol',2,'Jean o gabardina','C',overol(),'Frente y espalda'),
 pc('R2','Remera rayada',2,'Algodón a rayas','C',shirt(),'Frente y espalda'),
 pc('R3','Cardigan',2,'Algodón o polar fino','C',shirt(),'Espalda entera y dos delanteros cortados al medio'),
 pc('R4','Vestido de flores',2,'Algodón floreado','C',dress(),'Frente y espalda'),
 pc('R5','Piloto de lluvia',2,'Tela amarilla','C',piloto(),'Frente y espalda'),
 pc('R6','Capucha',2,'Tela amarilla y forro de vichy','C',capucha(),'Una de cada tela'),
 pc('R7','Bota de lluvia',4,'Fieltro amarillo','C',bota(),'Dos pares'),
 pc('R8','Paraguas',2,'Vichy azul','C',paraguas(),'Frente y dorso'),
 pc('R9','Camisa de pijama',2,'Vichy o estampado','C',shirt(),'Frente y espalda'),
 pc('R10','Pantalón de pijama',2,'Vichy o estampado','C',pantalon(),'Frente y espalda'),
]
