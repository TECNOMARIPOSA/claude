exec(open('lib.py').read())
import shutil
def load2(p):
    return load(p)
# VAC1
im=load('vac1.png')
outline_text(im,540,140,'60 días de vacaciones.',84,WH,stroke=12)
outline_text(im,540,250,'¿Ya sabés qué hacer?',90,YEL,stroke=12)
seal(im,(900,470),135,[('+2000',66,YEL),('JUGUETES',40,WH),('DE PAPEL',40,WH)])
ribbon(im,(40,520,470,610),'+3 BONOS GRATIS',RED,54)
save(im,'out_vac1.png')
# VAC2
im=load('vac2.png')
outline_text(im,540,130,'Para el auto,',104,WH,stroke=13)
outline_text(im,540,245,'la playa y el hotel',100,YEL,stroke=13)
seal(im,(900,470),135,[('+2000',66,YEL),('JUGUETES',40,WH),('DE PAPEL',40,WH)])
ribbon(im,(40,1190,500,1280),'PARA IMPRIMIR EN CASA',PINK,50)
save(im,'out_vac2.png')
# VAL1
im=load('val1.png')
outline_text(im,540,120,'Un juguete dura una semana.',72,WH,stroke=11)
outline_text(im,540,240,'Esto, mil tardes.',118,YEL,stroke=13)
navy_banner(im,(70,1170,1010,1300),[([('+2000',YEL),('JUGUETES',WH),('DE',CY),('PAPEL',PINK)],72)])
save(im,'out_val1.png')
# CAT1
im=load('cat1.png')
outline_text(im,540,95,'+2000',170,(255,150,20),stroke=15)
outline_text(im,540,215,'Juguetes de Papel',92,WH,stroke=12,outline=(20,70,160))
ribbon(im,(190,265,890,350),'+3 BONOS GRATIS · PARA IMPRIMIR',RED,44)
save(im,'out_cat1.png')
# VAL3
import numpy as np
im=load('val3_fix.png')
outline_text(im,540,120,'¿Cuántos juguetes caben',80,WH,stroke=11)
outline_text(im,540,235,'en una impresora?',112,YEL,stroke=13)
navy_banner(im,(70,1170,1010,1300),[([('+2000',YEL),('JUGUETES',WH),('DE',CY),('PAPEL',PINK)],72)])
save(im,'out_val3.png')
