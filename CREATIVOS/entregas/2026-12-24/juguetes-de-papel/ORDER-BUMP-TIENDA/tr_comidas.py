from PIL import Image, ImageDraw, ImageFont
import math
D='/tmp/claude-0/-home-user-claude/26cad1cd-a8b1-5218-b9bb-f27df17728b4/images/'
OUT='/home/user/claude/CREATIVOS/entregas/2026-12-24/juguetes-de-papel/ORDER-BUMP-TIENDA/comidas-traducidas/'
FB='/usr/share/fonts/opentype/inter/Inter-Bold.otf';FX='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf';FS='/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
f=lambda p,s:ImageFont.truetype(p,s)
def white(d,box): d.rectangle(box,fill=(255,255,255))
def ctext(img,cx,cy,t,font,col,rot=0):
    d0=ImageDraw.Draw(img);w=int(d0.textlength(t,font=font))+8;h=int(font.size*1.5)
    L=Image.new('RGBA',(w,h),(0,0,0,0));ImageDraw.Draw(L).text((w/2,h/2),t,font=font,fill=col,anchor='mm')
    if rot: L=L.rotate(rot,expand=True,resample=Image.BICUBIC)
    img.paste(L,(int(cx-L.width/2),int(cy-L.height/2)),L)
def wrap(d,t,font,maxw):
    out=[];cur=''
    for w in t.split():
        if d.textlength((cur+' '+w).strip(),font=font)<=maxw: cur=(cur+' '+w).strip()
        else: out.append(cur);cur=w
    out.append(cur);return out
# ---------------- PAPAS (frente y dorso del mismo ancho) ----------------
raw=Image.open(D+'27.jpg').rotate(90,expand=True).convert('RGB')
FW=799-538                # ancho del frente (261)
S2=961-799; S1=538-372    # lados
BW=1163-961               # dorso original (202)
SIDE2_NEW=S1-1            # lado 2 igual al lado 1
BACK_NEW=FW               # dorso = frente
shift=(SIDE2_NEW-S2)+(BACK_NEW-BW)
im=Image.new('RGB',(raw.width+shift,raw.height),(255,255,255))
im.paste(raw.crop((0,0,799,raw.height)),(0,0))
im.paste(raw.crop((799,0,961,raw.height)).resize((SIDE2_NEW,raw.height),Image.LANCZOS),(799,0))
im.paste(raw.crop((961,0,1163,raw.height)).resize((BACK_NEW,raw.height),Image.LANCZOS),(799+SIDE2_NEW,0))
im.paste(raw.crop((1163,0,raw.width,raw.height)),(799+SIDE2_NEW+BACK_NEW,0))
def m(x):
    if x<799: return x
    if x<961: return 799+(x-799)*SIDE2_NEW/S2
    if x<1163: return 799+SIDE2_NEW+(x-961)*BACK_NEW/BW
    return x+shift
d=ImageDraw.Draw(im)
PINK=(226,92,150);GR=(60,60,60)
white(d,(104,294,296,322));ctext(im,190,308,'VISTA TRASERA ♡',f(FB,14),PINK)
white(d,(98,512,302,734))
ctext(im,178,528,'INSTRUCCIONES:',f(FB,14),PINK)
steps=['1. Cortá por la línea punteada exterior.','2. Pintá o decorá.','3. Recortá.','4. Pegá o uní los lados con cinta.','5. Rellená con algodón o algo blando.','6. Cerrá el último lado.']
y=548;ft=f(FS,13)
for st in steps:
    for k,l in enumerate(wrap(d,st,ft,190)):
        d.text((108+(11 if k else 0),y),l,font=ft,fill=GR);y+=18
    y+=3
for (x,yy,hw) in ((645,67,50),(455,628,50),(669,628,50),(880,626,52),(1063,625,70)):
    xm=m(x);white(d,(xm-hw,yy-14,xm+hw,yy+14));ctext(im,xm,yy,'PEGAR',f(FB,18),GR)
for (x,yy,rot) in ((350,398,-90),(1185,393,90)):
    xm=m(x);white(d,(xm-14,yy-38,xm+14,yy+38));ctext(im,xm,yy,'PEGAR',f(FB,18),GR,rot)
for (x,yy,t,hw) in ((456,712,'LADO',48),(671,711,'FRENTE',48),(881,710,'LADO',50),(1066,708,'ATRÁS',70)):
    xm=m(x);white(d,(xm-hw,yy-15,xm+hw,yy+15));ctext(im,xm,yy,t,f(FB,22),PINK)
im=im.crop((70,12,1236+shift,736));im.save(OUT+'papas-fritas_es.png')
print('papas',im.size)
# ---------------- HAMBURGUESA ----------------
im=Image.open(D+'26.jpg').rotate(270,expand=True).convert('RGB');d=ImageDraw.Draw(im)
white(d,(0,0,430,150))
d.rounded_rectangle((8,8,412,142),radius=14,outline=(90,90,90),width=2)
d.text((22,16),'MATERIALES:',font=f(FB,16),fill=(40,70,200))
for i,t in enumerate(['Cinta adhesiva','Marcadores o fibras','Plástico autoadhesivo (opcional)']):
    d.text((24,40+i*22),'•  '+t,font=f(FS,15),fill=(40,40,40))
# leyenda: zona de pegamento
tile=Image.new('RGB',(38,22),(255,255,255));td_=ImageDraw.Draw(tile)
for k in range(-30,60,6): td_.line((k,22,k+22,0),fill=(90,90,90),width=1)
td_.rectangle((0,0,37,21),outline=(60,60,60),width=1);im.paste(tile,(24,108))
d.text((72,110),'ZONA DE PEGAMENTO',font=f(FB,14),fill=(40,40,40))
white(d,(40,606,350,736))
d.rounded_rectangle((52,622,336,728),radius=14,outline=(40,70,200),width=2)
star=[]
for k in range(10):
    a_=-math.pi/2+k*math.pi/5;r=15 if k%2==0 else 6;star.append((62+r*math.cos(a_),626+r*math.sin(a_)))
d.polygon(star,fill=(255,255,255),outline=(40,70,200))
d.text((90,630),'CONSEJO:',font=f(FB,16),fill=(40,70,200))
ft=f(FS,15);y=654
for l in wrap(d,'Después de armar, forrá la pieza con plástico autoadhesivo o cinta ancha para que dure más.',ft,262):
    d.text((66,y),l,font=ft,fill=(40,40,40));y+=21
white(d,(1128,534,1248,580));ctext(im,1186,558,'¡LISTO!',f(FX,26),(30,70,200),8)
im.save(OUT+'hamburguesa_es.png')
# ---------------- TORTA / BANANA / CHOCOLATE: limpieza de barras grises ----------------
import numpy as np
def crop_white(path,out,thr=232):
    im=Image.open(path).convert('RGB');a=np.array(im).astype(int)
    g=(a.min(axis=2)>=thr)  # blanco
    rows=np.where(g.mean(axis=1)>0.35)[0];cols=np.where(g.mean(axis=0)>0.2)[0]
    im.crop((cols.min(),rows.min(),cols.max()+1,rows.max()+1)).save(out)
crop_white(D+'22.jpg',OUT+'torta-frutillas.png')
im=Image.open(D+'28.jpg').convert('RGB');im.crop((0,60,im.width,im.height)).save(OUT+'banana.png')
Image.open(D+'25.jpg').convert('RGB').save(OUT+'chocolate.png')
print('listo')
