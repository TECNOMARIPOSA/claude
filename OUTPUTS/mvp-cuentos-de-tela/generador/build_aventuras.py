import sys,os
os.environ['OUT']='../aventuras-en-tela-patron.pdf'
os.environ['TITLE']='Aventuras de Tela · Patrón paso a paso'
os.environ['BOOK']='Aventuras'
sys.path.insert(0,'.')
from common import *
from data_av import *

PS_L=PAGE_SETUP; PS_R=PAGE_SETUP.replace('1,5 cm a la izquierda','1,5 cm a la derecha')
ALLP=DOLL+TAPA+MOCHILA+COLINAS+CARPA+PLAYA+ARBOL+HAMACA+COLUMPIO+PICNIC+ACCES

# ------------------------------------------------------------ portada
newpage(outline='Portada')
c.setFillColor(BLUE); c.rect(0,P(H-7.6),P(W),P(7.6),stroke=0,fill=1)
c.setFillColor(HexColor('#f6dfe5')); c.setFont('TB',11); c.drawCentredString(P(W/2),P(H-1.8),'COLECCIÓN DE CUENTOS DE TELA  ·  LIBRO 2')
c.setFillColor(white); c.setFont('H',38); c.drawCentredString(P(W/2),P(H-4.0),'Libro de Aventuras')
c.drawCentredString(P(W/2),P(H-5.6),'de Tela')
c.setFont('T',13.5); c.drawCentredString(P(W/2),P(H-6.8),'Carpa, playa, hamaca y columpio · con muñeca nena y muñeco nene')
c.drawImage(ImageReader(IMG+'07-aventuras-libro-abierto.jpg'),P(2.2),P(6.4),P(16.6),P(11.0),preserveAspectRatio=True)
c.setFillColor(INK); c.setFont('H',15); c.drawCentredString(P(W/2),P(4.8),'Patrón paso a paso con moldes a tamaño real')
c.setFillColor(GREY); c.setFont('T',11); c.drawCentredString(P(W/2),P(4.0),'Se cose a máquina, a mano o se pega · Para imprimir en A4 o Carta')
c.setFillColor(PINK); c.setFont('TB',13); c.drawCentredString(P(W/2),P(2.7),'Mundo Pequeños')
footer()

# ------------------------------------------------------------ bienvenida
newpage('¡Bienvenida!','Qué vas a hacer y cómo recorrer este libro',outline='Bienvenida')
y=H-4.0
y=text(c,1.6,y,17.8,'Con este patrón vas a coser un <b>libro de aventuras al aire libre</b>: una tapa con carpa y banderines, <b>7 escenas</b> para jugar (colinas soleadas, carpa, playa, casa del árbol, hamaca, columpio y picnic), una <b>mochila</b> para guardar los accesorios y <b>dos muñecos</b> que salen de excursión.',size=12.5)-0.4
y=text(c,1.6,y,17.8,'Es un libro para chicos que aman el aire libre. Cada pieza tiene su molde, cada escena su mapa y cada paso está explicado con palabras simples. Un ambiente por tarde es un buen ritmo.',size=12.5)-0.5
c.drawImage(ImageReader(IMG+'08-aventuras-exterior-hamaca-columpio.jpg'),P(11.3),P(11.0),P(8.4),P(8.4),preserveAspectRatio=True)
c.drawImage(ImageReader(IMG+'09-aventuras-interior-barco-casa-arbol.jpg'),P(11.3),P(2.4),P(8.4),P(8.4),preserveAspectRatio=True)
y0=y
chip(1.6,y0-0.5,'LO QUE VAS A TENER AL FINAL',PINK,6.6); y=y0-1.2
y=bullets(c,1.6,y,9.2,['Un libro de <b>20 × 22 cm</b> que se cierra con una cinta.','Tapa con carpa, árbol y banderines.','<b>7 escenas</b> y una <b>mochila</b> de aventuras.','Mapa del tesoro, libro de cuentos, bolsos, almohadón y manta enrollable.','Una <b>muñeca nena</b> y un <b>muñeco nene</b> de 15 cm.'],size=11.5)-0.3
chip(1.6,y-0.2,'CÓMO USAR ESTE LIBRO',BLUE,4.8); y-=1.0
y=bullets(c,1.6,y,9.2,['<b>Materiales, impresión y técnicas</b> primero.','<b>Muñecos y accesorios:</b> se cosen primero, para probarlos en cada escena.','<b>Tapa y escenas:</b> lista de piezas, moldes, mapa y paso a paso.','<b>Armado final:</b> unir todo y cerrar el libro.'],size=11.5)-0.3
box_note(1.6,y,9.2,'Tiempo estimado','Muñecos: 3 a 4 horas · Accesorios: 2 horas · Tapa: 2 horas · Cada escena: 2 a 3 horas · Armado final: 2 horas. A mano lleva el doble, pero queda igual de lindo.')

# ------------------------------------------------------------ materiales
newpage('Qué necesitás','Todo se consigue en una mercería o sale de tus retazos',outline='Materiales')
y=H-4.0
chip(1.6,y-0.2,'TELAS',PINK,2.4); y-=0.9
y=bullets(c,1.6,y,17.6,[
 '<b>Tapa y forro:</b> 50 cm de lino o algodón grueso (afuera) y 50 cm de algodón liso (adentro).',
 '<b>Base de las 8 páginas:</b> 70 cm de lino o algodón grueso crudo (podés mezclar colores).',
 '<b>Piel de los muñecos:</b> 25 × 40 cm de lino o algodón color piel.',
 '<b>Retazos para las escenas:</b> algodones estampados (florcitas, lunares, vichy, rayas), jean, corderoy, felpa o toalla verde, blonda o voile claro. Con unos 2 m² en total alcanza; sirve la ropa vieja.',
 '<b>Fieltro</b> en verde (2 planchas), marrón, amarillo, celeste, blanco y rojo.'],size=11)-0.2
chip(1.6,y-0.2,'OTROS MATERIALES',PINK,4.0); y-=0.9
y=bullets(c,1.6,y,17.6,[
 '<b>Entretela fusible doble faz:</b> 2 m. <b>Entretela termoadhesiva</b> para las páginas: 1,5 m.',
 '<b>Relleno</b> siliconado: 100 g. Hilos a tono, hilo de bordar amarillo, verde, marrón y negro.',
 '<b>Cordón</b> o soga fina: 1,5 m (cuerdas del columpio, escalera y banderines). <b>Cinta</b> de raso de 1 cm: 1,5 m.',
 '<b>Botones</b> (6 chicos y 1 mediano), abrojo (velcro) de 30 cm, cola vinílica o cola para tela.'],size=11)-0.2
chip(1.6,y-0.2,'HERRAMIENTAS',PINK,3.3); y-=0.9
y=bullets(c,1.6,y,17.6,['Tijera para tela y tijera chica, alfileres o broches, agujas, regla, lápiz o tiza para tela.','Plancha, palito de brochette y aguja gruesa para el cordón.','<b>Máquina de coser</b>: ayuda, pero no es obligatoria. Todo se puede coser a mano con punto atrás.'],size=11)-0.3
box_note(1.6,y,17.8,'Un consejo antes de comprar','Si recién empezás, comprá primero lo básico (tela de base, entretela, fieltro y relleno) y usá retazos para el resto. Cada escena puede tener las telas que tengas en casa.',col=SOFTPINK,edge=PINK)

# ------------------------------------------------------------ impresión
newpage('Cómo imprimir y usar los moldes',None,outline='Impresión',check=True)
y=H-3.2
y=numbered(c,1.6,y,14.8,[
 'Abrí el PDF y elegí <b>Imprimir</b>. En «Escala» marcá <b>«Tamaño real» o «100 %»</b>. No uses «Ajustar a página».',
 'Imprimí una sola hoja y <b>medí el cuadrado de 3 cm</b> que está arriba a la derecha. Si mide 3 cm justos, seguí.',
 'Servís en <b>A4 o Carta</b>: los moldes entran en ambos tamaños, sin tocar los bordes.',
 'Recortá cada molde por la línea negra. Los moldes <b>«con margen»</b> ya incluyen 0,5 cm para la costura (línea punteada). Los <b>«sin margen»</b> se cortan justo por la línea y se pegan.',
 'Pasá el molde a la tela con lápiz o tiza.'],size=11.5)-0.3
y=box_note(1.6,y,17.8,'Los códigos','<b>M</b> = muñecos, <b>TA</b> = tapa, <b>Q</b> = mochila, <b>S</b> = colinas soleadas, <b>K</b> = carpa, <b>Y</b> = playa, <b>A</b> = casa del árbol, <b>J</b> = hamaca, <b>G</b> = columpio, <b>N</b> = picnic, <b>X</b> = accesorios. El mismo código aparece en la lista de piezas, en el mapa y en el paso a paso.')
y=box_note(1.6,y,17.8,'Las líneas naranjas del mapa','En los mapas, las líneas naranjas punteadas no son piezas: son el recorrido de un <b>bordado</b> (rayos del sol), de un <b>cordón</b> (cuerdas del columpio y de la escalera) o de una <b>costura</b>. Se marcan en la tela con lápiz después de pegar las piezas.',col=SOFTPINK,edge=PINK)

def fig_label(x,y,t):
    c.setFont('TB',9); c.setFillColor(BLUE); c.drawString(P(x),P(y),t)
tech_pages()
# técnicas extra de aventuras
newpage('Técnicas de aventura',None,outline='Técnicas de aventura')
y=H-3.4
fig_label(1.6,y,'H · Cuerdas y trenzas (columpio, escalera, hamaca)')
c.setFillColor(HexColor('#fffdf8')); c.setStrokeColor(GREY); c.rect(P(14.2),P(y-3.6),P(5.4),P(3.6),stroke=1,fill=1)
c.setStrokeColor(HexColor('#b58a54')); c.setLineWidth(2.2)
for i in range(9):
    xx=14.9+i*0.48; c.line(P(xx),P(y-0.6),P(xx+0.45),P(y-1.1)); c.line(P(xx+0.45),P(y-1.1),P(xx+0.9),P(y-0.6))
yy=numbered(c,1.6,y-0.4,12.2,['Para cada cuerda, cortá <b>3 hebras de lana o hilo grueso</b> del doble del largo que necesitás, y atalas por un extremo.','Trenzá apretado, pasando la hebra de la derecha por encima de la del medio, y después la de la izquierda.','Atá el final con un nudo y cortá a ras. Si no querés trenzar, usá directamente un cordón de algodón de 4 mm.'],size=10.5,gap=0.16)
y=min(yy,y-3.8)-0.3
fig_label(1.6,y,'I · Rayos de sol bordados')
c.setFillColor(HexColor('#fffdf8')); c.setStrokeColor(GREY); c.rect(P(14.2),P(y-3.4),P(5.4),P(3.4),stroke=1,fill=1)
c.setStrokeColor(HexColor('#e0a82e')); c.setLineWidth(2)
import math as _m
for a in range(10,171,20):
    t=_m.radians(a); c.line(P(16.9+1.0*_m.cos(t)),P(y-3.0+1.0*_m.sin(t)),P(16.9+2.2*_m.cos(t)),P(y-3.0+2.2*_m.sin(t)))
c.setFillColor(HexColor('#f7d34a')); c.circle(P(16.9),P(y-3.0),P(0.9),stroke=0,fill=1)
yy=numbered(c,1.6,y-0.4,12.2,['Con el sol ya pegado, marcá los rayos con lápiz de tela siguiendo las líneas naranjas del mapa.','Bordalos con hilo amarillo doble, en <b>punto atrás largo</b> (de 6 a 8 mm). Cada rayo es una sola línea.'],size=10.5,gap=0.16)
y=min(yy,y-3.6)-0.3
fig_label(1.6,y,'J · Banderines (carpa y tapa)')
yy=bullets(c,1.6,y-0.4,17.6,['Pegá cada banderín con la punta hacia abajo, colgando de un cordón fino. Pespuntea cada uno.','Los banderines se pegan <b>antes</b> que la carpa; la carpa tapa apenas la parte de abajo de la hilera.','<b>Carpa con puertas:</b> cosé los dos paneles al interior con un pespunte en el centro. Cada panel se abre como una puerta para que entre la muñeca.'],size=10.5)
doll_section('Una nena y un nene de 15 cm para salir de aventura',img='08-aventuras-exterior-hamaca-columpio.jpg')

# ------------------------------------------------------------ accesorios
newpage('Los accesorios','Mapa del tesoro, libro, bolsos, almohadón y manta: todo se guarda en la mochila',outline='Accesorios')
y=H-4.2
y=materials_table(y,ACCES)-0.4
y=box_note(1.6,y,17.8,'Cómo se usan','Los accesorios <b>no van cosidos a las páginas</b>: viven en el bolsillo de la mochila y se llevan a cualquier escena. Para que se sostengan, cosé un trocito de <b>abrojo</b> (áspero en la página, suave en el accesorio) donde quieras que se queden.')
numbered(c,1.6,y,17.8,[
 '<b>Piezas con dos capas</b> (mapa, libro, bolsos, almohadón, manta): enfrentá los derechos, cosé por la línea punteada dejando 2 cm abiertos, dalas vuelta y cerrá con puntada escondida. Rellená solo el almohadón.',
 '<b>Asas del bolso:</b> doblá la tira en cuatro a lo largo y pespuntea los dos bordes. Cosé las asas por dentro, en el borde de arriba del bolso, antes de dar vuelta.',
 '<b>Manta enrollable:</b> enrollala y atala con 30 cm de cinta, con moño.',
 '<b>Mapa del tesoro:</b> bordá la guía de la página siguiente en el frente antes de coserlo.'],size=10.5,gap=0.2)
pattern_pages('Accesorios',ACCES,outline='Moldes · Accesorios')
newpage('Guía del mapa del tesoro',None,outline=None)
text(c,1.6,H-3.0,17.8,'Guía a <b>tamaño real</b> (el mapa mide 7 × 5,5 cm). Calcala sobre el frente del mapa y bordala con hilo de bordar: verde para los árboles, celeste para el lago, rojo para la cruz y amarillo para la carpa.',size=11.5)
gx,gy=7.0,17.0
draw_poly(c,rpoly(7.0,5.5,0.3),gx,gy,fill=HexColor('#fbf3de'),stroke=INK,lw=1.2)
c.setStrokeColor(SAGE); c.setFillColor(SAGE)
for tx,ty in [(1.0,3.6),(1.9,3.9),(1.5,2.8)]:
    p=c.beginPath(); p.moveTo(P(gx+tx-0.35),P(gy+ty-0.6)); p.lineTo(P(gx+tx+0.35),P(gy+ty-0.6)); p.lineTo(P(gx+tx),P(gy+ty+0.6)); p.close(); c.drawPath(p,stroke=1,fill=1)
c.setStrokeColor(HexColor('#6fb0e0')); c.setFillColor(HexColor('#cfe5f5')); c.ellipse(P(gx+0.8),P(gy+0.5),P(gx+2.4),P(gy+1.3),stroke=1,fill=1)
c.setStrokeColor(HexColor('#c0392b')); c.setLineWidth(1.4); c.line(P(gx+5.3),P(gy+3.8),P(gx+5.9),P(gy+3.2)); c.line(P(gx+5.9),P(gy+3.8),P(gx+5.3),P(gy+3.2))
c.setStrokeColor(HexColor('#e0a82e')); c.setLineWidth(1.4)
p=c.beginPath(); p.moveTo(P(gx+4.9),P(gy+0.5)); p.lineTo(P(gx+5.8),P(gy+0.5)); p.lineTo(P(gx+5.35),P(gy+1.4)); p.close(); c.drawPath(p,stroke=1,fill=0)
c.setStrokeColor(HexColor('#e08a1e')); c.setDash(2,2); c.setLineWidth(1.2)
p=c.beginPath(); p.moveTo(P(gx+2.5),P(gy+2.6)); p.curveTo(P(gx+3.2),P(gy+1.8),P(gx+3.6),P(gy+3.4),P(gx+5.2),P(gy+3.4)); c.drawPath(p,stroke=1,fill=0); c.setDash()
c.setFont('T',9); c.setFillColor(GREY); c.drawString(P(gx),P(gy-0.6),'Camino punteado: punto atrás chiquito, hilo naranja.')

# ------------------------------------------------------------ tapa y escenas
PS=PS_L
ambiente('T','La tapa del libro','Carpa con banderines bajo un árbol',
 'La tapa es lo primero que ve quien recibe el libro. Se cose sobre un rectángulo de <b>lino o algodón grueso de 41 × 23 cm</b>: la mitad derecha es la tapa y la mitad izquierda la contratapa.',
 ['Tela de la tapa (afuera): 41 × 23 cm, con entretela termoadhesiva por el revés.','Cordón fino de 20 cm para los banderines.','Cinta de raso de 1 cm: 2 tiras de 40 cm para el cierre.'],
 ['Cortá el rectángulo de la tapa (41 × 23 cm). La línea del medio, a 20,5 cm de cada lado, es el lomo.',
  'Cortá las piezas TA1 a TA6 (todas se pegan con entretela fusible, técnica A, menos los paneles de la carpa).',
  'Sobre la mitad derecha, pegá el tronco (TA4) y la copa (TA3). Después los pastitos (TA6).',
  '<b>Banderines:</b> pegalos (TA5) colgando de la línea naranja. Cosé el cordón por arriba con puntadas largas.',
  '<b>Carpa:</b> cosé los dos paneles TA1 enfrentados por el lado largo, dalos vuelta y planchá. Pegá el interior (TA2) y, encima, los paneles, uniéndolos solo por el centro, como puertas.',
  'Pespuntea todos los bordes a 2 mm (técnica B).',
  'Dejá la tapa a un lado: se une con el forro en el armado final.'],TAPA,mp=MAP_AV,lomo='L',
 note=('Ojo con el margen','En la tapa, las medidas del mapa se cuentan desde el borde <b>derecho</b> de la tapa, sin contar el lomo.'))
ambiente('Q','Mochila de aventuras','El bolsillo donde viven todos los accesorios',
 'La mochila es la primera página del libro. Tiene un <b>bolsillo grande con solapa</b> para guardar el mapa, el libro, los bolsos, el almohadón y la manta, y un bolsillito en el frente.',
 ['Botón mediano para la solapa. 15 cm de abrojo para cerrar la solapa.',PS_L],
 ['Preparás la página (ver arriba).',
  'Pegá las correas (Q3) y, sobre ellas, la solapa (Q2). Pespuntea.',
  '<b>Bolsillo grande (Q1):</b> doblá 1 cm el borde de arriba y cosé. Ubicalo como indica el mapa y pespuntea por los costados y la base, dejando <b>arriba libre</b> (técnica G).',
  '<b>Bolsillito (Q4):</b> igual que el anterior, sobre el frente del bolsillo grande.',
  'Bordá «Aventuras» en la etiqueta (Q5) y pegala sobre la solapa.',
  'Cosé el botón en la solapa y un trozo de abrojo debajo.',
  'Guardá los accesorios adentro y probá que cierren.'],MOCHILA,mp=MAP_AV,lomo='L')
ambiente('S','Colinas soleadas','Sol, colinas verdes y un río que cruza',
 'La primera escena es un paisaje abierto: un sol bordado, dos colinas y un río. Es ideal para sentar a los muñecos a mirar.',
 ['Hilo de bordar amarillo para los rayos.',PS_R],
 ['Preparás la página (ver arriba).',
  'Pegá la colina de atrás (S3) y, delante, la colina grande (S2).',
  'Pegá el sol (S1) asomando detrás de la colina grande. Pespuntea.',
  'Pegá el río (S4) sobre la base de las colinas y pespuntea los dos bordes.',
  'Bordá los rayos del sol siguiendo las líneas naranjas (técnica I).',
  'Pegá los pastitos (S5) y pespuntea.',
  'Bordá flores o pastitos con hilo verde en la parte de abajo, para llenar el espacio.'],COLINAS,mp=MAP_AV,lomo='R')
ambiente('K','Carpa','Una carpa con puertas, banderines y dos árboles',
 'La carpa se abre como una puerta para que la muñeca pueda dormir adentro. Cuelgan banderines entre los dos árboles.',
 ['Cordón fino de 25 cm para los banderines.',PS_L],
 ['Preparás la página (ver arriba).',
  'Pegá los troncos (K2) y las copas (K1). Pespuntea.',
  '<b>Banderines (K3):</b> cosé el cordón entre los árboles, siguiendo la línea naranja, y pegá los 5 banderines (técnica J).',
  '<b>Carpa:</b> cosé los dos paneles K4 enfrentados por el lado largo, con 0,5 cm de margen, dalos vuelta y planchá.',
  'Pegá el interior (K5) en el centro y, encima, los paneles, uniéndolos <b>solo por la punta de arriba</b> (cosé 2 cm).',
  'Pegá los pastitos (K6) y pespuntea todo.',
  'Probá si la muñeca entra por la puerta de la carpa.'],CARPA,mp=MAP_AV,lomo='L')
ambiente('Y','Playa','Un barco, olas y una palmera con cocos',
 'La playa tiene mar, un barquito con vela y una palmera. Los muñecos pueden subir al barco y salir a navegar.',
 ['Cordón o palito de 8 cm para el mástil. Hilo de bordar amarillo.',PS_R],
 ['Preparás la página (ver arriba).',
  'Pegá la arena (Y3) en la base y las olas (Y2) arriba. Pespuntea.',
  '<b>Barco:</b> pegá la vela (Y5) y, debajo, el casco (Y4). Coloca el mástil (cordón) sobre la vela y cosé por la línea naranja.',
  'Pegá el sol (Y1) y bordá los rayos (técnica I).',
  '<b>Palmera:</b> pegá el tronco (Y6) y, en la punta, las 5 hojas (Y7) abiertas como un abanico, con los cocos (Y8) debajo.',
  'Pespuntea todos los bordes a 2 mm.',
  'Si querés, agregá una banderita en la punta del mástil con un triángulo de fieltro.'],PLAYA,mp=MAP_AV,lomo='R')
ambiente('A','Casa del árbol','Una casita arriba de un árbol con escalera de cuerda',
 'La casa del árbol tiene una <b>plataforma-bolsillo</b> donde se guarda el almohadón y una escalera de cuerda para subir.',
 ['Cordón de algodón: 2 tiras de 25 cm para la escalera.',PS_L],
 ['Preparás la página (ver arriba).',
  'Pegá el tronco (A2) y la copa (A1). Pespuntea.',
  '<b>Casita:</b> pegá la pared (A3), el techo (A4) y la puerta (A5).',
  '<b>Plataforma (A6):</b> doblá 1 cm el borde de arriba y cosé. Cosela por los costados y la base, con la boca hacia arriba.',
  '<b>Escalera:</b> cosé las dos cuerdas (cordón) por las líneas naranjas, desde la plataforma hasta abajo. Pegá los 3 peldaños (A7) cruzando ambas cuerdas.',
  'Pegá los pastitos (A8). Hacé un nudito al final de cada cuerda.',
  'Metele un almohadón a la plataforma y probá.'],ARBOL,mp=MAP_AV,lomo='L')
ambiente('J','Hamaca','Una hamaca colgada entre dos árboles',
 'La hamaca se cuelga entre dos troncos. Es un bolsillo abierto arriba, donde se acuesta la muñeca.',
 ['Cordón de 15 cm para el borde de la hamaca.',PS_R],
 ['Preparás la página (ver arriba).',
  'Pegá el pasto (J4) abajo. Después los troncos (J1) y las copas (J2).',
  '<b>Hamaca (J3):</b> pegala entre los troncos por el borde curvo, <b>dejando la parte de arriba libre</b> como un bolsillo.',
  'Cosé el cordón por el borde de arriba de la hamaca, siguiendo la línea naranja, y atá un nudito en cada extremo.',
  'Pegá las hojitas (J5) en el pasto. Pespuntea.',
  'Bordá dos o tres florcitas con hilo de colores.',
  'Probá si entra el muñeco acostado en la hamaca.'],HAMACA,mp=MAP_AV,lomo='R')
ambiente('G','Columpio','Un columpio colgado de una rama, entre flores',
 'La muñeca se sienta en el columpio, atada de las cuerdas. Las flores acompañan la escena.',
 ['Cordón o trenza: 2 tiras de 30 cm para las cuerdas.',PS_L],
 ['Preparás la página (ver arriba).',
  'Pegá la rama (G2) y el follaje (G1) arriba. Pespuntea.',
  'Pegá el asiento (G3) y pespuntea el borde.',
  '<b>Cuerdas:</b> cosé las dos trenzas siguiendo las líneas naranjas, desde la rama hasta los extremos del asiento (técnica H).',
  'Pegá los tallos (G4), las flores (G5) y las hojitas (G6).',
  'Bordá un puntito amarillo en el centro de cada flor (nudo francés).',
  'Sentá a la muñeca en el columpio para probar la altura.'],COLUMPIO,mp=MAP_AV,lomo='L')
ambiente('N','Picnic','Manta, cesta y frutas bajo un árbol',
 'La última escena es un picnic bajo el sol: una manta tendida con una cesta y frutas para compartir.',
 ['Hilo de bordar amarillo para los rayos. Cordón de 8 cm para el asa de la cesta.',PS_R],
 ['Preparás la página (ver arriba).',
  'Pegá el tronco (N3) y la copa (N2). Después el sol (N1) y bordá los rayos (técnica I).',
  '<b>Manta (N4):</b> cosé las dos piezas enfrentadas, dejá 3 cm abierto, dala vuelta y cerrá. Pegala a la página con pespunte por los cuatro lados.',
  'Pegá la cesta (N5) sobre la manta y cosé el asa (cordón) por arriba.',
  'Pegá las frutas (N6) entre la cesta y la manta. Pegá los platos (N7).',
  'Pespuntea todo.',
  'Poné a los muñecos a compartir la merienda.'],PICNIC,mp=MAP_AV,lomo='R')

# ------------------------------------------------------------ armado
newpage('Armado final','Se unen las cuatro hojas y la tapa',outline='Armado final')
y=H-4.0
y=text(c,1.6,y,17.8,'Ya tenés la tapa, las 8 páginas, los accesorios y los muñecos. Falta darle forma de libro. Antes de empezar, revisá que todos los apliques estén bien pegados.',size=12)-0.3
y=numbered(c,1.6,y,17.8,[
 '<b>Hojas:</b> unís las páginas de a dos: <b>hoja 1 = mochila + colinas</b>, <b>hoja 2 = carpa + playa</b>, <b>hoja 3 = casa del árbol + hamaca</b>, <b>hoja 4 = columpio + picnic</b>.',
 'Enfrentá los derechos (con las escenas hacia adentro). Girá el dorso como si pasaras una página, así los dos lomos quedan juntos. Alfilerá y cosé los cuatro lados a 0,5 cm, dejando 6 cm abierto en el borde de abajo (nunca del lado del lomo).',
 'Cortá las esquinas, dalas vuelta con cuidado, planchá y cerrá la abertura con puntada escondida. Pespuntea todo el borde a 2 mm.',
 '<b>Tapa:</b> cortá el forro (41 × 23 cm). Poné las cintas de cierre en el medio de los bordes derecho e izquierdo de la tapa, apuntando hacia adentro.',
 'Poné el forro sobre la tapa con los derechos enfrentados, alfilerá y cosé todo el contorno, dejando 8 cm abierto abajo. Dalo vuelta, planchá y cerrá la abertura.',
 '<b>Unir el libro:</b> poné las hojas 1, 2, 3 y 4 una sobre otra, con el lomo de 1 cm hacia la izquierda, y centralas sobre la línea del medio de la tapa.',
 'Cosé sobre la línea del lomo, atravesando todo. Son cuatro hojas: usá aguja para jean (90/14) y cosé despacio, o cosé a mano con punto atrás y hilo doble: queda aún más firme.',
 'Cerrá el libro y atá las cintas con un moño. Guardá los accesorios en la mochila: ¡listo!'],size=10.5,gap=0.17)
box_note(1.6,y-0.2,17.8,'Si te quedan dudas','Con paciencia todo se arregla: si un aplique se despega, volvé a planchar; si una costura queda mal, descosé y repetí. Las piezas tienen margen suficiente.',col=SOFTPINK,edge=PINK)

# ------------------------------------------------------------ cuidados
newpage('Cuidados, usos y licencia',None,outline='Cuidados y licencia')
y=H-3.2
chip(1.6,y-0.2,'CUIDADOS Y SEGURIDAD',BLUE,5.2); y-=1.0
y=bullets(c,1.6,y,17.6,['Lavado a mano en agua fría y secado a la sombra. Evitá el centrifugado fuerte.','Los muñecos y las piezas chicas (botones, cuerdas, accesorios) <b>no son aptos para menores de 3 años</b> sin supervisión. Para esa edad, bordá los ojos y no uses botones.','Las cuerdas del columpio y de la escalera tienen que estar bien cosidas: revisalas antes de regalar.'],size=11)-0.3
chip(1.6,y-0.2,'PODÉS VENDER LO QUE COSAS',PINK,5.8); y-=1.0
y=bullets(c,1.6,y,17.6,['Podés <b>coser y vender</b> los libros y muñecos que hagas con este patrón, en ferias, redes y tu propia tienda.','Si lo vendés, podés usar las fotos de tus propias piezas. Nos encantaría que cuentes que está hecho con el patrón de Mundo Pequeños.','Mirá el bono de <b>etiquetas y tarjetas</b> de la colección: sirve para presentar tu producto como una tienda.'],size=11)-0.3
chip(1.6,y-0.2,'LO QUE NO ESTÁ PERMITIDO',BLUE,5.4); y-=1.0
y=bullets(c,1.6,y,17.6,['Compartir, reenviar, subir o revender este PDF o sus moldes, ni en parte ni completos.','Vender el patrón o copiarlo y presentarlo como propio.'],size=11)-0.3
box_note(1.6,y,17.8,'Mundo Pequeños','© Mundo Pequeños. Todos los derechos reservados. Patrón diseñado para uso personal y para la venta de piezas cosidas a mano. Las imágenes de este libro son ilustraciones de referencia: tu libro puede verse un poco distinto según las telas que uses, y eso lo hace único.',col=SOFTPINK,edge=PINK)
c.setFillColor(BLUE); c.setFont('H',20); c.drawCentredString(P(W/2),P(5.5),'¡Gracias por coser con nosotras!')
c.setFillColor(GREY); c.setFont('T',11); c.drawCentredString(P(W/2),P(4.7),'Contanos cómo te quedó: Mundo Pequeños en Facebook')
c.showPage(); c.save()
print('pages',pg[0])
