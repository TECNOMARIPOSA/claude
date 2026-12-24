import sys,math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
def f(s): return ImageFont.truetype(F,s)
W,H=1080,1920
Y=(255,214,0)
def outlined(d,xy,text,size,fill,stroke=14,anchor='mm'):
    d.text(xy,text,font=f(size),fill=fill,anchor=anchor,stroke_width=stroke,stroke_fill=(22,22,22))
def sticker(base,cy):
    """Sello amarillo grande con toda la frase."""
    ov=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(ov)
    w,h=920,270
    x0,y0=(W-w)//2,cy-h//2
    sh=Image.new('RGBA',(W,H),(0,0,0,0));sd=ImageDraw.Draw(sh)
    sd.rounded_rectangle((x0+8,y0+14,x0+w+8,y0+h+14),radius=58,fill=(0,0,0,120))
    sh=sh.filter(ImageFilter.GaussianBlur(10));ov.alpha_composite(sh)
    d.rounded_rectangle((x0,y0,x0+w,y0+h),radius=58,fill=(255,214,0,255),outline=(255,255,255,255),width=10)
    d.text((W//2,y0+100),'+2000',font=f(178),fill=(20,20,20),anchor='mm')
    sz=56
    while d.textlength('juguetes de papel para imprimir',font=f(sz))>w-70: sz-=2
    d.text((W//2,y0+215),'juguetes de papel para imprimir',font=f(sz),fill=(20,20,20),anchor='mm')
    base.alpha_composite(ov)
def headline(base,l1,l2,y1,y2,size=98):
    ov=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(ov)
    outlined(d,(W//2,y1),l1,size,(255,255,255))
    outlined(d,(W//2,y2),l2,size,Y)
    base.alpha_composite(ov)
def make(src,out,l1,l2,y1=520,y2=665,ys=1360):
    im=Image.open(src).convert('RGB')
    # llevar a 1080x1920 (recorte centrado si hace falta)
    r=im.width/im.height
    if abs(r-9/16)>0.01:
        nh=int(im.width*16/9)
        top=max(0,(im.height-nh)//2);im=im.crop((0,top,im.width,top+nh))
    im=im.resize((W,H),Image.LANCZOS).convert('RGBA')
    headline(im,l1,l2,y1,y2)
    sticker(im,ys)
    im.convert('RGB').save(out+'_9x16.png')
    c45=im.crop((0,285,W,285+1350)).convert('RGB');c45.save(out+'_4x5.png')
    c11=im.crop((0,420,W,420+1080)).convert('RGB');c11.save(out+'_1x1.png')
if __name__=='__main__':
    make(sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4],*[int(x) for x in sys.argv[5:]])
