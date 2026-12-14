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
c.setFillColor(white);c.setFont('SB',11);c.drawCentredString(P(W/2),P(H-1.7),'PATRÓN PDF · VERSIÓN DE PRUEBA (PROTOTIPO)')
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
y=bullets(1.5,y,['Retazos de telas de algodón o lino en varios colores y estampados (no hace falta fieltro).','Tela color piel o beige para el cuerpo de la muñeca (30 × 25 cm).','Tela gruesa o lino para las páginas del libro (7 piezas de 24 × 26 cm: tapa + 6 ambientes) y tela de forro del mismo tamaño.','Guata fina o friselina gruesa para dar cuerpo a las páginas (7 piezas de 22 × 24 cm).','Relleno sintético (vellón siliconado) para la muñeca.','Hilo del color de cada tela, agujas, alfileres, tijera y lápiz o tiza.','Pegamento para tela (si preferís pegar en vez de coser).','Abrojo (velcro) adhesivo o para coser: 4 tiras de 1 cm para el libro del estante.','Botones chicos y lana marrón o negra para el pelo; hilo negro para la carita.'],w=17.5)
y=para(1.5,y-0.2,'HERRAMIENTAS OPCIONALES',font='SB',size=11,color=PLUM)-0.2
y=bullets(1.5,y,['Máquina de coser (no es necesaria).','Plancha para marcar bordes y fijar la friselina.'],w=17.5)
y=para(1.5,y-0.2,'TIEMPO ESTIMADO',font='SB',size=11,color=PLUM)-0.2
para(1.5,y,'Muñeca: 1 a 2 horas. Libro de 7 páginas: 8 a 12 horas. Podés hacerlo en varias tardes.',w=17.5)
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
bullets(1.5,7.5,['Págs. 5 a 7: muñeca y su ropa (moldes).','Págs. 8 a 15: libro de la casita (estructura y moldes de cada página).','Págs. 16 a 22: mapas de armado a tamaño real, uno por página.','Págs. 23 a 24: paso a paso del libro.','Pág. 25: terminación, consejos y uso comercial.'],w=17.5)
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

# ---- extra pieces ----
def tub(x,y,w=10.5,h=4.8): rrect(x,y,w,h,1.0);rrect(x+0.6,y+0.6,w-1.2,h-1.8,0.7)
def sink(x,y,w=6.0,h=3.0): rrect(x,y,w,h,0.3);ell(x+1.2,y+h-1.3,w-2.4,0.9)
def mirror(x,y,w=3.6,h=4.6): ell(x,y,w,h)
def towel(x,y,w=3.2,h=3.8):
    rrect(x,y,w,h,0.2);c.setDash(2,2);c.setLineWidth(.5);c.line(P(x),P(y+h*0.3),P(x+w),P(y+h*0.3));c.line(P(x),P(y+h*0.7),P(x+w),P(y+h*0.7));c.setDash();cutstyle()
def toilet(x,y):
    ell(x,y,3.2,2.4);rrect(x+0.3,y+2.2,2.6,2.0,0.2)
def pendant(x,y,w=3.6,h=2.6):
    path_poly([(0.6,h),(w-0.6,h),(w,0),(0,0)],x,y)
def chair(x,y,flip=False):
    pts=[(0,0),(0,5),(1.2,5),(1.2,2.0),(3.4,2.0),(3.4,0)]
    if flip: pts=[(3.4-a,b) for a,b in pts]
    path_poly(pts,x,y)
def table_top(x,y,w=10.4,h=1.3): rrect(x,y,w,h,0.2)
def leg(x,y,w=1.0,h=5.0): rrect(x,y,w,h,0.15)
def teapot(x,y): ell(x,y,2.6,1.8);ell(x+0.9,y+1.7,0.8,0.4)
def plate(x,y): ell(x,y,2.4,0.8)
def easel_board(x,y,w=5.0,h=6.5): rrect(x,y,w,h,0.2)
def canvas_p(x,y,w=4.0,h=4.4): rrect(x,y,w,h,0.15)
def palette(x,y): ell(x,y,3.4,2.4);c.circle(P(x+2.3),P(y+1.3),P(0.3),stroke=1,fill=0)
def hanger(x,y):
    path_poly([(0,0),(2.4,0),(1.2,1.0)],x,y)
def minidress(x,y):
    path_poly([(0,0),(3.0,0),(2.2,3.0),(0.8,3.0)],x,y)
def minishirt(x,y):
    path_poly([(0.5,0),(2.5,0),(2.5,2.0),(3.2,2.3),(2.8,3.0),(0.2,3.0),(-0.2,2.3),(0.5,2.0)],x,y)
def minishort(x,y):
    path_poly([(0,0),(1.3,0),(1.5,0.8),(1.7,0),(3.0,0),(2.8,2.4),(0.2,2.4)],x,y)
def shoe(x,y): ell(x,y,1.6,0.8)
def box(x,y,w=4.0,h=2.8): rrect(x,y,w,h,0.3)
FX=0.5;FY=3.5
def frame(title):
    newpage(title,'A tamaño real · ubicá cada pieza dentro del marco de 20 × 22 cm')
    c.setStrokeColor(DEEP);c.setLineWidth(1.0);c.rect(P(FX),P(FY),P(20),P(22),stroke=1,fill=0)
# 8 ESTRUCTURA
newpage('El libro de la casita · estructura','Cada página mide 20 × 22 cm (terminada)')
para(1.5,H-4.0,'El libro tiene 7 páginas: la TAPA (casita por fuera) y 6 ambientes: DORMITORIO, LIVING, BAÑO, COMEDOR, HOBBIES y PLACARD. Cada página lleva: 1 tela base + 1 forro + 1 guata. Se unen en fila por el lomo, como un acordeón, y se cierran con cinta o abrojo.',w=17.5)
c.setStrokeColor(DEEP);c.setLineWidth(1.2)
names=['TAPA','DORMITORIO','LIVING','BAÑO','COMEDOR','HOBBIES','PLACARD']
bw=2.3
for i,t in enumerate(names):
    xx=1.8+i*(bw+0.1);c.rect(P(xx),P(16.0),P(bw),P(2.6),stroke=1,fill=0);note(xx+bw/2,17.2,t,size=5.6,col=DEEP)
note(10.5,15.4,'esquema: 7 páginas unidas por el lomo (no está a escala)',size=7.5)
para(1.5,13.7,'Orden de armado resumido (el detalle está en las págs. 23 y 24):\n1. Cortá 7 telas base, 7 forros y 7 guatas con el molde de la pág. 9.\n2. Pegá o cosé las piezas de cada escena sobre su tela base (mapas de las págs. 16 a 22).\n3. Armá cada página con guata, base y forro, cosé el borde y dale vuelta.\n4. Unilas por el lomo y poné el cierre.',w=17.5,size=10)
footer()
# 9 BASE
newpage('Molde de la página base','Tamaño real · cortar ×7 de tela base, ×7 de forro y ×7 de guata')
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
leaf(13.5,12.0,2.4);leaf(14.5,12.0,3.0);leaf(15.5,12.0,2.4);label(14.5,15.6,'HOJAS ×3')
para(1.5,9.3,'Armado de la tapa: techo arriba centrado, ventana a la izquierda de la puerta, maceta a la derecha y las hojas saliendo de la maceta. Botón en el picaporte.',w=17.5,size=9.5)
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
para(8.0,8.6,'El libro del estante va pegado con abrojo, así se puede sacar y poner. Coser la parte suave en el estante y la parte áspera en el libro.',w=11,size=8.5)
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
# 13 BAÑO PIEZAS
newpage('Baño · piezas','Tamaño real')
tub(1.5,20.0,10.5,4.8);label(6.7,25.3,'BAÑERA ×1')
curtain(14.0,19.5,3.6,5.8);label(15.8,25.6,'CORTINA DE DUCHA ×1')
sink(1.5,14.5,6.0,3.0);label(4.5,18.1,'LAVABO ×1')
mirror(10.0,13.3,3.6,4.6);label(11.8,18.5,'ESPEJO ×1')
towel(15.5,13.5,3.2,3.8);label(17.1,17.8,'TOALLA ×1 (con rayas)')
toilet(1.5,7.0);label(3.1,12.1,'INODORO ×1')
rug(9.0,7.0,5.0,2.0);label(11.5,9.5,'ALFOMBRITA ×1')
rrect(15.0,8.5,4.0,0.5,0.15);label(17.0,9.6,'TOALLERO ×1')
footer()
# 14 COMEDOR PIEZAS
newpage('Comedor · piezas','Tamaño real')
table_top(1.5,22.0,10.4,1.3);label(6.7,24.0,'MESA (tapa) ×1')
leg(1.5,15.5,1.0,5.0);leg(4.0,15.5,1.0,5.0);label(3.2,21.0,'PATAS ×2')
chair(7.5,15.5);chair(12.0,15.5,True);label(11.0,21.0,'SILLAS ×2 (una en espejo)')
teapot(1.5,12.0);label(2.8,14.5,'TETERA ×1')
plate(6.0,12.5);plate(9.0,12.5);label(8.2,14.0,'PLATOS ×2')
pendant(13.5,12.0);label(15.3,15.0,'LÁMPARA COLGANTE ×1')
windowp(1.5,5.0,4.2,4.2);label(3.6,9.8,'VENTANA ×1')
painting(8.0,5.0,3.0,3.8);label(9.5,9.4,'CUADRO ×1')
footer()
# 15 HOBBIES + PLACARD PIEZAS
newpage('Hobbies y placard · piezas','Tamaño real')
easel_board(1.5,19.0,5.0,6.5);label(4.0,25.8,'HOBBIES · CABALLETE ×1')
canvas_p(8.0,20.0,4.0,4.4);label(10.0,24.8,'LIENZO ×1')
palette(13.5,21.0);label(15.2,23.8,'PALETA ×1')
shelf(1.5,16.0,5.5,0.9);label(4.2,17.4,'ESTANTE ×1')
bookp(8.0,15.5,1.2,2.2);bookp(9.8,15.5,1.2,2.2);bookp(11.6,15.5,1.2,2.2);label(10.2,18.2,'LIBROS ×3')
box(14.0,15.5);label(16.0,18.6,'CAJA ×1')
c.setFillColor(PLUM);c.setFont('SB',10);c.drawString(P(1.5),P(13.6),'PLACARD');c.setFillColor(black)
rrect(1.5,3.5,6.0,8.0,0.3);label(4.5,12.0,'FONDO ×1')
rrect(9.0,10.5,8.0,0.45,0.1);label(13.0,11.4,'BARRA ×1')
hanger(9.0,8.5);hanger(12.0,8.5);hanger(15.0,8.5);label(13.0,9.8,'PERCHAS ×3')
minidress(9.0,4.5);minishirt(12.5,4.5);minishort(16.0,4.5);label(13.0,8.0-0.4+0.0,'VESTIDO, REMERA, SHORT ×1')
shoe(9.0,3.2);shoe(11.3,3.2);label(10.5,4.2-0.0,'')
footer()
# 16 MAPA TAPA
frame('Mapa de armado · TAPA');x,y=FX,FY
roof(x+4.5,y+16.0,11,4.0);windowp(x+2.2,y+9.0,4.2,4.2);door(x+10.2,y+2.2,4.6,7.0)
pot(x+3.0,y+2.2,2.6,3.0);leaf(x+3.6,y+5.2,2.4);leaf(x+4.3,y+5.2,3.0);leaf(x+5.0,y+5.2,2.4)
footer()
# 17 MAPA DORMITORIO
frame('Mapa de armado · DORMITORIO')
shelf(x+12.0,y+17.5,6.0,0.9);bookp(x+13.0,y+18.4,1.6,2.2)
pocketbed(x+1.0,y+8.5,9.5,6.0);pillow(x+1.5,y+14.8,3.6,2.4)
blanket(x+2.0,y+3.0,7.0,4.5)
dresser(x+12.0,y+3.5,6.0,5.0);lamp(x+13.4,y+13.0,3.2,2.4)
footer()
# 18 MAPA LIVING
frame('Mapa de armado · LIVING')
windowp(x+7.5,y+14.5,4.2,4.2);curtain(x+5.3,y+14.0);curtain(x+12.4,y+14.0)
painting(x+14.8,y+14.8,3.0,3.8)
sofa(x+2.0,y+7.5,8.0,5.0);cushion(x+3.0,y+11.0,2.4,2.4);cushion(x+6.4,y+11.0,2.4,2.4)
rug(x+3.0,y+2.8,8.0,3.0);lamp(x+13.5,y+9.5,3.2,2.4)
footer()
# 19 MAPA BAÑO
frame('Mapa de armado · BAÑO')
mirror(x+7.7,y+14.5);sink(x+6.5,y+9.5);tub(x+1.0,y+2.8);curtain(x+1.5,y+10.0,3.6,8.0)
rrect(x+14.0,y+16.8,4.0,0.5,0.15);towel(x+14.4,y+12.7)
toilet(x+14.4,y+6.0);rug(x+13.0,y+2.5,5.0,2.0)
footer()
# 20 MAPA COMEDOR
frame('Mapa de armado · COMEDOR')
pendant(x+8.2,y+17.5);windowp(x+11.5,y+11.5,4.2,4.2);painting(x+2.0,y+11.5,3.0,3.8)
table_top(x+4.8,y+8.5);leg(x+5.5,y+3.5);leg(x+13.5,y+3.5)
chair(x+1.0,y+3.5);chair(x+15.6,y+3.5,True)
teapot(x+8.0,y+9.9);plate(x+5.6,y+9.9);plate(x+12.0,y+9.9)
footer()
# 21 MAPA HOBBIES
frame('Mapa de armado · HOBBIES')
easel_board(x+2.0,y+8.0);canvas_p(x+2.5,y+8.9)
leg(x+2.8,y+3.0,0.7,5.0);leg(x+6.0,y+3.0,0.7,5.0)
palette(x+8.5,y+3.0);box(x+13.0,y+3.0)
shelf(x+11.0,y+15.0,6.5,0.9);bookp(x+11.5,y+15.9,1.2,2.2);bookp(x+13.2,y+15.9,1.2,2.2);bookp(x+14.9,y+15.9,1.2,2.2)
rug(x+9.0,y+8.0,8.0,3.0)
footer()
# 22 MAPA PLACARD
frame('Mapa de armado · PLACARD')
rrect(x+2.0,y+3.0,16.0,16.5,0.4);rrect(x+3.0,y+16.2,14.0,0.45,0.1)
for i,hx in enumerate((3.5,7.5,11.5,15.0)): hanger(x+hx,y+14.8)
minidress(x+3.4,y+11.0);minishirt(x+7.8,y+11.0);minishort(x+11.6,y+11.2);minidress(x+14.8,y+11.0)
rrect(x+3.0,y+8.2,14.0,0.7,0.1);shoe(x+4.0,y+4.0);shoe(x+6.4,y+4.0);box(x+10.5,y+3.8)
footer()
# 23-24 PASO A PASO DEL LIBRO
bsteps=[('1. Cortá las bases','Con el molde de la pág. 9 cortá 7 telas base, 7 forros y 7 guatas. Probá el color de cada tela contra la escena que le toca.'),
('2. Pegá o cosé la escena','Seguí el mapa de armado de cada página. Empezá por las piezas del fondo (ventana, cuadro, estante) y terminá con las del frente (muebles, almohadones, ropa).'),
('3. Marcá los bordes','Con punto festón o una puntada corrida pasá un contorno a cada pieza. Si pegás, dejá secar 1 hora antes de seguir.'),
('4. Armá el sándwich','Apoyá la guata sobre la mesa, encima la tela base con la escena hacia arriba y el forro con el derecho hacia abajo. Sujetá con alfileres.')]
bsteps2=[('5. Cosé el borde','Cosé todo el contorno con 0,5 cm de costura y dejá una abertura de 6 cm. Cortá las esquinas en diagonal.'),
('6. Dale vuelta y cerrá','Dalas vuelta por la abertura, marcá las esquinas con un palito y cerrá la abertura con puntada escondida. Planchá suave.'),
('7. Uní las páginas','Poné las 7 páginas en fila (tapa, dormitorio, living, baño, comedor, hobbies, placard) y uní los lomos con una costura recta doble. Se pliegan como un acordeón.'),
('8. Cierre y muñecos','Cosé una cinta de 40 cm en el borde de la última página para cerrar el libro. Pegá el abrojo en el estante y en el libro, y sumá la muñeca y el muñeco.')]
for pg,(ttl,lst) in enumerate([('Paso a paso del libro · parte 1',bsteps),('Paso a paso del libro · parte 2',bsteps2)]):
    newpage(ttl,'Con una foto de cada etapa')
    yy=H-4.0
    for i,(t,d) in enumerate(lst):
        c.setFillColor(PLUM);c.setFont('SB',11);c.drawString(P(1.5),P(yy),t);c.setFillColor(black)
        para(1.5,yy-0.55,d,w=12.5,size=9.5,lead=0.47)
        photo_ph(14.4,yy-3.9,5.1,4.4,f'[FOTO PASO {pg*4+i+1}]');yy-=6.0
    footer()
# 25 TERMINACION
newpage('Terminación, consejos y uso','')
y=para(1.5,H-3.4,'TERMINACIÓN',font='SB',size=11,color=PLUM)-0.2
y=bullets(1.5,y,['Pegá cada pieza con pegamento para tela y reforzá con puntadas rectas o punto festón alrededor.','Dejá las puntadas de la carita para el final y probá la expresión con alfileres.','Plancha suave del revés para que las páginas queden planas.','Probá todo con una tela de prueba antes de cortar las telas buenas.'],w=17.5)
y=para(1.5,y-0.2,'SEGURIDAD',font='SB',size=11,color=PLUM)-0.2
y=bullets(1.5,y,['Botones, ojos y piezas chicas son riesgo de atragantamiento: para menores de 3 años bordá todo en vez de pegar botones.','Lavado a mano y secado a la sombra.'],w=17.5)
y=para(1.5,y-0.2,'USO COMERCIAL',font='SB',size=11,color=PLUM)-0.2
y=bullets(1.5,y,['Podés vender lo que cosés con estos moldes.','No está permitido compartir ni revender este archivo PDF.','Si publicás fotos, nombrá a [TU MARCA] como autora del patrón.'],w=17.5)
c.setFillColor(HexColor('#fff0f8'));c.rect(P(1.5),P(2.5),P(18),P(6),stroke=0,fill=1)
para(2.2,7.2,'ES UNA VERSIÓN DE PRUEBA',font='SB',size=11,color=PLUM)
para(2.2,6.5,'Falta antes de vender: coser y probar cada pieza, ajustar moldes y medidas según la prueba, sumar fotos propias de cada paso y armar los otros 3 libros (aventuras, juegos y Navidad).',w=16.5,size=9.5)
footer()
c.save();print('ok',page[0])
