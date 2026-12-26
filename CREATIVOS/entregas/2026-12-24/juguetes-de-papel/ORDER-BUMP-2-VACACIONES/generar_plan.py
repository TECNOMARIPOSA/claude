import math
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white, black
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
exec(open('dias.py').read())
L='/usr/share/fonts/truetype/liberation/'
pdfmetrics.registerFont(TTFont('R',L+'LiberationSans-Regular.ttf')); pdfmetrics.registerFont(TTFont('B',L+'LiberationSans-Bold.ttf')); pdfmetrics.registerFont(TTFont('I',L+'LiberationSans-Italic.ttf'))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily('R',normal='R',bold='B',italic='I',boldItalic='B')
W,H=A4; INK=HexColor('#2B2B35'); CREAM=HexColor('#FFF8E7')
def para(c,text,x,ytop,w,size=8.6,lead=None,font='R',color=INK,align=0):
    st=ParagraphStyle('p',fontName=font,fontSize=size,leading=lead or size*1.28,textColor=color,alignment=align)
    p=Paragraph(text,st); pw,ph=p.wrap(w,500); p.drawOn(c,x,ytop-ph); return ph
def wk(d): return min((d-1)//7,8)
c=canvas.Canvas('PLAN-60-DIAS-DE-VACACIONES.pdf',pagesize=A4); c.setTitle('Plan de 60 días de vacaciones'); c.setAuthor('Mundo Papel')
# ---------- portada ----------
c.setFillColor(HexColor('#FFD93D')); c.rect(0,0,W,H,fill=1,stroke=0)
c.setFillColor(HexColor('#FF6B9D')); c.circle(W-20*mm,H-25*mm,60*mm,fill=1,stroke=0)
c.setFillColor(HexColor('#4CC9F0')); c.circle(10*mm,30*mm,55*mm,fill=1,stroke=0)
c.setFillColor(white); c.roundRect(15*mm,H-120*mm,W-30*mm,95*mm,10*mm,fill=1,stroke=0)
c.setFillColor(HexColor('#E63946')); c.setFont('B',54); c.drawCentredString(W/2,H-62*mm,'60 DÍAS')
c.setFillColor(INK); c.setFont('B',40); c.drawCentredString(W/2,H-82*mm,'DE VACACIONES')
c.setFont('R',15); c.drawCentredString(W/2,H-98*mm,'Una actividad por día para armar, jugar y compartir')
c.setFont('B',12); c.setFillColor(HexColor('#2E86C1')); c.drawCentredString(W/2,H-110*mm,'JUGUETES DE PAPEL · MUNDO PAPEL')
from PIL import Image
iw,ih=Image.open('mosaico.jpg').size; mh=122*mm; mw=mh*iw/ih
c.drawImage('mosaico.jpg',(W-mw)/2,14*mm,mw,mh,mask='auto')
c.showPage()
# ---------- como usarlo ----------
c.setFillColor(CREAM); c.rect(0,0,W,H,fill=1,stroke=0)
c.setFillColor(HexColor('#E63946')); c.setFont('B',26); c.drawString(18*mm,H-28*mm,'Cómo usar este plan')
y=H-42*mm
pasos=[("1","Mirá el día","Cada día tiene tres partes: <b>ARMÁ</b> (un juguete del pack), <b>DESAFÍO</b> (algo para pensar o crear) y <b>JUGÁ</b> (una idea para usar lo que armaste)."),
("2","Elegí el modelo","El plan te dice el tipo de juguete (animal, robot, castillo…). Vos elegís cuál del pack: así nunca se repite y cada chico arma lo que quiere."),
("3","Tachá el día","Cuando terminen, marcá el casillero de la tarjeta y el de la hoja de progreso al final. Cada semana tiene un tema y el día 7 es de exposición."),]
for n,t,tx in pasos:
    c.setFillColor(HexColor('#FFD93D')); c.circle(26*mm,y-5*mm,8*mm,fill=1,stroke=0); c.setFillColor(INK); c.setFont('B',18); c.drawCentredString(26*mm,y-8*mm,n)
    c.setFont('B',14); c.drawString(40*mm,y-2*mm,t); ph=para(c,tx,40*mm,y-5*mm,W-60*mm,10.5); y-=max(ph+16*mm,26*mm)
y-=2*mm
c.setFillColor(HexColor('#E63946')); c.setFont('B',18); c.drawString(18*mm,y,'Lo que vas a necesitar'); y-=8*mm
para(c,"• Los moldes del pack de juguetes de papel, impresos<br/>• Tijera de punta redonda y pegamento en barra<br/>• Hojas, cartulinas y lápices o marcadores<br/>• Una caja o dos de cartón para escenarios<br/>• Ganas de jugar, solo o en familia",18*mm,y,W-36*mm,11,15); y-=48*mm
c.setFillColor(HexColor('#E63946')); c.setFont('B',18); c.drawString(18*mm,y,'Consejos'); y-=8*mm
para(c,"• Los más chicos cortan con ayuda de un adulto; vos podés preparar los moldes la noche anterior.<br/>• No hace falta seguir el orden: si un día llueve o hay paseo, pasá al siguiente y volvé a ese cuando puedas.<br/>• Imprimí cada molde las veces que quieras: si se rompe, imprimís otro.<br/>• Sacale fotos a la exposición del día 7 de cada semana.",18*mm,y,W-36*mm,11,15)
c.showPage()
# ---------- 10 paginas de 6 dias ----------
CW=(W-24*mm-6*mm)/2; CH=79*mm
for pg in range(10):
    c.setFillColor(CREAM); c.rect(0,0,W,H,fill=1,stroke=0)
    d0=pg*6+1
    c.setFillColor(HexColor('#E63946')); c.setFont('B',20); c.drawString(12*mm,H-16*mm,f'Días {d0} a {d0+5}')
    c.setFillColor(INK); c.setFont('R',9); c.drawRightString(W-12*mm,H-16*mm,'Plan de 60 días de vacaciones · Mundo Papel')
    for i in range(6):
        d=d0+i; t,a,de,j=D[d-1]; name,col=SEMANAS[wk(d) if d<57 else 8]; col=HexColor(col)
        x=12*mm+(i%2)*(CW+6*mm); ytop=H-24*mm-(i//2)*(CH+3.5*mm)
        c.setFillColor(white); c.setStrokeColor(col); c.setLineWidth(1.6); c.roundRect(x,ytop-CH,CW,CH,5*mm,fill=1,stroke=1)
        c.setFillColor(col); c.roundRect(x,ytop-13*mm,CW,13*mm,5*mm,fill=1,stroke=0); c.rect(x,ytop-13*mm,CW,6*mm,fill=1,stroke=0)
        c.setFillColor(white); c.circle(x+8*mm,ytop-6.5*mm,5*mm,fill=1,stroke=0)
        c.setFillColor(INK); c.setFont('B',11 if d>=10 else 12); c.drawCentredString(x+8*mm,ytop-8.4*mm,str(d))
        c.setFillColor(white); c.setFont('B',10.5); c.drawString(x+15*mm,ytop-5.2*mm,t[:34]); c.setFont('R',7.2); c.drawString(x+15*mm,ytop-10.2*mm,name.upper())
        yy=ytop-16*mm
        for lab,tx,lc in (('ARMÁ',a,'#E63946'),('DESAFÍO',de,'#2E86C1'),('JUGÁ',j,'#2FA34A')):
            c.setFillColor(HexColor(lc)); c.roundRect(x+4*mm,yy-4.2*mm,16*mm,4.6*mm,1.5*mm,fill=1,stroke=0)
            c.setFillColor(white); c.setFont('B',6.8); c.drawCentredString(x+12*mm,yy-3*mm,lab)
            ph=para(c,tx,x+22*mm,yy+0.2*mm,CW-26*mm,11.2,13.6); yy-=max(ph+4.2*mm,11*mm)
        c.setStrokeColor(col); c.setLineWidth(1.2); c.rect(x+CW-12*mm,ytop-CH+3*mm,7*mm,7*mm,fill=0,stroke=1); c.setFillColor(INK); c.setFont('R',6.5); c.drawRightString(x+CW-13.5*mm,ytop-CH+5.5*mm,'Hecho')
    c.showPage()
# ---------- progreso ----------
c.setFillColor(CREAM); c.rect(0,0,W,H,fill=1,stroke=0)
c.setFillColor(HexColor('#E63946')); c.setFont('B',24); c.drawCentredString(W/2,H-24*mm,'Mi progreso: 60 días'); c.setFillColor(INK); c.setFont('R',11); c.drawCentredString(W/2,H-32*mm,'Tachá cada día cuando lo completes. ¡Ya casi tenés tu diploma!')
bw=(W-30*mm)/6; bh=(H-70*mm)/10
for d in range(1,61):
    r=(d-1)//6; k=(d-1)%6; x=15*mm+k*bw; y=H-42*mm-(r+1)*bh
    col=HexColor(SEMANAS[wk(d) if d<57 else 8][1]); c.setStrokeColor(col); c.setLineWidth(1.6); c.setFillColor(white); c.roundRect(x+1.5*mm,y+1.5*mm,bw-3*mm,bh-3*mm,3*mm,fill=1,stroke=1)
    c.setFillColor(col); c.setFont('B',15); c.drawString(x+5*mm,y+bh-9*mm,str(d))
c.showPage()
# ---------- diploma ----------
c.setFillColor(HexColor('#FFD93D')); c.rect(0,0,W,H,fill=1,stroke=0)
c.setFillColor(white); c.roundRect(12*mm,12*mm,W-24*mm,H-24*mm,8*mm,fill=1,stroke=0)
c.setStrokeColor(HexColor('#E63946')); c.setLineWidth(3); c.roundRect(18*mm,18*mm,W-36*mm,H-36*mm,6*mm,fill=0,stroke=1)
c.setFillColor(HexColor('#E63946')); c.setFont('B',40); c.drawCentredString(W/2,H-65*mm,'DIPLOMA')
c.setFillColor(INK); c.setFont('B',20); c.drawCentredString(W/2,H-85*mm,'Gran Constructor de Vacaciones')
c.setFont('R',14); c.drawCentredString(W/2,H-110*mm,'Se entrega a')
c.setStrokeColor(INK); c.setLineWidth(1); c.line(40*mm,H-135*mm,W-40*mm,H-135*mm)
c.setFont('R',14); para(c,"por completar los <b>60 días de vacaciones</b>,<br/>armar muchísimos juguetes de papel<br/>y jugar con todos.",25*mm,H-148*mm,W-50*mm,15,21,align=1)
c.setFont('R',12); c.drawString(35*mm,45*mm,'Fecha: ____ / ____ / ________'); c.drawRightString(W-35*mm,45*mm,'Firma: ____________________')
c.setFillColor(HexColor('#2E86C1')); c.setFont('B',12); c.drawCentredString(W/2,30*mm,'MUNDO PAPEL · Juguetes de papel para imprimir')
c.showPage(); c.save()
