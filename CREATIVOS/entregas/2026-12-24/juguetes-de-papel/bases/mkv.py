from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
F='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
def f(s): return ImageFont.truetype(F,s)
Y=(255,214,0)
def txt(name,text,y,size=104,fill=(255,255,255),stroke=12):
    im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im)
    while d.textlength(text,font=f(size))>980: size-=2
    d.text((W/2,y),text,font=f(size),fill=fill,anchor='mm',stroke_width=stroke,stroke_fill=(20,20,20));im.save(name)
def box(name,text,y,size=60):
    im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im);ft=f(size)
    tw=d.textlength(text,font=ft)
    d.rounded_rectangle(((W-tw)/2-36,y-45,(W+tw)/2+36,y+45),radius=40,fill=(255,236,90,245))
    d.text((W/2,y),text,font=ft,fill=(25,25,25),anchor='mm');im.save(name)
txt('w1.png','60 días',450,size=130);txt('w2.png','de vacaciones.',590,size=120,fill=Y);txt('w3.png','¿Ya sabés qué hacer?',730,size=84)
txt('w4.png','Una hoja.',420,size=110);txt('w5.png','Una tijera.',570,size=110,fill=Y)
box('wb.png','+2000 juguetes de papel',340)
txt('wc1.png','Las vacaciones,',1180,size=100);txt('wc2.png','resueltas.',1310,size=120,fill=Y)
