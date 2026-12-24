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
    d=ImageDraw.Draw(base)
    while d.textlength(text,font=f(size))>960: size-=2
    d.text((cx,cy),text,font=f(size),fill=fill,anchor='mm',stroke_width=stroke,stroke_fill=outline)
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
