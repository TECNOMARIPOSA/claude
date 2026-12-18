import os,sys
os.environ['OUT']='../bonos/bono-5-etiquetas-y-tarjetas.pdf'
os.environ['TITLE']='Bono 5 · Etiquetas y tarjetas'
os.environ['BOOK']='Bono 5'
sys.path.insert(0,'.')
from bonos_lib import *
import math as _m

def cutbox(x,y,w,h,r=0.35):
    c.setStrokeColor(GREY); c.setLineWidth(.7); c.setDash(3,2)
    c.roundRect(P(x),P(y),P(w),P(h),P(r),stroke=1,fill=0); c.setDash()
def starshape(cx,cy,R,col):
    pts=[]
    for i in range(10):
        a=_m.pi/2+i*_m.pi/5; rr=R if i%2==0 else R*0.45
        pts.append((cx+rr*_m.cos(a),cy+rr*_m.sin(a)))
    p=c.beginPath(); p.moveTo(P(pts[0][0]),P(pts[0][1]))
    for q in pts[1:]: p.lineTo(P(q[0]),P(q[1]))
    p.close(); c.setFillColor(col); c.drawPath(p,stroke=0,fill=1)
def line_blank(x,y,w): c.setStrokeColor(GREY); c.setLineWidth(.7); c.line(P(x),P(y),P(x+w),P(y))
def tag(x,y,w=5.4,h=7.4):
    cutbox(x,y,w,h,0.5)
    c.setFillColor(CREAM); c.setStrokeColor(PINK); c.setLineWidth(1.2); c.roundRect(P(x+.15),P(y+.15),P(w-.3),P(h-.3),P(.4),stroke=1,fill=0)
    c.setStrokeColor(GREY); c.setFillColor(white); c.circle(P(x+w/2),P(y+h-0.75),P(0.22),stroke=1,fill=1)
    starshape(x+w/2,y+h-2.3,0.7,PINK)
    c.setFillColor(BLUE); c.setFont('H',15); c.drawCentredString(P(x+w/2),P(y+h-3.8),'Hecho a mano')
    c.setFillColor(GREY); c.setFont('T',9); c.drawCentredString(P(x+w/2),P(y+h-4.4),'con mucho cariño por')
    line_blank(x+.7,y+h-5.2,w-1.4)
    c.setFont('T',8); c.setFillColor(GREY); c.drawCentredString(P(x+w/2),P(y+1.0),'Lavar a mano · No apto menores de 3 años')
    c.drawCentredString(P(x+w/2),P(y+0.6),'sin supervisión')
def card_care(x,y,w=8.6,h=6.2):
    cutbox(x,y,w,h)
    c.setFillColor(BLUE); c.setFont('H',13); c.drawString(P(x+.5),P(y+h-1.0),'Cómo cuidar tu pieza')
    c.setStrokeColor(PINK); c.setLineWidth(1.5); c.line(P(x+.5),P(y+h-1.25),P(x+2.5),P(y+h-1.25))
    text(c,x+.5,y+h-1.5,w-1.0,'• Lavar a <b>mano</b> con agua fría.<br/>• No retorcer ni centrifugar.<br/>• Secar a la sombra.<br/>• Planchar suave, del revés.<br/>• Mantener lejos del fuego.',size=9.5)
    c.setFont('T',7.5); c.setFillColor(GREY); c.drawString(P(x+.5),P(y+.6),'Contiene piezas chicas: no apto para menores de 3 años sin supervisión.')
def card_thanks(x,y,w=8.6,h=6.2):
    cutbox(x,y,w,h)
    starshape(x+w-1.0,y+h-1.0,0.6,PINK)
    c.setFillColor(BLUE); c.setFont('H',16); c.drawString(P(x+.6),P(y+h-1.2),'¡Gracias por tu compra!')
    text(c,x+.6,y+h-1.6,w-1.4,'Este libro (o muñeco) lo cosí a mano pensando en vos.<br/>Contame cómo les fue y mostrame cómo juegan:',size=10)
    line_blank(x+.6,y+1.9,w-1.2); line_blank(x+.6,y+1.2,w-1.2)
    c.setFont('T',8); c.setFillColor(GREY); c.drawString(P(x+.6),P(y+0.5),'Con cariño: ________________________')
def small(x,y,w,h,txt,sub=None):
    cutbox(x,y,w,h,0.2)
    c.setFillColor(INK); c.setFont('TB',8.5); c.drawCentredString(P(x+w/2),P(y+h/2+0.15),txt)
    if sub: c.setFont('T',6.8); c.setFillColor(GREY); c.drawCentredString(P(x+w/2),P(y+h/2-0.35),sub)

portada('COLECCIÓN DE CUENTOS DE TELA  ·  BONO 5','Etiquetas','y tarjetas','Para presentar tus piezas, regalarlas o venderlas','21-bono5-etiquetas-y-tarjetas.jpg')

newpage('Cómo usar este bono',None,outline='Cómo usarlo')
y=H-3.4
y=text(c,1.6,y,17.8,'Estas hojas están listas para imprimir y recortar. Sirven para <b>regalar</b> lo que cosés con más cariño y para <b>vender</b> con una presentación profesional, aunque recién empieces.',size=12)-0.4
chip(1.6,y-0.2,'LO QUE VAS A ENCONTRAR',PINK,6.2); y-=1.0
y=bullets(c,1.6,y,17.6,['<b>Etiquetas para colgar</b> (9 por hoja): con agujerito para pasar un cordel.','<b>Tarjetas de cuidado</b> (6 por hoja): cómo lavar y guardar la pieza.','<b>Tarjetas de agradecimiento</b> (6 por hoja).','<b>Etiquetitas chicas</b> para coser o pegar: «Hecho a mano», «Lavar a mano» y la advertencia de menores de 3 años.','<b>Cartel para ferias</b> y consejos de presentación y precio.'],size=11)-0.3
chip(1.6,y-0.2,'CÓMO IMPRIMIRLAS',BLUE,4.8); y-=1.0
y=numbered(c,1.6,y,17.6,['Imprimí en <b>cartulina o papel de 150 a 250 g</b>, tamaño A4 o Carta al <b>100 %</b>.','Recortá por la línea de puntos con tijera o con una guillotina.','Con un <b>perforador</b> o una punta, hacé el agujerito donde indica y pasá un cordel, lana fina o cinta.','Completá los espacios en blanco con lápiz, marcador o sello.'],size=11)-0.3
box_note(1.6,y,17.8,'Antes de vender: seguridad de juguetes','Lo que cosés para chicos puede considerarse un juguete. Averiguá qué normas de seguridad y etiquetado rigen en tu país o provincia (por ejemplo, para piezas pequeñas y menores de 3 años) y consultá en tu municipio o cámara de comercio. Estas hojas incluyen la advertencia habitual, pero <b>no reemplazan</b> la norma que te corresponda.',col=SOFTPINK,edge=PINK)

newpage('Etiquetas para colgar','9 por hoja · Hecho a mano con cariño',outline='Etiquetas')
for r in range(3):
    for k in range(3): tag(1.4+k*6.1,2.0+r*7.85)
newpage('Tarjetas de cuidado','6 por hoja · Cómo lavar y guardar',outline='Tarjetas de cuidado')
for r in range(3):
    for k in range(2): card_care(1.4+k*9.1,2.0+r*7.5)
newpage('Tarjetas de agradecimiento','6 por hoja · Para meter en la bolsa',outline='Agradecimiento')
for r in range(3):
    for k in range(2): card_thanks(1.4+k*9.1,2.0+r*7.5)

newpage('Etiquetitas para coser o pegar',None,outline='Etiquetitas')
y0=H-4.2
c.setFont('T',10); c.setFillColor(GREY); c.drawString(P(1.6),P(y0),'Imprimí en tela termoadhesiva imprimible, o en papel y pegá con cola. Recortá y coselas en un borde interno.')
items=[('HECHO A MANO','con cariño'),('LAVAR A MANO','agua fría'),('NO APTO MENORES','DE 3 AÑOS SIN SUPERVISIÓN'),('MATERIALES','algodón y fieltro'),('PIEZAS CHICAS','mantener alejado de bebés'),('HECHO EN ARGENTINA','con mucho amor')]
for i in range(18):
    t,s=items[i%6]; r,k=divmod(i,3)
    small(1.6+k*6.1,y0-1.6-r*2.2,5.8,1.8,t,s)
newpage('Cartel para la feria o la vitrina',None,outline='Cartel feria')
c.setFillColor(HexColor('#fffdf8')); c.setStrokeColor(PINK); c.setLineWidth(2); c.roundRect(P(1.8),P(3.0),P(17.4),P(H-7.0),P(0.6),stroke=1,fill=1)
starshape(W/2,H-8.0,1.6,PINK)
c.setFillColor(BLUE); c.setFont('H',34); c.drawCentredString(P(W/2),P(H-11.5),'Libros de tela'); c.drawCentredString(P(W/2),P(H-13.1),'para jugar')
c.setFillColor(GREY); c.setFont('T',16); c.drawCentredString(P(W/2),P(H-14.6),'Hechos a mano con mucho cariño')
c.setStrokeColor(GREY); c.setLineWidth(.8); c.line(P(5.5),P(H-18.2),P(W-5.5),P(H-18.2)); c.line(P(5.5),P(H-20.2),P(W-5.5),P(H-20.2))
c.setFont('T',12); c.drawString(P(5.5),P(H-17.6),'Modelo:'); c.drawString(P(5.5),P(H-19.6),'Precio:')
c.setFont('T',11); c.drawCentredString(P(W/2),P(5.2),'Pedidos y consultas: ______________________________')

newpage('Cómo presentar y cuánto cobrar',None,outline='Presentar y precio')
y=H-3.6
chip(1.6,y-0.2,'PRESENTACIÓN',PINK,3.6); y-=1.0
y=bullets(c,1.6,y,17.6,['Envolvé el libro en una <b>bolsa de tela con cordón</b> (hay un paso en el libro de Navidad) o en una caja con papel de seda.','Atá la <b>etiqueta para colgar</b> con un cordel y metele la <b>tarjeta de cuidado</b> y la de agradecimiento.','Sacá fotos con <b>luz natural</b>, fondo liso y el libro abierto con los muñecos adentro.'],size=11)-0.3
chip(1.6,y-0.2,'CÓMO CALCULAR EL PRECIO',BLUE,6.0); y-=1.0
y=text(c,1.6,y,17.6,'Una fórmula simple para no vender a pérdida:',size=11.5)-0.2
y=box_note(1.6,y,17.8,'Precio = materiales + tu tiempo + 10 %','<b>Materiales:</b> sumá lo que gastaste en telas, fieltro, relleno e hilos (aunque sea poco).<br/><b>Tu tiempo:</b> horas que tardaste × lo que querés ganar por hora.<br/><b>Imprevistos:</b> sumale un 10 % para envíos, etiquetas y reposición de herramientas.',col=SOFTBLUE,edge=BLUE)
y=box_note(1.6,y,17.8,'Un ejemplo (con números inventados para que se entienda)','Si los materiales salieron <b>$10.000</b>, tardaste <b>10 horas</b> y querés ganar <b>$2.000 por hora</b>: 10.000 + 20.000 = 30.000, más 10 % = <b>$33.000</b>. Ajustalo a tus costos y a lo que paga tu zona.',col=SOFTPINK,edge=PINK)
chip(1.6,y-0.2,'TEXTO PARA PUBLICAR',PINK,5.0); y-=1.0
y=text(c,1.6,y,17.6,'<i>«Libro de tela para jugar, hecho a mano. Tiene [cantidad] escenas y dos muñecos. Medidas: 20 × 22 cm. Se lava a mano. Contiene piezas chicas: no apto para menores de 3 años sin supervisión. Consultá disponibilidad y envíos.»</i>',size=11)-0.3
cierre()
print('pages',pg[0])
