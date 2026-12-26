from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/usr/share/fonts/opentype/inter/Inter-Black.otf'; FB='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
W,H=1080,1350
im=Image.new('RGB',(W,H),(255,217,61)); d=ImageDraw.Draw(im)
d.ellipse((600,-200,1300,500),fill=(255,107,157)); d.ellipse((-300,900,400,1600),fill=(76,201,240))
def txt(t,xy,size,fill,font=F,stroke=0,sf=(255,255,255),anchor='mm'):
    d.text(xy,t,font=ImageFont.truetype(font,size),fill=fill,anchor=anchor,stroke_width=stroke,stroke_fill=sf)
# 60 enorme
txt('60',(540,300),520,(230,57,70),stroke=14,sf=(255,255,255))
txt('DÍAS DE VACACIONES',(540,590),86,(40,40,52),FB)
# tarjeta calendario
d.rounded_rectangle((70,650,1010,960),40,fill=(255,255,255),outline=(40,40,52),width=6)
cols=[(242,140,40),(46,134,193),(127,140,141),(216,108,168),(142,107,191),(31,58,147),(47,163,74),(231,76,60),(241,196,15)]
n=0
for r in range(6):
    for k in range(10):
        n+=1; x=105+k*88; y=675+r*47; col=cols[min((n-1)//7,8)]
        if n<=40: d.rounded_rectangle((x,y,x+72,y+38),10,fill=col)
        else: d.rounded_rectangle((x,y,x+72,y+38),10,fill=(255,255,255),outline=col,width=5)
txt('UNA ACTIVIDAD POR DÍA',(540,1010),56,(40,40,52),FB)
# mosaico de juguetes
m=Image.open('mosaico.jpg').convert('RGB'); mw,mh=m.size
strip=m.crop((0,int(mh*0.0),mw,int(mh*0.5))).resize((860,int(860*mh*0.5/mw)))
strip=strip.crop((0,0,860,202)); mask=Image.new('L',strip.size,0); ImageDraw.Draw(mask).rounded_rectangle((0,0)+strip.size,34,fill=255)
d.rounded_rectangle((100,1050,980,1290),40,fill=(255,255,255))
im.paste(strip,(110,1062),mask)
# sello
cx,cy=900,170; import math
pts=[]
for i in range(32):
    r=135 if i%2==0 else 112; a=math.radians(i*360/32); pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
d.polygon(pts,fill=(255,255,255),outline=(40,40,52)); txt('PDF',(cx,cy-30),60,(230,57,70),F); txt('PARA',(cx,cy+22),40,(40,40,52),FB); txt('IMPRIMIR',(cx,cy+64),40,(40,40,52),FB)
im.save('PORTADA-bump2-1080x1350.jpg',quality=95); im.crop((0,0,W,W)).save('_t.jpg'); im.resize((60,76),Image.LANCZOS).resize((360,456),Image.NEAREST).save('_thumb.png')
