from reportlab.pdfgen import canvas
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, black, white
from reportlab.lib.utils import ImageReader
import textwrap
pdfmetrics.registerFont(TTFont('S','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('SB','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
pdfmetrics.registerFont(TTFont('SR','/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'))
PLUM=HexColor('#c2185b');DEEP=HexColor('#4a1470');ORG=HexColor('#ff8a3d');GREY=HexColor('#666666');SOFT=HexColor('#fff3fa')
OUT='/home/user/claude/OUTPUTS/mvp-casita/casita-de-munecas-de-tela-MVP-A4.pdf'
IMG='/home/user/claude/OUTPUTS/imagenes-cuentos-de-tela/web/'
c=canvas.Canvas(OUT,pagesize=(21*cm,29.7*cm));c.setTitle('Casita de Muñecas de Tela · Patrón PDF (MVP)');c.setAuthor('[TU MARCA]')
W,H=21,29.7
page=[0]
def P(v): return v*cm
def footer():
    page[0]+=1
    c.setFont('S',8);c.setFillColor(GREY);c.drawCentredString(P(W/2),P(0.8),f'Casita de Muñecas de Tela · MVP · página {page[0]}')
def newpage(title=None,sub=None):
    c.showPage()
    if title:
        c.setFillColor(DEEP);c.setFont('SR',20);c.drawString(P(1.5),P(H-2.2),title)
        if sub:
            c.setFillColor(GREY);c.setFont('S',10);c.drawString(P(1.5),P(H-2.9),sub)
    c.setFillColor(black)
def para(x,y,txt,w=18,size=11,lead=0.55,font='S',color=black):
    c.setFont(font,size);c.setFillColor(color)
    ch=int(w*cm/(size*0.53))
    for line in txt.split('\n'):
        for l in (textwrap.wrap(line,ch) or ['']):
            c.drawString(P(x),P(y),l);y-=lead
    return y
def bullets(x,y,items,**k):
    for it in items:
        c.setFillColor(PLUM);c.circle(P(x),P(y+0.15),2.2,fill=1,stroke=0);c.setFillColor(black)
        y=para(x+0.4,y,it,**k)-0.12
    return y
def cutstyle():
    c.setStrokeColor(black);c.setLineWidth(1.1);c.setDash()
def label(x,y,t,size=8):
    c.setFont('SB',size);c.setFillColor(DEEP);c.drawCentredString(P(x),P(y),t);c.setFillColor(black)
def photo_ph(x,y,w,h,t):
    c.setStrokeColor(HexColor('#e6a8cf'));c.setDash(4,3);c.setFillColor(HexColor('#fff0f8'));c.rect(P(x),P(y),P(w),P(h),fill=1,stroke=1)
    c.setDash();c.setFillColor(HexColor('#a0447d'));c.setFont('S',8);c.drawCentredString(P(x+w/2),P(y+h/2),t);c.setFillColor(black)
# ---------- shape primitives (cm, origin = bottom-left, return nothing) ----------
def path_poly(pts,x,y,close=True,fill=None):
    p=c.beginPath();p.moveTo(P(x+pts[0][0]),P(y+pts[0][1]))
    for a,b in pts[1:]:p.lineTo(P(x+a),P(y+b))
    if close:p.close()
    cutstyle();c.drawPath(p,stroke=1,fill=0)
def rrect(x,y,w,h,r=0.3):
    cutstyle();c.roundRect(P(x),P(y),P(w),P(h),P(r),stroke=1,fill=0)
def ell(x,y,w,h):
    cutstyle();c.ellipse(P(x),P(y),P(x+w),P(y+h),stroke=1,fill=0)
def seam(x,y,w,h,r=0.3,m=0.5):
    c.setDash(2,2);c.setLineWidth(0.5);c.setStrokeColor(GREY);c.roundRect(P(x+m),P(y+m),P(w-2*m),P(h-2*m),P(r),stroke=1,fill=0);c.setDash();cutstyle()
def note(x,y,t,size=7.5,col=GREY):
    c.setFont('S',size);c.setFillColor(col);c.drawCentredString(P(x),P(y),t);c.setFillColor(black)
# ---- doll pieces ----
def body(x,y):  # 6 wide x 15 tall approx (incl. head)
    cutstyle()
    p=c.beginPath()
    # right leg, up to body, head, left side
    pts=[(1.7,0),(3.0,0),(3.0,5.4),(3.0,5.4)]
    p.moveTo(P(x+1.2),P(y));p.lineTo(P(x+2.8),P(y));p.lineTo(P(x+2.8),P(y+5.2))
    p.lineTo(P(x+3.2),P(y+5.2));p.lineTo(P(x+3.2),P(y));p.lineTo(P(x+4.8),P(y));p.lineTo(P(x+4.8),P(y+5.6))
    p.lineTo(P(x+5.6),P(y+5.9));p.lineTo(P(x+5.6),P(y+9.3));p.lineTo(P(x+4.0),P(y+9.6))
    p.curveTo(P(x+4.0),P(y+9.9),P(x+4.0),P(y+10.0),P(x+4.8),P(y+10.4))
    p.curveTo(P(x+5.6),P(y+11.2),P(x+5.6),P(y+13.6),P(x+4.8),P(y+14.4))
    p.curveTo(P(x+4.2),P(y+15.0),P(x+1.8),P(y+15.0),P(x+1.2),P(y+14.4))
    p.curveTo(P(x+0.4),P(y+13.6),P(x+0.4),P(y+11.2),P(x+1.2),P(y+10.4))
    p.curveTo(P(x+2.0),P(y+10.0),P(x+2.0),P(y+9.9),P(x+2.0),P(y+9.6))
    p.lineTo(P(x+0.4),P(y+9.3));p.lineTo(P(x+0.4),P(y+5.9));p.lineTo(P(x+1.2),P(y+5.6));p.close()
    c.drawPath(p,stroke=1,fill=0)
    # two legs split line is represented by the inner gap
    c.setDash(2,2);c.setLineWidth(0.5);c.setStrokeColor(GREY);c.line(P(x+3.0),P(y+5.2),P(x+3.0),P(y+0.4));c.setDash();cutstyle()
def arm(x,y):
    cutstyle();c.roundRect(P(x),P(y),P(1.8),P(5.0),P(0.8),stroke=1,fill=0)
def hair(x,y):  # cap
    cutstyle();p=c.beginPath()
    p.moveTo(P(x),P(y));p.curveTo(P(x-0.2),P(y+3.2),P(x+1.0),P(y+4.9),P(x+2.6),P(y+4.9))
    p.curveTo(P(x+4.2),P(y+4.9),P(x+5.4),P(y+3.2),P(x+5.2),P(y))
    p.curveTo(P(x+4.0),P(y+1.2),P(x+1.2),P(y+1.2),P(x),P(y));c.drawPath(p,stroke=1,fill=0)
def pigtail(x,y): ell(x,y,1.6,3.0)
def dress(x,y):  # 8 wide x 6.2 tall
    cutstyle();p=c.beginPath()
    p.moveTo(P(x+0.0),P(y));p.lineTo(P(x+8.0),P(y));p.lineTo(P(x+5.6),P(y+5.9));p.curveTo(P(x+4.8),P(y+5.2),P(x+3.2),P(y+5.2),P(x+2.4),P(y+5.9));p.close();c.drawPath(p,stroke=1,fill=0)
def shirt(x,y):  # 8.4 wide x 6.2 tall
    cutstyle();p=c.beginPath()
    p.moveTo(P(x+1.6),P(y));p.lineTo(P(x+6.8),P(y));p.lineTo(P(x+6.8),P(y+3.8));p.lineTo(P(x+8.4),P(y+4.0));p.lineTo(P(x+7.8),P(y+5.9));p.lineTo(P(x+5.8),P(y+6.2))
    p.curveTo(P(x+5.0),P(y+5.2),P(x+3.4),P(y+5.2),P(x+2.6),P(y+6.2));p.lineTo(P(x+0.6),P(y+5.9));p.lineTo(P(x+0.0),P(y+4.0));p.lineTo(P(x+1.6),P(y+3.8));p.close();c.drawPath(p,stroke=1,fill=0)
def shorts(x,y):  # 6 wide x 4 tall
    cutstyle();p=c.beginPath()
    p.moveTo(P(x),P(y));p.lineTo(P(x+2.6),P(y));p.lineTo(P(x+3.0),P(y+1.6));p.lineTo(P(x+3.4),P(y));p.lineTo(P(x+6.0),P(y));p.lineTo(P(x+5.6),P(y+4.0));p.lineTo(P(x+0.4),P(y+4.0));p.close();c.drawPath(p,stroke=1,fill=0)
# ---- book scene pieces ----
def windowp(x,y,w=4.2,h=4.2):
    rrect(x,y,w,h,0.2);c.setDash(2,2);c.setLineWidth(.5);c.line(P(x+w/2),P(y),P(x+w/2),P(y+h));c.line(P(x),P(y+h/2),P(x+w),P(y+h/2));c.setDash();cutstyle()
def door(x,y,w=4.6,h=7.0):
    cutstyle();p=c.beginPath();p.moveTo(P(x),P(y));p.lineTo(P(x),P(y+h-w/2));p.arcTo(P(x),P(y+h-w),P(x+w),P(y+h),startAng=180,extent=-180);p.lineTo(P(x+w),P(y));p.close();c.drawPath(p,stroke=1,fill=0)
    c.circle(P(x+w-0.8),P(y+h/2-0.5),P(0.25),stroke=1,fill=0)
def pot(x,y,w=2.6,h=3.0):
    cutstyle();p=c.beginPath();p.moveTo(P(x),P(y+h));p.lineTo(P(x+w),P(y+h));p.lineTo(P(x+w-0.4),P(y));p.lineTo(P(x+0.4),P(y));p.close();c.drawPath(p,stroke=1,fill=0)
def leaf(x,y,h=3.2): 
    cutstyle();p=c.beginPath();p.moveTo(P(x),P(y));p.curveTo(P(x-0.9),P(y+h*0.4),P(x-0.2),P(y+h*0.9),P(x),P(y+h));p.curveTo(P(x+0.2),P(y+h*0.9),P(x+0.9),P(y+h*0.4),P(x),P(y));c.drawPath(p,stroke=1,fill=0)
def roof(x,y,w=11,h=4.0):
    path_poly([(0,0),(w,0),(w/2+1.0,h),(w/2-1.0,h)],x,y)
def bed(x,y,w=9.5,h=4.2): rrect(x,y,w,h,0.4)
def pocketbed(x,y,w=9.5,h=6.0):
    rrect(x,y,w,h,0.5);c.setDash(2,2);c.setLineWidth(.5);c.setStrokeColor(GREY);c.line(P(x+0.8),P(y+h-0.5),P(x+w-0.8),P(y+h-0.5));c.setDash();cutstyle()
def blanket(x,y,w=7.0,h=4.5): rrect(x,y,w,h,0.5)
def pillow(x,y,w=3.6,h=2.4): ell(x,y,w,h)
def dresser(x,y,w=6.0,h=5.0):
    rrect(x,y,w,h,0.3);rrect(x+0.4,y+2.7,w-0.8,1.9,0.2);rrect(x+0.4,y+0.4,w-0.8,1.9,0.2)
def shelf(x,y,w=6.0,h=0.9): rrect(x,y,w,h,0.15)
def bookp(x,y,w=1.6,h=2.2): rrect(x,y,w,h,0.15)
def sofa(x,y,w=8.0,h=5.0):
    rrect(x,y+1.8,w,h-1.8,0.8);rrect(x+0.8,y,w-1.6,2.6,0.4)
def cushion(x,y,w=2.4,h=2.4): rrect(x,y,w,h,0.5)
def curtain(x,y,w=1.8,h=5.2): 
    cutstyle();p=c.beginPath();p.moveTo(P(x),P(y+h));p.lineTo(P(x+w),P(y+h));p.lineTo(P(x+w),P(y+0.5));p.curveTo(P(x+w*0.7),P(y+0.9),P(x+w*0.3),P(y-0.2),P(x),P(y+0.3));p.close();c.drawPath(p,stroke=1,fill=0)
def lamp(x,y,w=3.2,h=2.4):
    cutstyle();p=c.beginPath();p.moveTo(P(x+0.6),P(y+h));p.lineTo(P(x+w-0.6),P(y+h));p.lineTo(P(x+w),P(y));p.lineTo(P(x),P(y));p.close();c.drawPath(p,stroke=1,fill=0)
    rrect(x+w/2-0.2,y-3.2,0.4,3.2,0.1);ell(x+w/2-1.0,y-3.8,2.0,0.7)
def rug(x,y,w=8.0,h=3.0): ell(x,y,w,h)
def painting(x,y,w=3.0,h=3.8): rrect(x,y,w,h,0.2)
# ============ PAGES ============
# 1 PORTADA
c.setFillColor(DEEP);c.rect(0,P(H-6.6),P(W),P(6.6),stroke=0,fill=1)
c.setFillColor(white);c.setFont('SB',11);c.drawCentredString(P(W/2),P(H-1.7),'PATRÓN PDF · VERSIÓN MVP (PROTOTIPO)')
c.setFont('SR',30);c.drawCentredString(P(W/2),P(H-3.4),'Casita de Muñecas')
c.drawCentredString(P(W/2),P(H-4.9),'de Tela')
c.setFont('S',12);c.drawCentredString(P(W/2),P(H-5.8),'Muñeca niña y niño + libro de la casita · Se cose a mano, a máquina o se pega')
c.drawImage(ImageReader(IMG+'04-casita-tapa-con-munecos.jpg'),P(4.5),P(5.2),P(12),P(12),preserveAspectRatio=True)
c.setFillColor(GREY);c.setFont('S',8.5);c.drawCentredString(P(W/2),P(4.4),'Ilustración de referencia generada con IA. Reemplazala por la foto de tu pieza terminada.')
c.setFillColor(PLUM);c.setFont('SB',13);c.drawCentredString(P(W/2),P(3.2),'[TU MARCA] · [tu@email.com]')
footer()
# 2 MATERIALES
newpage('Qué necesitás','Todo se consigue en una mercería o con tus retazos')
y=H-4.0
y=para(1.5,y,'MATERIALES',font='SB',size=11,color=PLUM)-0.2
y=bullets(1.5,y,['Retazos de telas de algodón o lino en varios colores y estampados (no hace falta fieltro).','Tela color piel o beige para el cuerpo de la muñeca (30 × 25 cm).','Tela gruesa o lino para las páginas del libro (3 piezas de 24 × 26 cm) y tela de forro del mismo tamaño.','Guata fina o friselina gruesa para dar cuerpo a las páginas (3 piezas de 22 × 24 cm).','Relleno sintético (vellón siliconado) para la muñeca.','Hilo del color de cada tela, agujas, alfileres, tijera y lápiz o tiza.','Pegamento para tela (si preferís pegar en vez de coser).','Abrojo (velcro) adhesivo o para coser: 4 tiras de 1 cm para el libro del estante.','Botones chicos y lana marrón o negra para el pelo; hilo negro para la carita.'],w=17.5)
y=para(1.5,y-0.2,'HERRAMIENTAS OPCIONALES',font='SB',size=11,color=PLUM)-0.2
y=bullets(1.5,y,['Máquina de coser (no es necesaria).','Plancha para marcar bordes y fijar la friselina.'],w=17.5)
y=para(1.5,y-0.2,'TIEMPO ESTIMADO',font='SB',size=11,color=PLUM)-0.2
para(1.5,y,'Muñeca: 1 a 2 horas. Libro de 3 páginas: 3 a 5 horas. Podés hacerlo en varias tardes.',w=17.5)
footer()
# 3 IMPRESION
newpage('Antes de imprimir','Los moldes están a tamaño real: imprimí al 100 %')
y=para(1.5,H-4.0,'1. Elegí hoja A4 y en el cuadro de impresión poné «Tamaño real» o «100 %». No uses «Ajustar a la página».\n2. Imprimí esta página primero y medí el cuadrado de abajo: tiene que medir exactamente 5 × 5 cm.\n3. Los moldes ya incluyen 0,5 cm de costura. La línea continua es el corte; la línea punteada marca la costura.\n4. En las piezas que dicen «cortar × 2» o «× 4», cortá esa cantidad de veces.\n5. Si vas a la imprenta, pedí A4, blanco y negro, sin escala.',w=17.5)
c.setStrokeColor(black);c.setLineWidth(1.2);c.rect(P(6.5),P(12.5),P(5),P(5),stroke=1,fill=0)
note(9,15,'5 × 5 cm',size=12,col=black)
c.setLineWidth(.6)
for i in range(0,18):
    h=0.5 if i%5 else 0.9;c.line(P(1.5+i),P(10.5),P(1.5+i),P(10.5+h))
c.line(P(1.5),P(10.5),P(18.5),P(10.5));c.setFont('S',7)
for i in range(0,18,5):c.drawString(P(1.5+i-0.1),P(10.0),f'{i}')
note(10,9.4,'regla de 17 cm (1 cm por marca)',size=8)
c.setFillColor(PLUM);c.setFont('SB',11);c.drawString(P(1.5),P(8.2),'Guía de piezas')
bullets(1.5,7.5,['Págs. 5 a 7: muñeca y su ropa (moldes).','Págs. 8 a 12: libro de la casita (estructura y moldes de cada página).','Págs. 13 a 15: mapa de armado, a tamaño real, para ubicar cada pieza.','Pág. 16: terminación, consejos y uso comercial.'],w=17.5)
footer()
# 4 MUÑECA PASO A PASO
newpage('La muñeca, paso a paso','Una vez hecha, juega en todos los libros')
steps=[('1. Cortá','Pasá los moldes de las págs. 5 a 7 a tus telas con lápiz o tiza. Cortá: cuerpo ×2 (piel), brazos ×4 (piel), pelo ×2, coletas ×2 (nena) y la ropa que elijas.'),
('2. Cosé el cuerpo','Con las caras de la tela enfrentadas, cosé el contorno del cuerpo con 0,5 cm de costura, dejando abierto el cuello y la cintura. Dale vuelta y rellená piernas y torso. Cerrá con puntada escondida.'),
('3. Brazos','Cosé los brazos de a pares, dales vuelta, rellenalos y fijalos a los costados del torso con puntadas firmes.'),
('4. Pelo y carita','Pegá o cosé el casquete de pelo sobre la cabeza. Para la nena, hacé dos colitas con las ovaladas y atalas con cinta. Bordá ojos con hilo negro y una sonrisa chiquita.'),
('5. Ropa','Vestido de la nena: cosé los laterales y el borde del cuello. Remera y short del nene: cosé hombros y laterales, y el tiro del short. Todo se pone al muñeco sin cierres.')]
yy=H-4.0
for i,(t,d) in enumerate(steps):
    c.setFillColor(PLUM);c.setFont('SB',11);c.drawString(P(1.5),P(yy),t);c.setFillColor(black)
    para(1.5,yy-0.55,d,w=12.5,size=9.5,lead=0.47)
    photo_ph(14.4,yy-2.9,5.1,3.4,f'[FOTO PASO {i+1}]');yy-=4.6
footer()
# 5 MOLDE MUÑECA 1
newpage('Molde de la muñeca · piezas del cuerpo','Tamaño real · muñeca terminada: 15 cm')
body(1.8,10.2);label(4.6,25.6,'CUERPO · cortar ×2 (tela piel)')
seamnote=note(4.6,9.6,'tela piel · una pieza adelante y otra atrás',size=7)
for i,(ax,ay) in enumerate([(10.5,19.5),(13.5,19.5),(10.5,12.5),(13.5,12.5)]): arm(ax,ay)
label(13.2,25.0,'BRAZOS · cortar ×4 (tela piel)')
# placed arms: draw two rows of two arms
c.setFillColor(white)
note(13.2,18.9,'cosé de a pares: 2 piezas = 1 brazo',size=7)
c.setFillColor(black)
footer()
# 6 MOLDE PELO
newpage('Molde de la muñeca · pelo','Tamaño real')
hair(2.0,20.5);hair(8.5,20.5);label(7.6,26.0,'PELO (casquete) · cortar ×2 (lana o tela marrón)')
pigtail(15.0,21.2);pigtail(17.5,21.2);label(16.5,25.0,'COLITAS ×2 (solo nena)')
c.setFont('S',9.5);para(1.5,17.0,'Cosé o pegá un casquete adelante y otro atrás sobre la cabeza. Para el nene dejá el pelo corto: usá solo el casquete. Para la nena sumá las dos colitas a los costados y atalas con una cinta.',w=17.5)
c.setFillColor(HexColor('#fff0f8'));c.rect(P(1.5),P(5.5),P(18),P(9.5),stroke=0,fill=1);c.setFillColor(black)
para(2.0,14.2,'IDEAS PARA PERSONALIZAR',font='SB',size=10,color=PLUM)
bullets(2.0,13.4,['Pelo de lana en flequillo, rulos o trenza.','Moño, cinta o gorra en cualquier retazo.','Pecas con marcador para tela o hilo de bordar.','Cambiá los colores del vestido y del short para cada peque.'],w=16.5,size=9.5)
footer()
# 7 ROPA
newpage('Molde de la ropa','Tamaño real · cortar en telas distintas')
dress(1.5,19.2);label(5.5,26.0,'VESTIDO (nena) · cortar ×2')
shirt(10.5,19.2);label(14.7,26.0,'REMERA (nene) · cortar ×2')
shorts(1.5,11.8);label(4.5,16.8,'SHORT (nene) · cortar ×2')
c.setFont('S',9);para(9.5,15.0,'Con las caras de la tela enfrentadas cosé primero hombros y laterales. Dobladillo con tela doblada 0,5 cm y puntada corrida. Podés sumar cinta, botones o un delantal con un retazo de otro color.',w=10,size=9)
note(5.5,18.5,'dibujá lunares o puntos con pegamento y retazos',size=6.5)
footer()
# 8 BASE PAGINA + estructura
newpage('El libro de la casita · estructura','Cada página mide 20 × 22 cm (terminada)')
y=para(1.5,H-4.0,'El libro MVP tiene 3 páginas: la TAPA (casita por fuera), el DORMITORIO y el LIVING. Cada página lleva: 1 tela base + 1 forro + 1 guata. Se unen por el lomo y se cierran con una cinta o un abrojo.',w=17.5)
c.setStrokeColor(DEEP);c.setLineWidth(1.2)
x0=3.0;y0=9.5
for i,t in enumerate(['TAPA','DORMITORIO','LIVING']):
    xx=x0+i*5.5;c.rect(P(xx),P(y0),P(5),P(5.5),stroke=1,fill=0);note(xx+2.5,y0+2.8,t,size=9,col=DEEP)
note(10.5,8.7,'esquema: 3 páginas unidas por el lomo (no está a escala)',size=7.5)
para(1.5,7.5,'Orden de armado:\n1. Cortá las 3 telas base, 3 forros y 3 guatas con el molde de la página siguiente.\n2. Pegá o cosé las piezas de cada escena sobre la tela base (usá el mapa de armado, págs. 13 a 15).\n3. Apoyá el forro sobre la tela base (derecho con derecho) con la guata debajo, cosé el borde dejando 6 cm abiertos, dales vuelta y cerrá.\n4. Unir las 3 páginas por el lomo con una costura recta y reforzada.',w=17.5,size=10)
footer()
# 9 MOLDE BASE PAGINA
newpage('Molde de la página base','Tamaño real · cortar ×3 de tela base, ×3 de forro y ×3 de guata')
x=0.5;y=3.5
c.setStrokeColor(black);c.setLineWidth(1.1);c.rect(P(x),P(y),P(20),P(22),stroke=1,fill=0)
c.setDash(2,2);c.setLineWidth(.5);c.setStrokeColor(GREY);c.rect(P(x+0.5),P(y+0.5),P(19),P(21),stroke=1,fill=0);c.setDash();c.setStrokeColor(black)
note(10.5,14.5,'PÁGINA 20 × 22 cm (con 0,5 cm de costura incluidos)',size=10,col=DEEP)
note(10.5,13.5,'la línea de puntos es la costura',size=8)
note(10.5,12.5,'(si tu impresora corta el borde, agregá 1 mm al cortar)',size=7.5)
footer()
# 10 TAPA PIEZAS
newpage('Tapa · piezas de la casita por fuera','Tamaño real')
roof(1.5,20.5,11,4.0);label(7.0,25.1,'TECHO ×1')
windowp(13.5,20.5,4.2,4.2);label(15.6,25.1,'VENTANA ×1 (+ tela de cuadros)')
door(1.8,11.5,4.6,7.0);label(4.1,19.1,'PUERTA ×1')
pot(9.2,12.0,2.6,3.0);label(10.5,15.6,'MACETA ×1')
leaf(13.5,12.0);leaf(14.5,12.0,3.6);leaf(15.5,12.0);label(14.5,16.2,'HOJAS ×3')
c.setFont('S',9);para(1.5,9.3,'Armado de la tapa: techo arriba centrado, ventana a la izquierda de la puerta, maceta a la derecha y las hojas saliendo de la maceta. Botón en el picaporte.',w=17.5,size=9.5)
footer()
# 11 DORMITORIO PIEZAS
newpage('Dormitorio · piezas','Tamaño real · el bolsillo de la cama queda abierto arriba')
pocketbed(1.5,19.0,9.5,6.0);label(6.2,25.6,'CAMA (bolsillo) ×1')
blanket(11.5,19.5,7.0,4.5);label(15.0,24.5,'MANTA ×1')
pillow(1.5,15.5,3.6,2.4);label(3.3,18.5,'ALMOHADA ×1')
dresser(6.0,12.5,6.0,5.0);label(9.0,17.8,'CÓMODA ×1')
shelf(13.5,16.8,6.0,0.9);label(16.5,18.1,'ESTANTE ×1')
bookp(14.0,13.5,1.6,2.2);label(14.8,16.0,'LIBRO ×1 (con abrojo)')
lamp(1.8,8.0,3.2,2.4);label(3.4,11.5,'LÁMPARA ×1')
c.setFont('S',8.5);para(8.0,8.6,'El libro del estante va pegado con abrojo, así se puede sacar y poner. Coser la parte suave en el estante y la parte áspera en el libro.',w=11,size=8.5)
footer()
# 12 LIVING PIEZAS
newpage('Living · piezas','Tamaño real')
sofa(1.5,19.0,8.0,5.0);label(5.5,24.6,'SILLÓN ×1')
cushion(11.0,20.0,2.4,2.4);cushion(14.0,20.0,2.4,2.4);label(13.6,23.0,'ALMOHADONES ×2')
windowp(1.5,11.0,4.2,4.2);label(3.6,15.8,'VENTANA ×1')
curtain(7.0,11.0);curtain(9.3,11.0);label(8.6,16.8,'CORTINAS ×2')
painting(12.0,11.5,3.0,3.8);label(13.5,15.9,'CUADRO ×1')
rug(1.5,5.0,8.0,3.0);label(5.5,8.6,'ALFOMBRA ×1')
lamp(13.0,6.5,3.2,2.4);label(14.6,9.6,'LÁMPARA ×1')
footer()
# 13 MAPA TAPA (1:1)
newpage('Mapa de armado · TAPA','A tamaño real · ubicá cada pieza dentro del marco de 20 × 22')
x=0.5;y=3.5
c.setStrokeColor(DEEP);c.setLineWidth(1.0);c.rect(P(x),P(y),P(20),P(22),stroke=1,fill=0)
roof(x+4.5,y+16.0,11,4.0);windowp(x+2.2,y+9.0,4.2,4.2);door(x+10.2,y+2.2,4.6,7.0)
pot(x+3.0,y+2.2,2.6,3.0);leaf(x+3.6,y+5.2,2.4);leaf(x+4.3,y+5.2,3.0);leaf(x+5.0,y+5.2,2.4)
footer()
# 14 MAPA DORMITORIO (1:1)
newpage('Mapa de armado · DORMITORIO','A tamaño real · ubicá cada pieza dentro del marco de 20 × 22')
c.setStrokeColor(DEEP);c.rect(P(x),P(y),P(20),P(22),stroke=1,fill=0)
shelf(x+12.0,y+17.5,6.0,0.9);bookp(x+13.0,y+18.4,1.6,2.2)
pocketbed(x+1.0,y+8.5,9.5,6.0);pillow(x+1.5,y+14.8,3.6,2.4)
blanket(x+2.0,y+3.0,7.0,4.5)
dresser(x+12.0,y+3.5,6.0,5.0);lamp(x+13.4,y+13.0,3.2,2.4)
footer()
# 15 MAPA LIVING (1:1)
newpage('Mapa de armado · LIVING','A tamaño real · ubicá cada pieza dentro del marco de 20 × 22')
c.setStrokeColor(DEEP);c.rect(P(x),P(y),P(20),P(22),stroke=1,fill=0)
windowp(x+7.5,y+14.5,4.2,4.2);curtain(x+5.3,y+14.0);curtain(x+12.4,y+14.0)
painting(x+14.8,y+14.8,3.0,3.8)
sofa(x+2.0,y+7.5,8.0,5.0);cushion(x+3.0,y+11.0,2.4,2.4);cushion(x+6.4,y+11.0,2.4,2.4)
rug(x+3.0,y+2.8,8.0,3.0);lamp(x+13.5,y+9.5,3.2,2.4)
footer()
# 16 TERMINACION + USO COMERCIAL
newpage('Terminación, consejos y uso','')
y=para(1.5,H-3.4,'TERMINACIÓN',font='SB',size=11,color=PLUM)-0.2
y=bullets(1.5,y,['Pegá cada pieza con pegamento para tela y reforzá con puntadas rectas o punto festón alrededor.','Dejá las puntadas de la carita para el final y probá la expresión con alfileres.','Plancha suave del revés para que las páginas queden planas.','Probá todo con una tela de prueba antes de cortar las telas buenas.'],w=17.5)
y=para(1.5,y-0.2,'SEGURIDAD',font='SB',size=11,color=PLUM)-0.2
y=bullets(1.5,y,['Botones, ojos y piezas chicas son riesgo de atragantamiento: para menores de 3 años bordá todo en vez de pegar botones.','Lavado a mano y secado a la sombra.'],w=17.5)
y=para(1.5,y-0.2,'USO COMERCIAL',font='SB',size=11,color=PLUM)-0.2
y=bullets(1.5,y,['Podés vender lo que cosés con estos moldes.','No está permitido compartir ni revender este archivo PDF.','Si publicás fotos, nombrá a [TU MARCA] como autora del patrón.'],w=17.5)
c.setFillColor(HexColor('#fff0f8'));c.rect(P(1.5),P(2.5),P(18),P(6),stroke=0,fill=1)
para(2.2,7.2,'ESTE ES UN MVP',font='SB',size=11,color=PLUM)
para(2.2,6.5,'Falta antes de vender: coser y probar cada pieza, ajustar moldes y medidas según la prueba, sumar fotos propias de cada paso, completar los otros 3 ambientes de la casita (baño, comedor, cuarto de hobbies y placard) y los otros 3 libros.',w=16.5,size=9.5)
footer()
c.save();print('ok',page[0]+1)
