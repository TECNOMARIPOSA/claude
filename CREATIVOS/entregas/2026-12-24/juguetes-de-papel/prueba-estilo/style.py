exec(open('lib.py').read())
import random, numpy as np
from PIL import Image, ImageDraw, ImageFilter
def brush(base,box,color,seed=1,amp=9,shadow_on=True):
    x0,y0,x1,y1=box;rnd=random.Random(seed)
    pts=[]
    n=14
    for i in range(n+1): pts.append((x0+(x1-x0)*i/n+rnd.uniform(-amp,amp),y0+rnd.uniform(-amp,amp)))
    for i in range(1,6): pts.append((x1+rnd.uniform(-amp,amp*2.2),y0+(y1-y0)*i/6+rnd.uniform(-amp,amp)))
    for i in range(n+1): pts.append((x1-(x1-x0)*i/n+rnd.uniform(-amp,amp),y1+rnd.uniform(-amp,amp)))
    for i in range(1,6): pts.append((x0+rnd.uniform(-amp*2.2,amp),y1-(y1-y0)*i/6+rnd.uniform(-amp,amp)))
    mask=Image.new('L',base.size,0);ImageDraw.Draw(mask).polygon(pts,fill=255)
    mask=mask.filter(ImageFilter.GaussianBlur(2))
    if shadow_on:
        sh=Image.new('RGBA',base.size,(0,0,0,0));sh.paste((0,0,0,90),mask=mask)
        sh=sh.transform(base.size,Image.AFFINE,(1,0,-4,0,1,-8)).filter(ImageFilter.GaussianBlur(8));base.alpha_composite(sh)
    layer=Image.new('RGBA',base.size,color+(255,));base.paste(layer,mask=mask)
def fitsize(d,parts,size,maxw):
    sp=lambda s:d.textlength(' ',font=f(s))
    while sum(d.textlength(t,font=f(size)) for t,_ in parts)+sp(size)*(len(parts)-1)>maxw: size-=2
    return size
def tline(base,cx,cy,parts,size,stroke=0,outline=WH,maxw=960,shadow=False):
    d=ImageDraw.Draw(base);size=fitsize(d,parts,size,maxw)
    sp=d.textlength(' ',font=f(size));tw=sum(d.textlength(t,font=f(size)) for t,_ in parts)+sp*(len(parts)-1);x=cx-tw/2
    for t,c in parts:
        if shadow: d.text((x+3,cy+6),t,font=f(size),fill=(0,0,0,110),anchor='lm',stroke_width=stroke,stroke_fill=(0,0,0,110))
        d.text((x,cy),t,font=f(size),fill=c,anchor='lm',stroke_width=stroke,stroke_fill=outline)
        x+=d.textlength(t,font=f(size))+sp
def starburst(base,c,r,lines,fill=(255,224,40)):
    cx,cy=c;d=ImageDraw.Draw(base)
    pts=[]
    for k in range(60):
        a=k*2*math.pi/60;rr=r if k%2==0 else r*0.9;pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    sh=Image.new('RGBA',base.size,(0,0,0,0));ImageDraw.Draw(sh).polygon([(x+5,y+9) for x,y in pts],fill=(0,0,0,100));base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d.polygon(pts,fill=fill,outline=WH,width=8)
    n=len(lines)
    for i,(t,size,col,st) in enumerate(lines):
        yy=cy-r*0.36+(r*0.92/n)*(i+0.5)
        chord=2*math.sqrt(max(r*r*0.8-(yy-cy)**2,1))
        while d.textlength(t,font=f(size))>chord*0.92: size-=2
        d.text((cx,yy),t,font=f(size),fill=col,anchor='mm',stroke_width=st,stroke_fill=WH)
def emoji(base,cx,cy,ch,size=96):
    ef=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109)
    tmp=Image.new('RGBA',(160,160),(0,0,0,0));ImageDraw.Draw(tmp).text((80,80),ch,font=ef,embedded_color=True,anchor='mm')
    tmp=tmp.resize((size,size),Image.LANCZOS);base.alpha_composite(tmp,(int(cx-size/2),int(cy-size/2)))
def strip_and_button(im,y=985,button=True):
    brush(im,(30,y,1050,y+215),(253,247,235),seed=8,amp=8)
    items=[('🖨️',(150,200,240),'PDF','digital'),('✂️',(255,150,190),'Fácil de cortar','y doblar'),('♾️',(255,205,40),'Copias','ilimitadas'),('🧒',(170,225,150),'Desde','4 años')]
    d=ImageDraw.Draw(im)
    for i,(em,col,l1,l2) in enumerate(items):
        cx=150+i*260
        d.ellipse((cx-62,y-30,cx+62,y+94),fill=col,outline=WH,width=7)
        emoji(im,cx,y+32,em,76)
        d.text((cx,y+135),l1,font=f(fit(d,l1,34,240)),fill=BLK,anchor='mm')
        d.text((cx,y+172),l2,font=f(fit(d,l2,34,240)),fill=BLK,anchor='mm')
        if i<3: d.line((cx+130,y+60,cx+130,y+185),fill=(170,170,170),width=3)
    if button:
        shadow(im,(170,y+235,910,y+325),45)
        d=ImageDraw.Draw(im);d.rounded_rectangle((170,y+235,910,y+325),radius=45,fill=(255,214,0),outline=(255,240,150),width=5)
        d.text((540,y+280),'¡Lo quiero ahora! ↓',font=f(56),fill=BLK,anchor='mm')
def title_block(im,l1,parts2,sub,y=40):
    brush(im,(40,y,810,y+240),(253,236,120),seed=3)
    tline(im,425,y+68,[(l1,BLK)],64,maxw=700)
    tline(im,425,y+162,parts2,110,stroke=9,outline=WH,maxw=720,shadow=True)
    brush(im,(120,y+235,790,y+312),(255,190,215),seed=5,amp=7)
    tline(im,455,y+274,[(sub,(60,25,45))],44,maxw=620)
# ---- dos muestras con el estilo del ejemplo
BURST=[('+3',66,RED,6),('BONOS',42,BLK,0),('GRATIS',42,BLK,0)]
im=load('../rec/n1.png')
title_block(im,'Más de 2000',[('Juguetes',RED),('de Papel',(30,90,230))],'Imprimí · Cortá · Doblá · Jugá')
starburst(im,(945,165),125,BURST)
strip_and_button(im)
save(im,'estilo_A_REC01.png')
im=load('val1.png')
title_block(im,'Un juguete dura una semana.',[('Esto,',RED),('mil tardes.',(30,90,230))],'+2000 juguetes de papel para imprimir')
starburst(im,(945,165),125,BURST)
strip_and_button(im)
save(im,'estilo_B_VAL01.png')
