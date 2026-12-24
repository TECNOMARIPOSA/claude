from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math
F='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
W,H=1080,1350
NAVY=(27,42,85);YEL=(255,210,31);WH=(255,255,255);GRN=(31,157,85);RED=(217,43,58);PINK=(255,79,139);CY=(70,200,240);BLK=(25,25,25)
def f(s): return ImageFont.truetype(F,int(s))
def shadow(base,box,r,off=(0,10),blur=14,alpha=110):
    sh=Image.new('RGBA',base.size,(0,0,0,0));d=ImageDraw.Draw(sh)
    x0,y0,x1,y1=box;d.rounded_rectangle((x0+off[0],y0+off[1],x1+off[0],y1+off[1]),radius=r,fill=(0,0,0,alpha))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
def fit(d,text,size,maxw):
    while d.textlength(text,font=f(size))>maxw: size-=2
    return size
def words_line(d,cx,cy,parts,size,stroke=0,outline=BLK):
    """parts: [(texto,color)] en una línea centrada"""
    sp=d.textlength(' ',font=f(size))
    tw=sum(d.textlength(t,font=f(size)) for t,_ in parts)+sp*(len(parts)-1)
    x=cx-tw/2
    for t,c in parts:
        d.text((x,cy),t,font=f(size),fill=c,anchor='lm',stroke_width=stroke,stroke_fill=outline)
        x+=d.textlength(t,font=f(size))+sp
def navy_banner(base,box,lines):
    shadow(base,box,46)
    d=ImageDraw.Draw(base)
    d.rounded_rectangle(box,radius=46,fill=NAVY,outline=WH,width=6)
    x0,y0,x1,y1=box;n=len(lines);hh=(y1-y0)/n
    for i,(parts,size) in enumerate(lines):
        while True:
            sp=d.textlength(' ',font=f(size));tw=sum(d.textlength(t,font=f(size)) for t,_ in parts)+sp*(len(parts)-1)
            if tw<=x1-x0-80: break
            size-=2
        words_line(d,(x0+x1)/2,y0+hh*(i+0.5),parts,size)
def seal(base,c,r,lines,fill=GRN):
    cx,cy=c
    shadow(base,(cx-r,cy-r,cx+r,cy+r),r)
    d=ImageDraw.Draw(base)
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=fill,outline=WH,width=7)
    # borde punteado
    rr=r-20
    for k in range(48):
        a=k*2*math.pi/48;d.ellipse((cx+rr*math.cos(a)-4,cy+rr*math.sin(a)-4,cx+rr*math.cos(a)+4,cy+rr*math.sin(a)+4),fill=WH)
    n=len(lines);step=r*1.1/n
    for i,(t,size,col) in enumerate(lines):
        yy=cy-r*0.55+step*(i+0.5)+r*0.1
        dy=abs(yy-cy);chord=2*math.sqrt(max(r*r-dy*dy,1))*0.64
        while d.textlength(t,font=f(size))>chord: size-=2
        d.text((cx,yy),t,font=f(size),fill=col,anchor='mm')
def ribbon(base,box,text,fill=RED,size=64):
    x0,y0,x1,y1=box;shadow(base,box,10)
    d=ImageDraw.Draw(base)
    nt=(y1-y0)//2
    d.polygon([(x0,y0),(x1,y0),(x1-nt*0.6,(y0+y1)/2),(x1,y1),(x0,y1),(x0+nt*0.6,(y0+y1)/2)],fill=fill,outline=WH)
    d.text(((x0+x1)/2,(y0+y1)/2),text,font=f(fit(d,text,size,x1-x0-nt*1.3)),fill=WH,anchor='mm',stroke_width=2,stroke_fill=(120,15,25))
def outline_text(base,cx,cy,text,size,fill,stroke=14,outline=BLK):
    d=ImageDraw.Draw(base);d.text((cx,cy),text,font=f(size),fill=fill,anchor='mm',stroke_width=stroke,stroke_fill=outline)
def rbox(base,box,lines,fill=GRN):
    shadow(base,box,34);d=ImageDraw.Draw(base)
    d.rounded_rectangle(box,radius=34,fill=fill,outline=WH,width=6)
    x0,y0,x1,y1=box;n=len(lines);hh=(y1-y0)/n
    for i,(t,size,col) in enumerate(lines):
        d.text(((x0+x1)/2,y0+hh*(i+0.5)),t,font=f(fit(d,t,size,x1-x0-40)),fill=col,anchor='mm')
def load(p):
    im=Image.open(p).convert('RGB');w,h=im.size
    # 4:5 exacto a 1080x1350
    t=w*5/4
    if h>t: top=(h-t)//2;im=im.crop((0,int(top),w,int(top+t)))
    return im.resize((W,H),Image.LANCZOS).convert('RGBA')
def save(im,name): im.convert('RGB').save(name,quality=95)
# ---- 1
im=load('n1.png')
navy_banner(im,(60,60,1020,290),[([('+2000',YEL),('JUGUETES',WH)],104),([('DE',CY),('PAPEL',PINK),('PARA',YEL),('IMPRIMIR',WH)],58)])
seal(im,(540,470),150,[('+3 BONOS',60,WH),('GRATIS',60,YEL)])
save(im,'out1.png')
# ---- 2
im=load('n2_fix.png')
outline_text(im,540,150,'+2000',230,(255,150,20),stroke=18)
outline_text(im,540,310,'Juguetes de Papel',100,WH,stroke=14,outline=(20,70,160))
seal(im,(190,530),130,[('PARA',44,WH),('IMPRIMIR',44,YEL),('EN CASA',44,WH)])
ribbon(im,(40,690,520,780),'+3 BONOS GRATIS',RED,58)
save(im,'out2.png')
# ---- 3
im=load('n3.png')
navy_banner(im,(60,60,1020,250),[([('+2000',YEL),('JUGUETES',WH),('DE',CY),('PAPEL',PINK)],84),([('PARA IMPRIMIR EN CASA',WH)],50)])
rbox(im,(190,300,890,430),[('+3 BONOS GRATIS',68,YEL)],fill=PINK)
rbox(im,(260,480,820,600),[('IMPRIMÍ · CORTÁ · ARMÁ',50,WH)],fill=GRN)
save(im,'out3.png')
# ---- 4
im=load('n4_fix.png')
outline_text(im,540,130,'+2000',210,(255,150,20),stroke=18)
outline_text(im,540,262,'Juguetes de Papel',96,WH,stroke=13,outline=(20,70,160))
ribbon(im,(120,330,700,430),'PARA IMPRIMIR EN CASA',PINK,50)
seal(im,(900,440),135,[('+3',74,YEL),('BONOS',54,WH),('GRATIS',54,WH)])
save(im,'out4.png')
# ---- 5
im=load('b5_fix.png')
ribbon_box=(70,80,1010,260)
shadow(im,ribbon_box,20)
d=ImageDraw.Draw(im)
d.rounded_rectangle(ribbon_box,radius=24,fill=YEL,outline=(210,120,10),width=8)
words_line(d,540,150,[('+2000',RED),('JUGUETES',BLK)],98)
d.text((540,225),'DE PAPEL PARA IMPRIMIR',font=f(52),fill=BLK,anchor='mm')
ribbon(im,(80,1140,1000,1280),'+3 BONOS GRATIS',RED,84)
save(im,'out5.png')
