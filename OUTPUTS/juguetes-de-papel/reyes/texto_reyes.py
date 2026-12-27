from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random, math
F='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
im=Image.open('promo-reyes-base-original.png').convert('RGB').resize((1600,893),Image.LANCZOS)
W,H=im.size
def brushpoly(box,seed,amp=7):
    x0,y0,x1,y1=box; r=random.Random(seed); pts=[]
    n=int((x1-x0)/14)
    for i in range(n+1): pts.append((x0+i*(x1-x0)/n, y0+r.uniform(-amp,amp)))
    for j in range(1,5): pts.append((x1+r.uniform(-amp,amp), y0+j*(y1-y0)/5))
    for i in range(n,-1,-1): pts.append((x0+i*(x1-x0)/n, y1+r.uniform(-amp,amp)))
    for j in range(4,0,-1): pts.append((x0+r.uniform(-amp,amp), y0+j*(y1-y0)/5))
    return pts
def shadowed(poly,off=(0,6),blur=7,a=70):
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).polygon([(x+off[0],y+off[1]) for x,y in poly],fill=(0,0,0,a)); sh=sh.filter(ImageFilter.GaussianBlur(blur)); im.paste(sh,(0,0),sh)
d=ImageDraw.Draw(im)
# pincel verde azulado
p=brushpoly((42,205,722,265),3); shadowed(p); d.polygon(p,fill=(24,160,160))
f=ImageFont.truetype(F,50); d.text((382,236),'Hasta el 6 de enero',font=f,fill=(255,255,255),anchor='mm')
# titulo
PL=(110,40,80); f2=ImageFont.truetype(F,98)
for t,y in (('Llévate la',345),('colección',440),('de Reyes',535),('Magos',630)):
    d.text((58,y),t,font=f2,fill=PL,anchor='lm')
# cinta coral
poly=[(92,690),(560,690),(530,740),(560,790),(92,790),(122,740)]
shadowed(poly); d.polygon(poly,fill=(240,98,96))
d.text((320,742),'de regalo',font=ImageFont.truetype(F,78),fill=(255,255,255),anchor='mm')
# icono regalo
gx,gy=585,690
d.rounded_rectangle((gx,gy,gx+86,gy+86),16,fill=(255,255,255),outline=(240,98,96),width=4)
d.rectangle((gx+14,gy+38,gx+72,gy+74),fill=(255,201,120),outline=(60,40,40),width=3)
d.rectangle((gx+38,gy+38,gx+48,gy+74),fill=(240,98,96)); d.rectangle((gx+10,gy+26,gx+76,gy+40),fill=(255,201,120),outline=(60,40,40),width=3); d.rectangle((gx+38,gy+26,gx+48,gy+40),fill=(240,98,96))
d.arc((gx+16,gy+6,gx+44,gy+30),200,360,fill=(60,40,40),width=3); d.arc((gx+42,gy+6,gx+70,gy+30),180,340,fill=(60,40,40),width=3)
im.save('promo-reyes.jpg',quality=92)
im.convert('RGB').save('promo-reyes-1600x893.png')
