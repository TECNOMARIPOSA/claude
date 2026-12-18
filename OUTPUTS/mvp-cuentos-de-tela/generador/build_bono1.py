import os,sys
os.environ['OUT']='../bonos/bono-1-libro-extra-de-playa.pdf'
os.environ['TITLE']='Bono 1 · Libro extra de playa'
os.environ['BOOK']='Bono 1'
sys.path.insert(0,'.')
from bonos_lib import *
from data_pl import *
import math as _m
PS_L=PAGE_SETUP; PS_R=PAGE_SETUP.replace('1,5 cm a la izquierda','1,5 cm a la derecha')

portada('COLECCIÓN DE CUENTOS DE TELA  ·  BONO 1','Libro extra','de playa','Sol, mar y castillo de arena · con cuento corto para imprimir','17-bono1-libro-de-playa.jpg',imgbox=(2.2,6.6,16.6,10.0))

newpage('¡Bienvenida!','Un libro más para el verano, todo el año',outline='Bienvenida')
y=H-4.0
y=text(c,1.6,y,17.8,'Este es el <b>libro extra de playa</b> de la colección: una tapa de verano, <b>cuatro páginas</b> (la bolsa de playa, la sombrilla con manta, el mar con castillo y velero, y el atardecer) y <b>7 accesorios</b> para que los muñecos vayan a la playa. Es más chico que los otros libros: dos hojas y una tarde por página.',size=12.5)-0.4
y=text(c,1.6,y,17.8,'Además trae un <b>cuento corto para imprimir</b>, con ilustraciones, que se arma como un librito para leerlo antes de jugar.',size=12.5)-0.5
c.drawImage(ImageReader(IMG+'17-bono1-libro-de-playa.jpg'),P(1.6),P(7.0),P(17.8),P(10.0),preserveAspectRatio=True) if False else None
chip(1.6,y-0.2,'LO QUE VAS A TENER AL FINAL',PINK,6.6); y-=1.0
y=bullets(c,1.6,y,17.6,['Un libro de <b>20 × 22 cm</b> con 4 páginas, que se cierra con una cinta.','<b>7 accesorios</b> de playa: bolso, sombrero, balde, pelota, toalla, traje de baño y short.','Un <b>cuento imprimible</b> de 8 páginas, que se arma como librito.','Los muñecos son los de la colección: si ya hiciste uno, usalo.'],size=11.5)-0.4
chip(1.6,y-0.2,'CÓMO USAR ESTE BONO',BLUE,5.0); y-=1.0
y=bullets(c,1.6,y,17.6,['<b>Materiales, impresión y técnicas</b> primero.','<b>Accesorios:</b> se cosen primero.','<b>Tapa y páginas:</b> piezas, moldes, mapa y paso a paso.','<b>Armado final</b> y <b>cuento imprimible</b> al final.'],size=11.5)-0.4
box_note(1.6,y,17.8,'Tiempo estimado','Accesorios: 2 horas · Tapa: 2 horas · Cada página: 2 a 3 horas · Armado final: 1 hora y media · Cuento: 30 minutos para imprimir y armar. A mano lleva el doble.')

newpage('Qué necesitás','Con retazos y lo que ya tenés en casa',outline='Materiales')
y=H-4.0
chip(1.6,y-0.2,'TELAS',PINK,2.4); y-=0.9
y=bullets(c,1.6,y,17.6,[
 '<b>Tapa y forro:</b> 50 cm de algodón celeste (afuera) y 50 cm de algodón liso (adentro).',
 '<b>Base de las 4 páginas:</b> 50 cm de lino o algodón grueso (celeste para cielo, crudo para páginas).',
 '<b>Toalla o felpa crema y blanca</b> para la arena y la espuma: 30 × 50 cm de cada una. Sirve una toalla vieja.',
 '<b>Retazos:</b> celestes, azules, vichy azul, rayas, floreados, amarillo, rojo y rosa.',
 '<b>Fieltro</b> en amarillo, naranja, verde, marrón, arena, azul marino, rosa claro y blanco.'],size=11)-0.2
chip(1.6,y-0.2,'OTROS MATERIALES',PINK,4.0); y-=0.9
y=bullets(c,1.6,y,17.6,[
 '<b>Entretela fusible doble faz:</b> 1,5 m. <b>Entretela termoadhesiva</b> para las páginas: 1 m.',
 '<b>Relleno</b> siliconado: 50 g. Hilos a tono; hilo de bordar amarillo, beige y azul oscuro.',
 '<b>Cinta</b> de raso de 1 cm: 1,5 m. <b>Cordón</b> fino: 30 cm. <b>Botones</b> chicos (4).',
 '<b>Marcador permanente</b> negro para escribir «Verano» y «Fin».'],size=11)-0.2
chip(1.6,y-0.2,'PARA EL CUENTO',BLUE,3.6); y-=0.9
y=bullets(c,1.6,y,17.6,['Hojas A4, de 80 g o más. Un abrochador o aguja con hilo para coser el librito.'],size=11)-0.3
box_note(1.6,y,17.8,'Un consejo antes de comprar','Si ya hiciste otro libro de la colección, tenés casi todo: este bono usa los mismos materiales y apenas 1 m² de retazos nuevos.',col=SOFTPINK,edge=PINK)

newpage('Cómo imprimir y usar los moldes',None,outline='Impresión',check=True)
y=H-3.2
y=numbered(c,1.6,y,14.8,[
 'Abrí el PDF y elegí <b>Imprimir</b>. En «Escala» marcá <b>«Tamaño real» o «100 %»</b>. No uses «Ajustar a página».',
 'Imprimí una sola hoja y <b>medí el cuadrado de 3 cm</b> que está arriba a la derecha. Si mide 3 cm justos, seguí.',
 'Servís en <b>A4 o Carta</b>: los moldes entran en ambos tamaños, sin tocar los bordes.',
 'Recortá cada molde por la línea negra. Los moldes <b>«con margen»</b> ya incluyen 0,5 cm para la costura (línea punteada). Los <b>«sin margen»</b> se cortan justo por la línea y se pegan.',
 'Pasá el molde a la tela con lápiz o tiza.'],size=11.5)-0.3
y=box_note(1.6,y,17.8,'Los códigos','<b>TP</b> = tapa, <b>B</b> = bolsa de playa, <b>S</b> = sombrilla, <b>M</b> = mar y castillo, <b>A</b> = atardecer, <b>X</b> = accesorios.')
y=box_note(1.6,y,17.8,'Las líneas naranjas del mapa','En los mapas, las líneas naranjas punteadas no son piezas: son un <b>bordado</b> (rayos del sol, gaviotas) que se marca en la tela con lápiz después de pegar las piezas.',col=SOFTPINK,edge=PINK)

tech_pages()
newpage('Técnicas de playa',None,outline='Técnicas de playa')
y=H-3.4
fig_label(1.6,y,'H · Arena de toalla')
yy=bullets(c,1.6,y-0.4,17.6,['Cortá la arena en toalla o felpa crema con entretela fusible por el revés, para que no suelte pelusa.','Pegala en el borde de abajo y pespuntea con una línea ondulada.','Para dar textura, bordá <b>nuditos franceses</b> beige sueltos sobre la arena.'],size=10.5)
y=yy-0.3
fig_label(1.6,y,'I · Olas y espuma')
yy=bullets(c,1.6,y-0.4,17.6,['Pegá primero el mar (celeste), después una segunda franja de azul más oscuro un poco más abajo.','La espuma es una tira de toalla blanca sobre el borde de la ola.'],size=10.5)
y=yy-0.3
fig_label(1.6,y,'J · Sombrilla de gajos')
yy=bullets(c,1.6,y-0.4,17.6,['Pegá el cuerpo de la sombrilla en rayas o celeste y, encima, los tres gajos blancos.','Terminá con un pespunte entre un gajo y otro.'],size=10.5)
y=yy-0.3
fig_label(1.6,y,'K · Castillo de arena')
yy=bullets(c,1.6,y-0.4,17.6,['Pegá el cuerpo del castillo y las dos torres. Hacé las almenas con 3 cortecitos rectos en lo alto de cada torre.','Pegá la puerta y el palito con la banderita.'],size=10.5)
y=yy-0.3
fig_label(1.6,y,'L · Gaviotas bordadas')
bullets(c,1.6,y-0.4,17.6,['Dos curvitas unidas arriba, en punto atrás chiquito y hilo azul oscuro, como una «m» suave.'],size=10.5)

newpage('Los muñecos',None,outline='Muñecos')
y=H-3.4
y=text(c,1.6,y,17.8,'Los muñecos de este libro son <b>los mismos de la colección</b>: una nena y un nene de 15 cm. Los moldes están en cualquiera de los cuatro libros (casita, aventuras, juegos o Navidad) y también en el <b>bono 4</b>, con más peinados y ropa.',size=12)-0.4
y=box_note(1.6,y,17.8,'Si todavía no los hiciste','Mirá la sección «Los muñecos» del libro que estés armando: trae los moldes, la guía de la carita y el paso a paso. Si no tenés ninguno de los libros a mano, el bono 4 los incluye.')
chip(1.6,y-0.2,'ROPA DE PLAYA PARA LOS MUÑECOS',PINK,7.6); y-=1.0
y=bullets(c,1.6,y,17.6,['<b>Traje de baño de la nena (X6):</b> cosé frente y espalda de los costados, dalo vuelta y cerrá. Se pone por arriba y se ata en la espalda con una cinta.','<b>Short de baño del nene (X7):</b> el mismo short de siempre, en tela celeste o a rayas. Podés agregar un cordoncito en la cintura.','<b>Sombrero (X2):</b> cosé copa y ala enfrentadas, dalo vuelta y pasá una cinta como cintillo.'],size=11)-0.3
box_note(1.6,y,17.8,'Ojo con el relleno','Las piezas de ropa no llevan relleno: solo la pelota (X4).',col=SOFTPINK,edge=PINK)

newpage('Los accesorios','Todo lo que se lleva a la playa',outline='Accesorios')
y=H-4.2
y=materials_table(y,ACCES)-0.4
y=box_note(1.6,y,17.8,'Cómo se usan','Los accesorios <b>no van cosidos a las páginas</b>: se guardan en el bolso de la primera página y se llevan a cualquier escena. Podés agregar un trocito de <b>abrojo</b> donde quieras que se queden.')
numbered(c,1.6,y,17.8,[
 '<b>Piezas con dos capas</b> (bolso, sombrero, balde, pelota, toalla): enfrentá los derechos, cosé por la línea punteada dejando 2 cm abiertos, hacé cortecitos en las curvas, dalas vuelta y cerrá con puntada escondida. Rellená la pelota.',
 '<b>Bolso:</b> cosé una cinta de 8 cm como asa, entre las dos capas, en el borde de arriba, antes de coser el contorno.',
 '<b>Balde:</b> cosé una tira de cinta de 10 cm de lado a lado, como asa.',
 '<b>Toalla:</b> bordá una rayita con hilo de bordar en una punta, como un adorno.'],size=10.5,gap=0.2)
pattern_pages('Accesorios',ACCES,outline='Moldes · Accesorios')

ambiente('TP','La tapa del libro','Mar, arena, sol y un cartel de «Verano»',
 'La tapa es lo primero que se ve. Se cose sobre un rectángulo de <b>algodón celeste o lino de 41 × 23 cm</b>: la mitad derecha es la tapa y la mitad izquierda la contratapa.',
 ['Hilo de bordar amarillo para los rayos del sol. Marcador permanente negro.','Cinta de raso de 1 cm: 2 tiras de 40 cm para el cierre.'],
 ['Cortá el rectángulo de la tapa (41 × 23 cm). La línea del medio, a 20,5 cm de cada lado, es el lomo.',
  'Pegá el mar (TP1) y, debajo, la arena (TP2). Pespuntea los bordes.',
  'Pegá el sol (TP3) y bordá los rayos con punto atrás (técnica I del libro de Juegos o mirá el mapa).',
  'Pegá la nube (TP4).',
  'Pegá el palo (TP7) y la sombrilla (TP6) sobre la arena.',
  'Escribí «Verano» en el cartel (TP5) con marcador y pegalo sobre la arena.',
  'Dejá la tapa a un lado: se une con el forro en el armado final.'],TAPA,mp=MAP_PL,lomo='L',
 note=('Ojo con el margen','En la tapa, las medidas del mapa se cuentan desde el borde <b>derecho</b> de la tapa, sin contar el lomo.'))
ambiente('B','Bolsa de playa','Un bolso-bolsillo con rayas para guardar los accesorios',
 'La primera página es la bolsa de playa: un <b>bolso grande con rayas y asa</b> donde se guardan los accesorios. Arriba asoman una pelota, una estrella de mar y una caracola.',
 ['Cordón o cinta de 20 cm para el cierre del bolso (opcional).',PS_L],
 ['Preparás la página (ver arriba).',
  'Pegá la arena (B7) en el borde de abajo.',
  '<b>Bolso (B1):</b> doblá 1 cm el borde de arriba y cosé. Pespuntea los costados y la base, dejando <b>arriba libre</b>.',
  'Pegá las tres franjas (B3) sobre el bolso y pespuntea.',
  'Pegá el asa (B2) arriba del bolso, y la pelota (B6), la estrella (B4) y la caracola (B5).',
  'Guardá los accesorios y probá que entren.',
  'Repasá que ningún borde esté levantado.'],BOLSA,mp=MAP_PL,lomo='L')
ambiente('S','Sombrilla y manta','Una sombrilla de gajos, una manta de cuadros y el sol',
 'Acá se toma sol: una sombrilla grande, una manta de vichy azul sobre la arena, un sol brillante y una nube. A un costado se asoma un pedacito de mar.',
 ['Hilo de bordar amarillo para los rayos del sol.',PS_R],
 ['Preparás la página (ver arriba).',
  'Pegá la arena (S6) y el pedacito de mar (S8).',
  'Pegá la manta (S7) sobre la arena.',
  'Pegá el palo (S3) y la sombrilla (S1). Encima, los tres gajos (S2).',
  'Pegá el sol (S4) y bordá los rayos.',
  'Pegá la nube (S5) y pespuntea todo.',
  'Sentá a los muñecos sobre la manta, bajo la sombrilla.'],SOMBRILLA,mp=MAP_PL,lomo='R')
ambiente('M','Mar y castillo','Olas, un castillo de arena, un velero y una estrella de mar',
 'La escena más completa: el mar con espuma, un velero con dos velas y banderita, y un castillo de arena con torres y bandera.',
 ['Hilo celeste oscuro para ondas en el mar (opcional).',PS_L],
 ['Preparás la página (ver arriba).',
  'Pegá el mar (M1) y la espuma (M2) en el borde de abajo. Después la arena (M3).',
  '<b>Castillo:</b> pegá el cuerpo (M4), las torres (M5) y la puerta (M6). Pegá el palito (M8) y la bandera (M7) (técnica K).',
  '<b>Velero:</b> pegá el casco (M9), el mástil (M12) y las velas (M10 y M11). Arriba, la banderita (M13).',
  'Pegá la nube (M14), la estrella (M15) y la caracola (M16).',
  'Pespuntea todo a 2 mm.',
  'Poné al muñeco al lado del castillo.'],MAR,mp=MAP_PL,lomo='L')
ambiente('A','Atardecer','El sol se pone detrás del mar, con una palmera y gaviotas',
 'La última página es el final del día: un sol que se esconde detrás del mar, su reflejo, una palmera y tres gaviotas bordadas. Cierra el cuento.',
 ['Hilo de bordar azul oscuro para las gaviotas.',PS_R],
 ['Preparás la página (ver arriba).',
  'Pegá la arena (A7), el sol (A1) y el mar (A2) encima, tapando la parte de abajo del sol.',
  'Pegá los tres reflejos (A3) sobre el mar, como indica el mapa.',
  'Pegá el tronco (A4) y las cinco hojas (A5) de la palmera.',
  'Pegá las nubes (A6) y el cartel «Fin» (A8).',
  'Bordá las tres gaviotas (técnica L).',
  'Pespuntea todo.'],ATARDECER,mp=MAP_PL,lomo='R')

newpage('Armado final','Se unen las dos hojas y la tapa',outline='Armado final')
y=H-4.0
y=text(c,1.6,y,17.8,'Ya tenés la tapa, las 4 páginas y los accesorios. Falta darle forma de libro. Antes de empezar, revisá que todos los apliques estén bien pegados.',size=12)-0.3
y=numbered(c,1.6,y,17.8,[
 '<b>Hojas:</b> unís las páginas de a dos: <b>hoja 1 = bolsa + sombrilla</b> y <b>hoja 2 = mar + atardecer</b>.',
 'Enfrentá los derechos (con las escenas hacia adentro). Girá el dorso como si pasaras una página, así los dos lomos quedan juntos. Alfilerá y cosé los cuatro lados a 0,5 cm, dejando 6 cm abierto en el borde de abajo (nunca del lado del lomo).',
 'Cortá las esquinas, dalas vuelta con cuidado, planchá y cerrá la abertura con puntada escondida. Pespuntea todo el borde a 2 mm.',
 '<b>Tapa:</b> cortá el forro (41 × 23 cm). Poné las cintas de cierre en el medio de los bordes derecho e izquierdo de la tapa, apuntando hacia adentro.',
 'Poné el forro sobre la tapa con los derechos enfrentados, alfilerá y cosé todo el contorno, dejando 8 cm abierto abajo. Dalo vuelta, planchá y cerrá la abertura.',
 '<b>Unir el libro:</b> poné las dos hojas una sobre otra, con el lomo de 1 cm hacia la izquierda, y centralas sobre la línea del medio de la tapa.',
 'Cosé sobre la línea del lomo, atravesando todo. Son dos hojas: usá aguja para jean (90/14) y cosé despacio, o cosé a mano con punto atrás y hilo doble.',
 'Cerrá el libro y atá las cintas con un moño. Guardá los accesorios en el bolso de la primera página: ¡listo!'],size=10.5,gap=0.17)
box_note(1.6,y-0.2,17.8,'Si te quedan dudas','Con paciencia todo se arregla: si un aplique se despega, volvé a planchar; si una costura queda mal, descosé y repetí.',col=SOFTPINK,edge=PINK)

# ---------------- cuento imprimible ----------------
newpage('El cuento: «Un día en la playa»','Se arma como librito: tres pasos y listo',outline='Cuento imprimible')
y=H-4.0
y=text(c,1.6,y,17.8,'Las cuatro hojas siguientes forman un <b>librito de 8 páginas</b> para leer antes de jugar. Tiene la historia de Lu y Tomi en la playa.',size=12)-0.4
y=numbered(c,1.6,y,17.8,[
 'Imprimí las 4 hojas siguientes en <b>A4, al 100 %</b>, en papel de 100 g o más (o cartulina liviana).',
 'Cortá cada hoja por la <b>mitad</b>, por la línea de puntos. Vas a tener 8 páginas apaisadas.',
 'Apilalas en orden (1 a 8), con la <b>portada arriba</b> y el borde izquierdo alineado.',
 'Abrochá o cosé a mano el borde izquierdo, con dos o tres puntadas largas. Podés sumar una cinta o un moño.'],size=11.5,gap=0.22)-0.3
box_note(1.6,y,17.8,'Para leer juntos','Cada página tiene un dibujo y dos o tres frases. Podés leerlo con los muñecos en la mano, moviéndolos según el cuento, o pedirle al chico que cuente la historia con sus palabras.',col=SOFTPINK,edge=PINK)

HISTORIA=[
 ('Un día en la playa','Lu y Tomi'),
 ('Era una mañana de sol. Lu y Tomi llegaron a la playa con su bolso, la sombrilla grande y una manta de cuadros.',None),
 ('Tomi quiso mojarse los pies. —¡Está fría! —dijo, y los dos se rieron muy fuerte.',None),
 ('Lu encontró una estrella de mar y una caracola. —Si te la ponés en la oreja, se escucha el mar —dijo.',None),
 ('Juntos construyeron un castillo de arena, con torres, una puerta chiquita y una banderita amarilla.',None),
 ('Una ola se acercó, pero el castillo estaba lejos del agua y no se mojó nada. —¡Ganamos! —gritó Tomi.',None),
 ('A la tarde pasó un velero azul. Lu lo saludó con la mano y el velero respondió con su banderita.',None),
 ('Cuando el sol empezó a bajar, guardaron todo en el bolso. —Mañana volvemos —dijo Lu. Y se durmieron soñando con olas. Fin.',None)]
def ilus(x0,y0,w,h,k):
    # k = número de página
    sky=['#bfe0f6','#cfe9fa','#bfe0f6','#cfe9fa','#bfe0f6','#cfe9fa','#bfe0f6','#f6d3b8'][k]
    c.setFillColor(HexColor(sky)); c.rect(P(x0),P(y0),P(w),P(h),stroke=0,fill=1)
    sea_y=y0+h*0.28; sea_h=h*0.30
    c.setFillColor(HexColor('#5aa7d6')); c.rect(P(x0),P(sea_y),P(w),P(sea_h),stroke=0,fill=1)
    c.setFillColor(HexColor('#f3e4bf')); c.rect(P(x0),P(y0),P(w),P(h*0.30),stroke=0,fill=1)
    # sol
    sx=x0+w*(0.78 if k<7 else 0.45); sy=y0+h*(0.80 if k<7 else 0.57)
    c.setFillColor(HexColor('#ffcf3a' if k<7 else '#f08a3a')); c.circle(P(sx),P(sy),P(0.9 if k<7 else 1.5),stroke=0,fill=1)
    # nube
    c.setFillColor(white)
    for dx in (0,0.7,1.4): c.circle(P(x0+w*0.15+dx),P(y0+h*0.82),P(0.55),stroke=0,fill=1)
    # elementos
    if k in(1,2,3,6): 
        # sombrilla
        c.setFillColor(HexColor('#6fa8dc')); p=c.beginPath(); p.moveTo(P(x0+w*0.28),P(y0+h*0.55)); p.curveTo(P(x0+w*0.30),P(y0+h*0.72),P(x0+w*0.50),P(y0+h*0.72),P(x0+w*0.52),P(y0+h*0.55)); p.close(); c.drawPath(p,stroke=0,fill=1)
        c.setStrokeColor(HexColor('#8b5a2b')); c.setLineWidth(2); c.line(P(x0+w*0.40),P(y0+h*0.55),P(x0+w*0.40),P(y0+h*0.18))
    if k in(1,2,3,4,5,6):
        # muñecos
        for xx,col in ((0.56,'#f3dcc2'),(0.70,'#f3dcc2')):
            c.setFillColor(HexColor(col)); c.circle(P(x0+w*xx),P(y0+h*0.33),P(0.45),stroke=0,fill=1)
            c.setFillColor(HexColor('#6fa8dc' if xx<0.6 else '#e07a7a')); c.roundRect(P(x0+w*xx-0.45),P(y0+h*0.18),P(0.9),P(0.95),P(0.2),stroke=0,fill=1)
    if k==4 or k==5:
        c.setFillColor(HexColor('#e2c48a'));
        c.rect(P(x0+w*0.18),P(y0+h*0.18),P(2.4),P(1.6),stroke=0,fill=1); c.rect(P(x0+w*0.18),P(y0+h*0.18+1.6),P(0.6),P(0.5),stroke=0,fill=1); c.rect(P(x0+w*0.18+1.8),P(y0+h*0.18+1.6),P(0.6),P(0.5),stroke=0,fill=1)
        c.setFillColor(HexColor('#ffcf3a')); c.rect(P(x0+w*0.18+1.2),P(y0+h*0.18+1.6),P(0.12),P(1.0),stroke=0,fill=1)
    if k==6:
        c.setFillColor(HexColor('#1f3a6b')); c.rect(P(x0+w*0.62),P(sea_y+sea_h*0.35),P(2.0),P(0.5),stroke=0,fill=1)
        c.setFillColor(white); p=c.beginPath(); p.moveTo(P(x0+w*0.62+1.0),P(sea_y+sea_h*0.35+0.5)); p.lineTo(P(x0+w*0.62+1.0),P(sea_y+sea_h*0.35+2.0)); p.lineTo(P(x0+w*0.62+1.9),P(sea_y+sea_h*0.35+0.5)); p.close(); c.drawPath(p,stroke=0,fill=1)
    if k==7:
        c.setStrokeColor(HexColor('#4d6fa3')); c.setLineWidth(1.2)
        for gx in (0.2,0.35,0.55):
            p=c.beginPath(); p.moveTo(P(x0+w*gx),P(y0+h*0.80)); p.curveTo(P(x0+w*gx+0.3),P(y0+h*0.84),P(x0+w*gx+0.6),P(y0+h*0.84),P(x0+w*gx+0.9),P(y0+h*0.80)); c.drawPath(p,stroke=1,fill=0)
def panel(y0,k):
    c.setStrokeColor(GREY); c.setLineWidth(.6); c.setDash(3,2); c.rect(P(0.6),P(y0),P(W-1.2),P(14.45),stroke=1,fill=0); c.setDash()
    if k==0:
        c.setFillColor(HexColor('#cfe9fa')); c.rect(P(0.6),P(y0),P(W-1.2),P(14.45),stroke=0,fill=1)
        ilus(0.6,y0+0.0,W-1.2,8.0,1)
        c.setFillColor(BLUE); c.setFont('H',34); c.drawCentredString(P(W/2),P(y0+11.8),'Un día en la playa')
        c.setFillColor(PINK); c.setFont('TB',15); c.drawCentredString(P(W/2),P(y0+10.3),'Lu y Tomi')
        c.setFillColor(GREY); c.setFont('T',10); c.drawCentredString(P(W/2),P(y0+9.0),'Mundo Pequeños')
    else:
        ilus(0.6,y0+4.6,W-1.2,9.85-0.0,k)
        c.setFillColor(CREAM); c.rect(P(0.6),P(y0),P(W-1.2),P(4.6),stroke=0,fill=1)
        text(c,2.0,y0+3.9,W-4.0,HISTORIA[k][0],size=15,lead=20)
        c.setFont('T',8.5); c.setFillColor(GREY); c.drawRightString(P(W-1.4),P(y0+0.5),str(k+1))
for s in range(4):
    newpage(None,None,outline=None)
    panel(14.85,s*2); panel(0.0,s*2+1)
    c.setStrokeColor(PINK); c.setLineWidth(.8); c.setDash(1,3); c.line(P(0),P(14.85),P(W),P(14.85)); c.setDash()
cierre()
print('pages',pg[0])
