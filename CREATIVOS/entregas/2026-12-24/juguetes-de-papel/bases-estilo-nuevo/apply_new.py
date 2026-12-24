exec(open('style_defs.py').read())
import sys; sys.path.insert(0,'/home/user/claude/CREATIVOS/entregas/2026-12-24/juguetes-de-papel/bases')
B='/tmp/claude-0/s/195903057472/scratchpad/'
BL=(30,90,230)
BURST=[('+3',66,RED,6),('BONOS',42,BLK,0),('GRATIS',42,BLK,0)]
SUB='Imprimí · Cortá · Doblá · Jugá'
ADS={
 'REC_01':(B+'vib2/rec1.png','Más de 2000',[('Juguetes',RED),('de Papel',BL)],SUB),
 'REC_02':(B+'rec/v2.png','Princesas y hadas',[('de',RED),('Papel',BL)],SUB),
 'REC_03':(B+'vib2/rec3.png','Tus propios',[('Superhéroes',RED),('de papel',BL)],SUB),
 'REC_04':(B+'rec/v4.png','Una tarde en familia',[('Manualidades',RED),('de papel',BL)],SUB),
 'REC_05':('b5_crop.png','De una hoja a',[('tu propio',RED),('héroe',BL)],SUB),
 'VAC_01':(B+'vib2/vac1.png','60 días de vacaciones.',[('¿Ya sabés',RED),('qué hacer?',BL)],'+2000 juguetes de papel para imprimir'),
 'VAC_02':(B+'vib2/vac2.png','Para el auto,',[('la playa',RED),('y el hotel',BL)],'Juguetes de papel para imprimir'),
 'VAL_01':(B+'vib2/val1.png','Un juguete dura una semana.',[('Esto,',RED),('mil tardes.',BL)],'+2000 juguetes de papel para imprimir'),
 'CAT_02':(B+'vib2/cat1.png','Más de 2000',[('Juguetes',RED),('de Papel',BL)],'Para imprimir en casa'),
 'VAL_03':(B+'vib2/val3.png','¿Cuántos juguetes caben',[('en una',RED),('impresora?',BL)],'+2000 juguetes de papel para imprimir'),
 'CUL_01':(B+'vib2/h17.png','Un plan B',[('para las',RED),('tardes',BL)],SUB),
 'CUL_02':(B+'vib2/h19.png','Vos trabajás.',[('Él',RED),('arma.',BL)],SUB),
}
import os;os.makedirs('nuevo',exist_ok=True)
for k,(src,l1,p2,sub) in ADS.items():
    im=load(src)
    title_block(im,l1,p2,sub)
    starburst(im,(945,165),125,BURST)
    save(im,f'nuevo/{k}_4x5.jpg')
