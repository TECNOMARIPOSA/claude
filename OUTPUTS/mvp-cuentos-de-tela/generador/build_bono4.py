import os,sys
os.environ['OUT']='../bonos/bono-4-munecas-personalizadas.pdf'
os.environ['TITLE']='Bono 4 · Muñecas personalizadas'
os.environ['BOOK']='Bono 4'
sys.path.insert(0,'.')
from bonos_lib import *
from data_pe import *
import math as _m

portada('COLECCIÓN DE CUENTOS DE TELA  ·  BONO 4','Muñecas','personalizadas','Pelo, piel, ropa y detalles para que sean como vos querés','20-bono4-munecas-personalizadas.jpg',imgbox=(2.2,6.6,16.6,9.6))

newpage('¡Bienvenida!','Cada muñeco puede ser único',outline='Bienvenida')
y=H-4.0
y=text(c,1.6,y,17.8,'Los muñecos de la colección usan <b>el mismo cuerpo</b> de 15 cm. Lo que los hace distintos es el pelo, el color de piel, la carita y la ropa. Este bono te da <b>moldes y trucos</b> para que cada muñeco se parezca a quien vos quieras: tu hija, tu nieto, un amigo o un personaje.',size=12.5)-0.4
chip(1.6,y-0.2,'LO QUE VAS A ENCONTRAR',PINK,6.2); y-=1.0
y=bullets(c,1.6,y,17.6,['<b>6 tonos de piel</b> y cómo elegir telas e hilos para la cara.','<b>6 peinados</b>: coletas, rodete, trenza larga, rulos, pelo corto y flequillo con moño.','<b>10 prendas nuevas con molde:</b> overol, remera rayada, cardigan, vestido de flores, piloto con capucha, botas de lluvia, paraguas y pijama.','<b>Ideas para personalizar:</b> iniciales, lentes, gorros, pañuelos y accesorios.','<b>6 looks completos</b> para combinar.'],size=11.5)-0.4
chip(1.6,y-0.2,'CÓMO USAR ESTE BONO',BLUE,5.0); y-=1.0
y=bullets(c,1.6,y,17.6,['Los moldes del <b>cuerpo, los brazos, el pelo y la ropa básica</b> están en cada libro de la colección. Este bono suma <b>variantes</b>: cuerpo, brazos y vestido siguen siendo los mismos.','Elegí un look, mirá los moldes y las notas de cada prenda, y cosé. Con lo que ya sabés de los libros alcanza.'],size=11.5)-0.4
box_note(1.6,y,17.8,'Tiempo estimado','Pelo: 30 a 60 minutos · Cada prenda: 45 a 90 minutos · Un look completo: una tarde.',col=SOFTPINK,edge=PINK)

newpage('Qué necesitás','Con lo que ya tenés del libro, casi alcanza',outline='Materiales')
y=H-4.0
chip(1.6,y-0.2,'PARA EL CUERPO Y LA CARA',PINK,5.6); y-=0.9
y=bullets(c,1.6,y,17.6,['<b>Lino o algodón</b> del tono de piel elegido: 25 × 40 cm por muñeco.','<b>Hilo de bordar</b> negro, marrón, azul y verde (para ojos) y rosa o coral (para mejillas).','<b>Lápiz de color</b> o rubor para tela (opcional, para las mejillas).'],size=11)-0.2
chip(1.6,y-0.2,'PARA EL PELO',PINK,3.4); y-=0.9
y=bullets(c,1.6,y,17.6,['<b>Fieltro</b> del color del pelo para las bases: 15 × 20 cm.','<b>Lana o hilo grueso</b> de 100 g para rulos y trenzas. Sirve lana vieja deshilachada.','Cinta fina o elástico para atar: 30 cm.'],size=11)-0.2
chip(1.6,y-0.2,'PARA LA ROPA',PINK,3.4); y-=0.9
y=bullets(c,1.6,y,17.6,['Retazos de algodón, vichy, jean y rayas. Fieltro amarillo para las botas.','<b>Botones</b> de 6 mm (diez) o botones a presión chicos.','Cinta o elástico para cinturas y tirantes.','Abrojo (velcro) fino para cerrar las espaldas.'],size=11)-0.3
box_note(1.6,y,17.8,'Tip: el elástico de la cintura','Para pantalones y shorts, un elástico fino de 3 mm de ancho y 12 cm de largo alcanza. Pasalo por un dobladillo de 1 cm.')

newpage('Cómo imprimir y usar los moldes',None,outline='Impresión',check=True)
y=H-3.2
y=numbered(c,1.6,y,14.8,['Abrí el PDF y elegí <b>Imprimir</b>. En «Escala» marcá <b>«Tamaño real» o «100 %»</b>. No uses «Ajustar a página».','Imprimí una sola hoja y <b>medí el cuadrado de 3 cm</b> que está arriba a la derecha. Si mide 3 cm justos, seguí.','Servís en <b>A4 o Carta</b>.','Recortá cada molde por la línea negra. Los moldes <b>«con margen»</b> ya incluyen 0,5 cm para la costura (línea punteada).','Pasá el molde a la tela con lápiz o tiza.'],size=11.5)-0.3
y=box_note(1.6,y,17.8,'Los códigos','<b>H</b> = pelo, <b>R</b> = ropa. Cada código aparece en la lista de piezas y en los pasos.')
y=box_note(1.6,y,17.8,'Si todavía no hiciste los muñecos','Los moldes del cuerpo (M1), brazos (M2) y carita están en cada libro de la colección. Hacé primero un muñeco base y usá este bono para vestirlo y peinarlo.',col=SOFTPINK,edge=PINK)

tech_pages()

# ---------- piel y carita ----------
newpage('Tonos de piel y caritas',None,outline='Piel y caritas')
y=H-3.4
y=text(c,1.6,y,17.8,'Elegí el tono de piel según a quién representa tu muñeco. Los colores de abajo son <b>aproximados</b> (en pantalla o en impresora varían): usalos como guía para buscar telas.',size=11.5)-0.4
tonos=[('Crema','#f5e0c8','Lino natural claro o algodón crudo'),('Durazno','#f1cfb2','Algodón color piel claro'),('Dorado','#e2b98f','Lino o algodón color arena oscura'),('Canela','#c28a5e','Algodón o gabardina color canela'),('Café','#8d5a3c','Lino o algodón marrón medio'),('Chocolate','#5a3a2a','Algodón o corderoy marrón oscuro')]
for i,(n,h,t) in enumerate(tonos):
    x=1.6+(i%3)*6.1; yy=y-(i//3)*3.3
    c.setFillColor(HexColor(h)); c.setStrokeColor(GREY); c.setLineWidth(.7); c.roundRect(P(x),P(yy-1.8),P(5.8),P(1.8),P(0.3),stroke=1,fill=1)
    c.setFillColor(INK); c.setFont('TB',9.5); c.drawString(P(x+.2),P(yy-2.3),n)
    text(c,x+.2,yy-2.45,5.4,t,size=8.5,color=GREY)
y=y-7.0
chip(1.6,y-0.2,'OJOS, CEJAS Y MEJILLAS',PINK,5.6); y-=1.0
y=bullets(c,1.6,y,17.6,['<b>Ojos negros o marrones:</b> nudos franceses con hilo de bordar de 2 hebras.','<b>Ojos azules o verdes:</b> un nudo francés grande de ese color y, encima, uno más chico negro.','<b>Ojos cerrados o felices:</b> una curva chiquita en punto atrás.','<b>Cejas:</b> dos rayitas de punto atrás, del color del pelo.','<b>Mejillas:</b> un círculo de 8 mm con lápiz de color o rubor suave, o dos puntitos rosados bordados.','<b>Pecas:</b> 5 puntitos marrones sobre la nariz, bordados con punto atrás chiquito.'],size=11)-0.3
box_note(1.6,y,17.8,'Antes de bordar','Dibujá la cara con lápiz de tela sobre el cuerpo cortado. Mirá que los ojos queden en la mitad de la cabeza. Si no te convence, borrá y volvé a dibujar. Se borra fácil con un trapito húmedo.')

# ---------- peinados ----------
newpage('6 peinados',None,outline='Peinados')
def cabeza(cx,cy,r=1.5,skin='#f1cfb2'):
    c.setFillColor(HexColor(skin)); c.setStrokeColor(INK); c.setLineWidth(.8); c.circle(P(cx),P(cy),P(r),stroke=1,fill=1)
    c.setFillColor(INK); c.circle(P(cx-0.5),P(cy),P(0.09),stroke=0,fill=1); c.circle(P(cx+0.5),P(cy),P(0.09),stroke=0,fill=1)
    c.setStrokeColor(INK); c.setLineWidth(.8); p=c.beginPath(); p.moveTo(P(cx-0.4),P(cy-0.55)); p.curveTo(P(cx-0.15),P(cy-0.8),P(cx+0.15),P(cy-0.8),P(cx+0.4),P(cy-0.55)); c.drawPath(p,stroke=1,fill=0)
def pelo_base(cx,cy,r=1.5,col='#7a4a28'):
    c.setFillColor(HexColor(col)); c.setStrokeColor(INK); c.setLineWidth(.8)
    p=c.beginPath(); p.moveTo(P(cx-r),P(cy+0.1)); p.curveTo(P(cx-r),P(cy+r*1.55),P(cx+r),P(cy+r*1.55),P(cx+r),P(cy+0.1)); p.lineTo(P(cx+r-0.1),P(cy+0.55)); p.curveTo(P(cx+0.5),P(cy+1.1),P(cx-0.5),P(cy+1.1),P(cx-r+0.1),P(cy+0.55)); p.close(); c.drawPath(p,stroke=1,fill=1)
def estilo(k,cx,cy):
    col={'coletas':'#7a4a28','rodete':'#d9bf85','trenza':'#b5651d','rulos':'#4a2a1a','corto':'#2d1b12','flequillo':'#7a4a28'}[k]
    if k=='coletas':
        for s in (-1,1): c.setFillColor(HexColor(col)); c.setStrokeColor(INK); c.ellipse(P(cx+s*1.9-0.45),P(cy-0.9),P(cx+s*1.9+0.45),P(cy+0.5),stroke=1,fill=1)
    if k=='rodete': c.setFillColor(HexColor(col)); c.setStrokeColor(INK); c.circle(P(cx),P(cy+2.0),P(0.6),stroke=1,fill=1)
    if k=='trenza':
        for i in range(5):
            c.setFillColor(HexColor(col)); c.setStrokeColor(INK); c.ellipse(P(cx+1.7-0.25+(0.15 if i%2 else -0.15)),P(cy+0.3-i*0.55),P(cx+1.7+0.25+(0.15 if i%2 else -0.15)),P(cy+0.6-i*0.55-0.05),stroke=1,fill=1)
    if k=='rulos':
        c.setFillColor(HexColor(col)); c.setStrokeColor(INK)
        for a in range(-80,81,30):
            x=cx+1.6*_m.sin(_m.radians(a)); y=cy+0.2+1.4*_m.cos(_m.radians(a)); c.circle(P(x),P(y),P(0.38),stroke=1,fill=1)
    pelo_base(cx,cy,col=col) if k!='rulos' else None
    cabeza(cx,cy,skin='#c28a5e' if k=='rulos' else ('#f1cfb2' if k!='corto' else '#8d5a3c'))
    if k in('flequillo',): 
        c.setFillColor(HexColor(col)); c.setStrokeColor(INK); c.rect(P(cx-1.35),P(cy+0.55),P(2.7),P(0.55),stroke=1,fill=1); 
        c.setFillColor(HexColor('#e07a9a')); c.rect(P(cx+0.9),P(cy+1.15),P(0.9),P(0.4),stroke=0,fill=1)
    if k=='corto': 
        c.setFillColor(HexColor(col)); c.setStrokeColor(INK); c.rect(P(cx-1.3),P(cy+0.7),P(2.6),P(0.5),stroke=1,fill=1)
estilos=[('coletas','1 · Coletas','Ya vienen en los libros. Con la base del pelo (M3) y dos coletas (M4) atadas con cinta.'),
 ('rodete','2 · Rodete','Base del pelo (H4) y un rodete redondo (H3) cosido arriba. Relleno suave. Atalo con un elástico fino.'),
 ('trenza','3 · Trenza larga','Pelo largo (H1) atrás. Cortá 3 hebras de lana de 30 cm, trenzalas y cosé la trenza al costado. Pegá un moño (H5) al final.'),
 ('rulos','4 · Rulos','Base corta (H4) y lana en rulitos: enrollá lana en un palito de brochette y cosela en tandas de 2 cm sobre la cabeza.'),
 ('corto','5 · Pelo corto','Base corta (H4) con un mechón (tupé): cosé 3 hebras de lana de 2 cm sobre la frente. Para nene o nena.'),
 ('flequillo','6 · Flequillo con moño','Pelo largo (H1) y flequillo (H2) pegado sobre la frente. Sumá un moño (H5) al costado.')]
y=H-3.8
for i,(k,t,d) in enumerate(estilos):
    x=1.6+(i%2)*9.2; yy=y-(i//2)*7.6
    c.setFillColor(HexColor('#fffdf8')); c.setStrokeColor(GREY); c.setLineWidth(.6); c.roundRect(P(x),P(yy-7.0),P(8.6),P(7.0),P(0.3),stroke=1,fill=1)
    estilo(k,x+4.3,yy-2.6)
    c.setFillColor(BLUE); c.setFont('TB',10.5); c.drawString(P(x+.4),P(yy-5.0),t)
    text(c,x+.4,yy-5.3,7.8,d,size=8.8,color=INK)

# ---------- ropa ----------
newpage('Ropa nueva',None,outline='Ropa nueva')
y=H-3.4
y=text(c,1.6,y,17.8,'Diez prendas nuevas para vestir a los muñecos. Todas se cosen derecho con derecho, se dan vuelta y se cierran con puntada escondida, salvo que digan otra cosa.',size=11.5)-0.3
y=materials_table(y,ROPA)-0.3
y=box_note(1.6,y,17.8,'Moldes de los libros','El <b>vestido de flores (R4)</b> usa el mismo molde del vestido de la colección: solo cambia la tela. La <b>remera rayada (R2)</b> y la <b>camisa de pijama (R9)</b> usan el molde de la remera de los muñecos.')
newpage('Ropa nueva · paso a paso',None,outline=None)
numbered(c,1.6,H-3.6,17.8,[
 '<b>Overol (R1):</b> cosé frente y espalda de los costados y las entrepiernas. Dalo vuelta. Cosé botones chiquitos en los tirantes. El muñeco se lo pone con una remera abajo.',
 '<b>Remera rayada (R2):</b> cosé hombros y laterales. Dalas vuelta y dobladillá el cuello y las mangas. Combiná con el overol o el short.',
 '<b>Cardigan (R3):</b> cortá el frente por el medio y dobladillá el borde. Cosé botones o abrojo. Quedan 2 delanteros y 1 espalda.',
 '<b>Vestido de flores (R4):</b> igual que el vestido de los libros. Con cuello blanco queda de nena clásica.',
 '<b>Piloto (R5 y R6):</b> cosé frente y espalda de los costados, dalo vuelta. Cosé la capucha (derecho con derecho, forro de vichy) y unila al cuello. Dos botones a presión o abrojo cierran adelante.',
 '<b>Botas (R7):</b> cosé frente y dorso de a pares, dalas vuelta y rellená apenas. Pegá dos lunares de fieltro blanco como adorno.',
 '<b>Paraguas (R8):</b> cosé frente y dorso. Para el mango, enrollá un cordón o un palito cubierto con cinta marrón.',
 '<b>Pijama (R9 y R10):</b> la camisa se cose como la remera, con botones adelante. El pantalón se cose por los costados y la entrepierna; elástico de 12 cm en la cintura.'],size=10.8,gap=0.22)
pattern_pages('Pelo y ropa',PELO+ROPA,outline='Moldes · Pelo y ropa')

# ---------- personalizar ----------
newpage('Personalizá con detalles',None,outline='Detalles')
y=H-3.4
chip(1.6,y-0.2,'IDEAS PARA QUE SEA ÚNICO',PINK,5.6); y-=1.0
y=bullets(c,1.6,y,17.6,[
 '<b>Nombre o iniciales:</b> bordá la inicial en el pecho o el nombre en el bolsillo, con hilo de bordar y punto atrás.',
 '<b>Lentes:</b> dos aritos de alambre fino forrados con hilo, cosidos sobre los ojos con un puntito.',
 '<b>Gorros, boinas y pañuelos:</b> una tira de tela de 6 × 14 cm, atada o cosida, sirve de pañuelo. Un círculo con elástico hace de gorro de lana.',
 '<b>Una mochila o bolsito:</b> un rectángulo de 4 × 5 cm con una cinta de asa.',
 '<b>Detalles de personalidad:</b> un lunar, hoyuelos con dos puntitos, un parche en la rodilla, una curita en un codo.',
 '<b>Calzado:</b> zapatillas de fieltro con cordones de hilo en lugar de botas.'],size=11)-0.3
chip(1.6,y-0.2,'PARA PARECERSE A ALGUIEN REAL',BLUE,7.0); y-=1.0
y=numbered(c,1.6,y,17.6,['Mirá una foto y anotá: color de pelo, largo, rulos o lacio, color de piel, color de ojos.','Elegí el tono de piel, el peinado y el color de lana más parecidos.','Sumá <b>dos detalles</b> propios: un lunar, anteojos, una prenda favorita.','Dejá la carita simple: con pocos trazos se parece más que con muchos.'],size=11,gap=0.2)-0.3
box_note(1.6,y,17.8,'Menos es más','Los muñecos funcionan mejor cuando el parecido está en <b>unos pocos rasgos claros</b> y el resto es simple. Con peinado, ropa y un detalle ya alcanza.',col=SOFTPINK,edge=PINK)

newpage('6 looks para combinar',None,outline='Looks')
y=H-3.4
y=H-3.6
rows=[('Look','Pelo','Ropa','Detalle'),
 ('Día de campo','Rodete (H3)','Overol (R1) + remera rayada (R2)','Pañuelo al cuello'),
 ('Lluvia','Flequillo + moño (H2, H5)','Piloto (R5/R6) + botas (R7)','Paraguas (R8)'),
 ('Plaza','Coletas (M3/M4)','Vestido de flores (R4)','Zapatillas de fieltro'),
 ('Domingo en casa','Pelo corto (H4)','Cardigan (R3) + short (M9)','Lentes de alambre'),
 ('Siesta','Trenza larga (H1)','Pijama (R9/R10)','Moño en la trenza'),
 ('Invierno','Rulos (H4 + lana)','Cardigan + remera + gorro de lana','Mochila chica')]
yy=y
for i,fila in enumerate(rows):
    h=1.2
    c.setFillColor(BLUE if i==0 else (HexColor('#f2ead9') if i%2 else CREAM)); c.rect(P(1.4),P(yy-h),P(18.2),P(h),stroke=0,fill=1)
    for xx,w,t in zip((1.7,5.6,10.2,15.0),(3.6,4.4,4.6,4.4),fila):
        p=Paragraph(t,style(9.6,font='TB' if i==0 else 'T',color=white if i==0 else INK)); _,hp=p.wrapOn(c,P(w),P(10)); p.drawOn(c,P(xx),P(yy-h/2)-hp/2)
    yy-=h
y=yy-0.5
box_note(1.6,y,17.8,'Armá tu propio look','Combiná pelo, ropa y detalle como quieras: todas las prendas se llevan con todos los peinados. Si hacés varios looks, guardalos en una bolsita con el muñeco.')
y-=3.0
chip(1.6,y-0.2,'CUIDADO CON',PINK,3.4); y-=1.0
bullets(c,1.6,y,17.6,['Botones, lentes de alambre y piezas chicas: <b>no son aptos para menores de 3 años</b>. Para esa edad, bordá todo y usá abrojo.','Probá cada prenda antes de coser el último lado: el muñeco tiene que entrar con comodidad.','Los rulos y las trenzas de lana se cosen bien firmes para que no se suelten.'],size=11)
cierre()
print('pages',pg[0])
