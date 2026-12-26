from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
import numpy as np
F='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; FB='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
RED=(228,40,60); BLK=(24,24,28); YEL=(255,214,32); ORG=(226,140,28)
full=Image.open('base5_azul.png').convert('RGB')
photo=full.crop((0,207,1080,1161))   # 1080x954
def font(p,s): return ImageFont.truetype(p,s)
def shadow(img,box,r=0,blur=10,off=(0,6),alpha=90,poly=None):
    sh=Image.new('RGBA',img.size,(0,0,0,0)); d=ImageDraw.Draw(sh)
    if poly: d.polygon([(x+off[0],y+off[1]) for x,y in poly],fill=(0,0,0,alpha))
    else: d.rounded_rectangle((box[0]+off[0],box[1]+off[1],box[2]+off[0],box[3]+off[1]),r,fill=(0,0,0,alpha))
    sh=sh.filter(ImageFilter.GaussianBlur(blur)); img.paste(sh,(0,0),sh)
def title_box(img,cx,top,w,s1=1.0):
    # caja amarilla con +2000 JUGUETES / DE PAPEL PARA IMPRIMIR
    h1=int(110*s1); h2=int(50*s1); hh=h1+h2+int(40*s1); x0=cx-w//2
    box=(x0,top,x0+w,top+hh); shadow(img,box,int(26*s1))
    d=ImageDraw.Draw(img); d.rounded_rectangle(box,int(26*s1),fill=YEL,outline=ORG,width=max(4,int(7*s1)))
    f1=font(F,int(118*s1)); f2=font(F,int(64*s1)); 
    # linea 1 ajustada al ancho
    a,b='+2000',' JUGUETES'; 
    while d.textlength(a+b,font=f1)>w-int(60*s1): f1=font(F,f1.size-2)
    tw=d.textlength(a+b,font=f1); xs=cx-tw/2; ty=top+int(10*s1)
    d.text((xs,ty),a,font=f1,fill=RED); d.text((xs+d.textlength(a,font=f1),ty),b,font=f1,fill=BLK)
    s='DE PAPEL PARA IMPRIMIR'
    while d.textlength(s,font=f2)>w-int(70*s1): f2=font(F,f2.size-2)
    d.text((cx-d.textlength(s,font=f2)/2,top+h1+int(4*s1)),s,font=f2,fill=BLK)
    return box
def ribbon(img,cx,top,w,h):
    x0=cx-w//2; n=int(h*0.32)
    poly=[(x0,top),(x0+w,top),(x0+w-n,top+h//2),(x0+w,top+h),(x0,top+h),(x0+n,top+h//2)]
    shadow(img,None,poly=poly,blur=9,off=(0,7),alpha=110)
    d=ImageDraw.Draw(img); d.polygon(poly,fill=(222,40,56))
    d.line([(x0+n*0.6,top+6),(x0+w-n*0.6,top+6)],fill=(240,90,96),width=3)
    t='+3 BONOS GRATIS'; f=font(F,int(h*0.62))
    while d.textlength(t,font=f)>w-2*n-30: f=font(F,f.size-2)
    d.text((cx,top+h/2+2),t,font=f,fill=(255,255,255),anchor='mm')
def cover(im,W,H,blur=0):
    r=ImageOps.fit(im,(W,H),Image.LANCZOS,centering=(0.5,0.5))
    return r.filter(ImageFilter.GaussianBlur(blur)) if blur else r
def edge_shadow(img,box):
    sh=Image.new('RGBA',img.size,(0,0,0,0)); d=ImageDraw.Draw(sh); d.rectangle(box,fill=(0,0,0,120)); sh=sh.filter(ImageFilter.GaussianBlur(14)); img.paste(sh,(0,8),sh)
# ---- 1:1 ----
def sq():
    W=H=1080; im=Image.new('RGB',(W,H)); top=126
    ext=ImageOps.flip(photo.crop((0,0,1080,top))).filter(ImageFilter.GaussianBlur(2)); im.paste(ext,(0,0)); im.paste(photo,(0,top))
    title_box(im,540,22,940,0.82); ribbon(im,540,H-132,880,100); return im
# ---- 9:16 (zonas seguras: 270 px arriba y 384 abajo libres de texto) ----
def story():
    W,H=1080,1920; im=cover(photo,W,H,38).point(lambda v:int(v*0.92)); y0=(H-954)//2
    edge_shadow(im,(0,y0,W,y0+954)); im.paste(photo,(0,y0))
    title_box(im,540,300,960,0.9); ribbon(im,540,y0+954+36,900,104); return im
# ---- 1.91:1 (1200x628) ----
def wide():
    W,H=1200,628; im=cover(photo,W,H,26).point(lambda v:int(v*0.95)); ph=photo.resize((int(1080*628/954),628),Image.LANCZOS)
    x=W-ph.width; im.paste(ph,(x,0))
    cx=x//2
    title_box(im,cx,92,x-50,0.58)
    ribbon(im,cx,92+int(0.58*(110+50+40))+34,x-60,76); return im
if __name__=='__main__':
    import sys
    for n,f in (('1x1',sq),('9x16',story),('1.91x1',wide)):
        f().save(f'out_{n}.jpg',quality=95)
    Image.open('base5_azul.png')  # noqa
