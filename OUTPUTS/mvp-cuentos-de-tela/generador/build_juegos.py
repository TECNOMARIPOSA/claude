import sys,os
os.environ['OUT']='../juegos-en-tela-patron.pdf'
os.environ['TITLE']='Libro de Juegos de Tela · Patrón paso a paso'
os.environ['BOOK']='Juegos'
sys.path.insert(0,'.')
from common import *
from data_ju import *
import math as _m

PS_L=PAGE_SETUP; PS_R=PAGE_SETUP.replace('1,5 cm a la izquierda','1,5 cm a la derecha')
def fig_label(x,y,t):
    c.setFont('TB',9); c.setFillColor(BLUE); c.drawString(P(x),P(y),t)

# portada
newpage(outline='Portada')
c.setFillColor(BLUE); c.rect(0,P(H-7.6),P(W),P(7.6),stroke=0,fill=1)
c.setFillColor(HexColor('#f6dfe5')); c.setFont('TB',11); c.drawCentredString(P(W/2),P(H-1.8),'COLECCIÓN DE CUENTOS DE TELA  ·  LIBRO 3')
c.setFillColor(white); c.setFont('H',38); c.drawCentredString(P(W/2),P(H-4.0),'Libro de Juegos')
c.drawCentredString(P(W/2),P(H-5.6),'de Tela')
c.setFont('T',13.5); c.drawCentredString(P(W/2),P(H-6.8),'Música, té, tobogán, pileta y más · con muñeca nena y muñeco nene')
c.drawImage(ImageReader(IMG+'10-juegos-te-y-musica.jpg'),P(2.2),P(6.6),P(16.6),P(11.0),preserveAspectRatio=True)
c.setFillColor(INK); c.setFont('H',15); c.drawCentredString(P(W/2),P(4.8),'Patrón paso a paso con moldes a tamaño real')
c.setFillColor(GREY); c.setFont('T',11); c.drawCentredString(P(W/2),P(4.0),'Se cose a máquina, a mano o se pega · Para imprimir en A4 o Carta')
c.setFillColor(PINK); c.setFont('TB',13); c.drawCentredString(P(W/2),P(2.7),'Mundo Pequeños')
footer()

# bienvenida
newpage('¡Bienvenida!','Qué vas a hacer y cómo recorrer este libro',outline='Bienvenida')
y=H-4.0
y=text(c,1.6,y,17.8,'Con este patrón vas a coser un <b>libro para jugar a todo</b>: una tapa con estante y cartel, <b>8 escenas</b> (caja de disfraces, sala de música, té de muñecas, tobogán, pileta, atelier de pintura, rincón acogedor y bicicleta) y <b>dos muñecos</b> con sus accesorios: capa, corona, alas de hada, guitarra, paleta, osito y más.',size=12.5)-0.4
y=text(c,1.6,y,17.8,'Cada pieza tiene su molde, cada escena su mapa y cada paso está explicado con palabras simples. Un ambiente por tarde es un buen ritmo.',size=12.5)-0.5
c.drawImage(ImageReader(IMG+'11-juegos-tobogan-y-pileta.jpg'),P(11.3),P(11.0),P(8.4),P(8.4),preserveAspectRatio=True)
c.drawImage(ImageReader(IMG+'12-juegos-pintura-y-rincon.jpg'),P(11.3),P(2.4),P(8.4),P(8.4),preserveAspectRatio=True)
y0=y
chip(1.6,y0-0.5,'LO QUE VAS A TENER AL FINAL',PINK,6.6); y=y0-1.2
y=bullets(c,1.6,y,9.2,['Un libro de <b>20 × 22 cm</b> que se cierra con una cinta.','<b>8 escenas</b> para jugar con los muñecos.','17 accesorios y prendas: capa reversible, corona, alas de hada, varita, guitarra, paleta, delantal, osito y más.','Una <b>muñeca nena</b> y un <b>muñeco nene</b> de 15 cm.'],size=11.5)-0.3
chip(1.6,y-0.2,'CÓMO USAR ESTE LIBRO',BLUE,4.8); y-=1.0
y=bullets(c,1.6,y,9.2,['<b>Materiales, impresión y técnicas</b> primero.','<b>Muñecos y accesorios:</b> se cosen primero.','<b>Tapa y escenas:</b> piezas, moldes, mapa y paso a paso.','<b>Armado final:</b> unir todo y cerrar el libro.'],size=11.5)-0.3
box_note(1.6,y,9.2,'Tiempo estimado','Muñecos: 3 a 4 horas · Accesorios: 3 horas · Tapa: 2 horas · Cada escena: 2 a 3 horas · Armado final: 2 horas. A mano lleva el doble, pero queda igual de lindo.')

# materiales
newpage('Qué necesitás','Todo se consigue en una mercería o sale de tus retazos',outline='Materiales')
y=H-4.0
chip(1.6,y-0.2,'TELAS',PINK,2.4); y-=0.9
y=bullets(c,1.6,y,17.6,[
 '<b>Tapa y forro:</b> 50 cm de lino o algodón grueso (afuera) y 50 cm de algodón liso (adentro).',
 '<b>Base de las 8 páginas:</b> 70 cm de lino o algodón grueso crudo.',
 '<b>Piel de los muñecos y del osito:</b> 25 × 40 cm de lino o algodón color piel y 15 × 15 cm de peluche o polar color miel.',
 '<b>Retazos para las escenas:</b> algodones estampados (florcitas, lunares, vichy, rayas), jean, corderoy, felpa o toalla celeste y amarilla. Con unos 2 m² alcanza; sirve la ropa vieja.',
 '<b>Fieltro</b> en verde, marrón, amarillo, celeste, azul, rojo, rosa, blanco y dorado.'],size=11)-0.2
chip(1.6,y-0.2,'OTROS MATERIALES',PINK,4.0); y-=0.9
y=bullets(c,1.6,y,17.6,[
 '<b>Entretela fusible doble faz:</b> 2 m. <b>Entretela termoadhesiva</b> para las páginas: 1,5 m.',
 '<b>Relleno</b> siliconado: 150 g. Hilos a tono; hilo de bordar de varios colores y negro.',
 '<b>Cinta</b> de raso de 1 cm: 1,5 m. <b>Cordón</b> fino: 60 cm. <b>Blonda</b> o puntilla: 30 cm.',
 '<b>Botones</b> (6 chicos), abrojo (velcro) de 30 cm, cola vinílica o cola para tela.'],size=11)-0.2
chip(1.6,y-0.2,'HERRAMIENTAS',PINK,3.3); y-=0.9
y=bullets(c,1.6,y,17.6,['Tijera para tela y tijera chica, alfileres o broches, agujas, regla, lápiz o tiza para tela.','Plancha y palito de brochette.','<b>Máquina de coser</b>: ayuda, pero no es obligatoria. Todo se puede coser a mano con punto atrás.'],size=11)-0.3
box_note(1.6,y,17.8,'Un consejo antes de comprar','Si recién empezás, comprá primero lo básico (tela de base, entretela, fieltro y relleno) y usá retazos para el resto.',col=SOFTPINK,edge=PINK)

# impresión
newpage('Cómo imprimir y usar los moldes',None,outline='Impresión',check=True)
y=H-3.2
y=numbered(c,1.6,y,14.8,[
 'Abrí el PDF y elegí <b>Imprimir</b>. En «Escala» marcá <b>«Tamaño real» o «100 %»</b>. No uses «Ajustar a página».',
 'Imprimí una sola hoja y <b>medí el cuadrado de 3 cm</b> que está arriba a la derecha. Si mide 3 cm justos, seguí.',
 'Servís en <b>A4 o Carta</b>: los moldes entran en ambos tamaños, sin tocar los bordes.',
 'Recortá cada molde por la línea negra. Los moldes <b>«con margen»</b> ya incluyen 0,5 cm para la costura (línea punteada). Los <b>«sin margen»</b> se cortan justo por la línea y se pegan.',
 'Pasá el molde a la tela con lápiz o tiza.'],size=11.5)-0.3
y=box_note(1.6,y,17.8,'Los códigos','<b>TJ</b> = tapa, <b>C</b> = caja de disfraces, <b>U</b> = música, <b>E</b> = té, <b>O</b> = tobogán, <b>L</b> = pileta, <b>R</b> = atelier, <b>N</b> = rincón, <b>B</b> = bicicleta, <b>X</b> = accesorios, <b>M</b> = muñecos.')
y=box_note(1.6,y,17.8,'Las líneas naranjas del mapa','En los mapas, las líneas naranjas punteadas no son piezas: son un <b>bordado</b> (rayos del sol), un <b>cordón</b> (bola de disco, banderines) o una <b>costura</b>. Se marcan en la tela después de pegar las piezas.',col=SOFTPINK,edge=PINK)

tech_pages()
# técnicas de juegos
newpage('Técnicas de juegos',None,outline='Técnicas de juegos')
y=H-3.4
fig_label(1.6,y,'H · Piezas redondas y anillos (ruedas, ovillos, platos)')
c.setFillColor(HexColor('#fffdf8')); c.setStrokeColor(GREY); c.rect(P(14.2),P(y-3.6),P(5.4),P(3.6),stroke=1,fill=1)
draw_poly(c,ring(2.8,2.0),15.0,y-3.0,fill=HexColor('#cfd3d9'),stroke=INK,lw=1.0)
draw_poly(c,ring(2.8,2.0),17.4,y-3.0,fill=HexColor('#cfd3d9'),stroke=INK,lw=1.0)
yy=numbered(c,1.6,y-0.4,12.2,['Para los anillos (ruedas), calcá el molde en el revés de la entretela fusible y cortá primero el círculo de afuera.','Con una tijera chica, cortá el hueco del medio empezando por un pinchazo con la punta.','Planchá y pespuntea por los dos bordes, el de afuera y el de adentro.'],size=10.5,gap=0.16)
y=min(yy,y-3.8)-0.3
fig_label(1.6,y,'I · Rayos de sol y bordados chiquitos')
yy=bullets(c,1.6,y-0.4,17.6,['Marcá los rayos con lápiz de tela siguiendo las líneas naranjas y bordalos en <b>punto atrás largo</b> (6 a 8 mm) con hilo doble.','Los pajaritos son dos curvitas de punto atrás chiquito, en hilo azul oscuro.','Las notas musicales se bordan como un puntito y una rayita, en negro.'],size=10.5)
y=min(yy,y-1.0)-0.3
fig_label(1.6,y,'J · Banderines')
yy=bullets(c,1.6,y-0.4,17.6,['Cosé el cordón fino con puntadas largas siguiendo la línea naranja y pegá cada banderín colgando, con la punta hacia abajo.','Pespuntea cada banderín antes de pasar a la siguiente pieza.'],size=10.5)
y=yy-0.3
fig_label(1.6,y,'K · Carpita con puertas')
bullets(c,1.6,y-0.4,17.6,['Los dos paneles de la carpita se cosen enfrentados por el lado largo, se dan vuelta y se planchan.','Se pegan sobre el interior uniéndolos solo por la punta, así se abren como cortinas.'],size=10.5)
doll_section('Una nena y un nene de 15 cm para jugar',img='10-juegos-te-y-musica.jpg')

# accesorios
newpage('Los accesorios','Prendas y objetos para jugar: capa, corona, alas, guitarra, paleta, osito…',outline='Accesorios')
y=H-4.2
y=materials_table(y,ACCES)-0.4
y=box_note(1.6,y,17.8,'Cómo se usan','Los accesorios <b>no van cosidos a las páginas</b>: se guardan en el bolsillo de la caja de disfraces y se llevan a cualquier escena. Podés agregar un trocito de <b>abrojo</b> donde quieras que se queden (áspero en la página, suave en el accesorio).')
newpage('Cómo se cosen los accesorios','Un paso a paso corto para cada uno',outline='Accesorios · paso a paso')
numbered(c,1.6,H-4.2,17.8,[
 '<b>Piezas con dos capas</b> (corona, guitarra, paleta, lámina, osito, almohadón, gorro, estrella, torta, mitones): enfrentá los derechos, cosé por la línea punteada dejando 2 cm abiertos, hacé cortecitos en las curvas, dalas vuelta y cerrá con puntada escondida. Rellená el osito, el almohadón y la corona (apenas).',
 '<b>Osito:</b> bordá la carita (dos nudos franceses y la nariz) antes de coser. Cosé la panza sobre el frente con puntadas chiquitas.',
 '<b>Varita:</b> pegá un palito de brochette entre las dos estrellas antes de coser el borde.',
 '<b>Lámina de pintura:</b> bordá sol, casita y tulipanes en el frente antes de coser.',
 '<b>Moño:</b> doblá la tira por el medio y atá un trocito de cinta para el nudo.',
 '<b>Capa reversible (X14):</b> cosé las dos capas del derecho contra derecho por el borde curvo y los costados, dejando abierto el cuello. Cortá los picos, dala vuelta y planchá. Cerrá el cuello con una cinta de 25 cm a cada lado para atarla en el cuello del muñeco.',
 '<b>Corona:</b> cosé una cinta de elástico de 8 cm entre las dos capas, a los costados, antes de coser el contorno. Dala vuelta, rellená apenas y cerrá.',
 '<b>Alas de hada (X15):</b> cosé dos tiritas de elástico de 6 cm como ojalitos en el centro del dorso. Enfrentá las dos piezas, cosé el borde dejando 3 cm abiertos, cortá las curvas, dalas vuelta con una aguja de tejer y cerrá. El muñeco pasa los brazos por los ojalitos.',
 '<b>Varita:</b> enrollá una tira de fieltro rosa de 1 × 6 cm y cosela con puntada chiquita; pegale la estrella en la punta.',
 '<b>Guitarra:</b> pegá la boca negra y el puente antes de coser, cosé el mástil entre las capas y rellená apenas con vellón.',
 '<b>Delantal y camisita (X16 y X18):</b> pegá un cuadradito de vichy de 2,5 cm como bolsillo en el frente con puntada pespunteada, cosé frente y forro derecho contra derecho, dalos vuelta y cerrá. El delantal se ata con dos cintas en el cuello y dos en la cintura.'],size=10.5,gap=0.2)
pattern_pages('Accesorios',ACCES,outline='Moldes · Accesorios')

# tapa y escenas
ambiente('T','La tapa del libro','Estante con planta, libros y un cartel que invita a jugar',
 'La tapa es lo primero que se ve. Se cose sobre un rectángulo de <b>lino o algodón grueso de 41 × 23 cm</b>: la mitad derecha es la tapa y la mitad izquierda la contratapa.',
 ['Tela de la tapa (afuera): 41 × 23 cm, con entretela termoadhesiva por el revés.','Cordón fino de 25 cm para los banderines. Hilo de bordar azul oscuro.','Cinta de raso de 1 cm: 2 tiras de 40 cm para el cierre.'],
 ['Cortá el rectángulo de la tapa (41 × 23 cm). La línea del medio, a 20,5 cm de cada lado, es el lomo.',
  'Cortá las piezas TJ1 a TJ6 (todas se pegan con entretela fusible, técnica A).',
  'Pegá el cartel (TJ5) y bordá «Hora de jugar» con punto atrás.',
  'Pegá el estante (TJ1), los libros (TJ2), la maceta (TJ3) y las hojas (TJ4).',
  '<b>Banderines:</b> cosé el cordón por la línea naranja y pegá los 5 banderines colgando (técnica J).',
  'Pespuntea todos los bordes a 2 mm.',
  'Dejá la tapa a un lado: se une con el forro en el armado final.'],TAPA,mp=MAP_JU,lomo='L',
 note=('Ojo con el margen','En la tapa, las medidas del mapa se cuentan desde el borde <b>derecho</b> de la tapa, sin contar el lomo.'))
ambiente('C','Caja de disfraces','Un bolsillo grande para guardar disfraces y accesorios',
 'La primera página es la caja de los disfraces: un <b>bolsillo grande</b> con cenefa y cartel, donde viven la corona, el gorro de fiesta, la varita y el moño. Arriba hay un estante con libros y una planta.',
 ['Hilo de bordar dorado o amarillo para la estrella del cartel.',PS_L],
 ['Preparás la página (ver arriba).',
  'Pegá el estante (C4), los libros (C5), la maceta (C6) y las hojas (C7). Pespuntea.',
  '<b>Bolsillo (C1):</b> doblá 1 cm el borde de arriba y cosé. Ubicalo como indica el mapa y pespuntea por los costados y la base, dejando <b>arriba libre</b> (técnica G).',
  'Pegá la cenefa (C2) sobre el borde de arriba del bolsillo y pespuntea.',
  'Bordá una estrella en el cartel (C3) y pegalo en el frente del bolsillo.',
  'Guardá los accesorios y probá que entren.',
  'Repasá que ningún borde esté levantado.'],CAJA,mp=MAP_JU,lomo='L')
ambiente('U','Sala de música','Un radio, una bola de disco y una alfombra para bailar',
 'Acá se baila y se toca. El radiograbador se apoya en una mesa verde y la bola de disco cuelga de un cordón.',
 ['Cordón o hilo grueso de 8 cm para la bola de disco. Hilo de bordar negro para las notas.',PS_R],
 ['Preparás la página (ver arriba).',
  'Pegá la alfombra (U7), después las patas (U6) y la tapa de la mesa (U5).',
  '<b>Radio:</b> pegá el cuerpo (U1) y el asa (U2). Sobre el cuerpo, los parlantes (U3) y el visor (U4).',
  'Pegá la bola de disco (U8) y cosé el cordón por la línea naranja.',
  'Bordá las notas musicales con hilo negro (técnica I).',
  'Pespuntea todos los bordes a 2 mm.',
  'Sentá al muñeco en la alfombra con la guitarra.'],MUSICA,mp=MAP_JU,lomo='R')
ambiente('E','Té de muñecas','Una mesa con tazas, estante con lámpara y banderines',
 'La mesa está servida: dos tazas sobre un mantel de flores, arriba un estante con libros y una lámpara, y banderines por todos lados. El osito se sienta en la alfombra.',
 ['Cordón fino de 25 cm para los banderines.',PS_L],
 ['Preparás la página (ver arriba).',
  'Pegá la alfombra (E3), las patas (E2) y la mesa (E1).',
  'Pegá las tazas (E9) sobre la mesa. Pespuntea.',
  '<b>Estante:</b> pegá el estante (E4), el pie (E5) y la pantalla (E6) de la lámpara y los tres libritos (E7).',
  '<b>Banderines:</b> cosé el cordón por la línea naranja y pegá los banderines (E8) colgando (técnica J).',
  'Pespuntea todo a 2 mm.',
  'Sentá a la muñeca frente a la mesa y al osito en la alfombra.'],TE,mp=MAP_JU,lomo='L')
ambiente('O','Tobogán','Un tobogán con escalera, un árbol y un sol brillante',
 'El tobogán es una rampa amarilla que baja desde una escalera azul. Al lado hay un árbol grande y arriba, el sol.',
 ['Hilo de bordar amarillo para los rayos y azul oscuro para los pajaritos.',PS_R],
 ['Preparás la página (ver arriba).',
  'Pegá el tronco (O2) y la copa (O1). Pespuntea.',
  '<b>Escalera:</b> pegá los dos largueros (O4) y, cruzándolos, los cuatro peldaños (O5).',
  '<b>Rampa:</b> pegá la rampa del tobogán (O3) inclinada, como indica el mapa.',
  'Pegá el sol (O6) y bordá los rayos (técnica I). Bordá dos pajaritos.',
  'Pegá los pastitos (O7). Pespuntea todo.',
  'Deslizá al osito por la rampa.'],TOBOGAN,mp=MAP_JU,lomo='R')
ambiente('L','Pileta','Una pileta con agua de felpa y una sombrilla estampada',
 'La pileta es la escena más fresca del libro: un borde redondo, agua de felpa celeste y una sombrilla hecha con retazos.',
 ['Felpa o toalla celeste de 15 × 12 cm para el agua.',PS_L],
 ['Preparás la página (ver arriba).',
  'Pegá el borde de la pileta (L1) y, adentro, el agua (L2).',
  'Pegá la pared de la pileta (L3) tapando el borde de abajo del agua.',
  'Pegá el palo (L5) y, arriba, la sombrilla (L4).',
  'Pegá las hojas (L6) y los pastitos (L7). Pespuntea todo a 2 mm.',
  'Bordá olitas en el agua con hilo celeste oscuro.',
  'Probá si los muñecos entran «sentados» en el borde.'],PILETA,mp=MAP_JU,lomo='L')
ambiente('R','Atelier de pintura','Caballete, taburete con vela y una ventana luminosa',
 'El atelier tiene un <b>caballete con lienzo bordado</b>, una ventana con vidrios celestes y un taburete con una vela. La paleta y el pincel son accesorios.',
 ['Hilo de bordar de colores para la pintura del lienzo.',PS_R],
 ['Preparás la página (ver arriba).',
  'Pegá el marco de la ventana (R1) y los cuatro vidrios (R2).',
  'Pegá la alfombra (R8), las patas del caballete (R3), el travesaño (R4) y el lienzo (R5).',
  'Bordá en el lienzo un sol, un árbol y flores (guía en la lámina de los accesorios).',
  'Pegá el asiento del taburete (R6), las patas (R7) y la vela (R9).',
  'Pespuntea todos los bordes.',
  'Poné la paleta y el pincel en las manos de la muñeca.'],ATELIER,mp=MAP_JU,lomo='R')
ambiente('N','Rincón acogedor','Una carpita con cortinas, almohadón y manta',
 'El rincón para descansar: una carpita que se abre como cortina, una planta, un cuadro y una manta de toalla para acurrucarse.',
 ['Hilo de bordar para la flor del cuadro.',PS_L],
 ['Preparás la página (ver arriba).',
  'Pegá el interior de la carpita (N2).',
  '<b>Paneles:</b> cosé los dos paneles N1 enfrentados por el lado largo, dalos vuelta y planchá. Pegalos sobre el interior, uniéndolos solo por la punta de arriba (técnica K).',
  'Pegá la maceta (N3) y las tres hojas (N4).',
  'Bordá una florcita en la lámina del cuadro (N6) y pegala dentro del marco (N5).',
  '<b>Manta (N7):</b> cosé las dos piezas enfrentadas, dejá 3 cm, dala vuelta y cerrá. Cosela con un pespunte por un solo lado, así se levanta.',
  'Acostá al osito y poné el almohadón.'],RINCON,mp=MAP_JU,lomo='L')
ambiente('B','Bicicleta','Una bici con canasta, sol y pastitos',
 'La última escena es un paseo en bicicleta: dos ruedas, un cuadro azul, una canasta con lunares y el sol de fondo.',
 ['Hilo de bordar amarillo para los rayos y azul oscuro para los pajaritos.',PS_R],
 ['Preparás la página (ver arriba).',
  'Pegá las dos ruedas (B1), apoyadas en el piso.',
  'Pegá el cuadro de la bici (B2), con los extremos sobre el centro de cada rueda.',
  'Pegá el manubrio (B3), el asiento (B4) y la canasta (B5).',
  'Pegá el sol (B6) y bordá los rayos (técnica I).',
  'Pegá los pastitos (B7) y pespuntea todo.',
  'Subí al muñeco a la bici para probar.'],BICI,mp=MAP_JU,lomo='R')

# armado
newpage('Armado final','Se unen las cuatro hojas y la tapa',outline='Armado final')
y=H-4.0
y=text(c,1.6,y,17.8,'Ya tenés la tapa, las 8 páginas, los accesorios y los muñecos. Falta darle forma de libro. Antes de empezar, revisá que todos los apliques estén bien pegados.',size=12)-0.3
y=numbered(c,1.6,y,17.8,[
 '<b>Hojas:</b> unís las páginas de a dos: <b>hoja 1 = caja de disfraces + música</b>, <b>hoja 2 = té + tobogán</b>, <b>hoja 3 = pileta + atelier</b>, <b>hoja 4 = rincón + bicicleta</b>.',
 'Enfrentá los derechos (con las escenas hacia adentro). Girá el dorso como si pasaras una página, así los dos lomos quedan juntos. Alfilerá y cosé los cuatro lados a 0,5 cm, dejando 6 cm abierto en el borde de abajo (nunca del lado del lomo).',
 'Cortá las esquinas, dalas vuelta con cuidado, planchá y cerrá la abertura con puntada escondida. Pespuntea todo el borde a 2 mm.',
 '<b>Tapa:</b> cortá el forro (41 × 23 cm). Poné las cintas de cierre en el medio de los bordes derecho e izquierdo de la tapa, apuntando hacia adentro.',
 'Poné el forro sobre la tapa con los derechos enfrentados, alfilerá y cosé todo el contorno, dejando 8 cm abierto abajo. Dalo vuelta, planchá y cerrá la abertura.',
 '<b>Unir el libro:</b> poné las hojas 1 a 4 una sobre otra, con el lomo de 1 cm hacia la izquierda, y centralas sobre la línea del medio de la tapa.',
 'Cosé sobre la línea del lomo, atravesando todo. Son cuatro hojas: usá aguja para jean (90/14) y cosé despacio, o cosé a mano con punto atrás y hilo doble.',
 'Cerrá el libro y atá las cintas con un moño. Guardá los accesorios en la caja de disfraces: ¡listo!'],size=10.5,gap=0.17)
box_note(1.6,y-0.2,17.8,'Si te quedan dudas','Con paciencia todo se arregla: si un aplique se despega, volvé a planchar; si una costura queda mal, descosé y repetí. Las piezas tienen margen suficiente.',col=SOFTPINK,edge=PINK)

newpage('Cuidados, usos y licencia',None,outline='Cuidados y licencia')
y=H-3.2
chip(1.6,y-0.2,'CUIDADOS Y SEGURIDAD',BLUE,5.2); y-=1.0
y=bullets(c,1.6,y,17.6,['Lavado a mano en agua fría y secado a la sombra. Evitá el centrifugado fuerte.','Los muñecos, el osito y las piezas chicas (botones, mitones, estrellas) <b>no son aptos para menores de 3 años</b> sin supervisión. Para esa edad, bordá los ojos y no uses botones ni palitos.','La varita lleva un palito: cubrilo bien con tela o reemplazalo por una tira de fieltro enrollada.'],size=11)-0.3
chip(1.6,y-0.2,'PODÉS VENDER LO QUE COSAS',PINK,5.8); y-=1.0
y=bullets(c,1.6,y,17.6,['Podés <b>coser y vender</b> los libros y muñecos que hagas con este patrón, en ferias, redes y tu propia tienda.','Si lo vendés, podés usar las fotos de tus propias piezas. Nos encantaría que cuentes que está hecho con el patrón de Mundo Pequeños.','Mirá el bono de <b>etiquetas y tarjetas</b> de la colección: sirve para presentar tu producto como una tienda.'],size=11)-0.3
chip(1.6,y-0.2,'LO QUE NO ESTÁ PERMITIDO',BLUE,5.4); y-=1.0
y=bullets(c,1.6,y,17.6,['Compartir, reenviar, subir o revender este PDF o sus moldes, ni en parte ni completos.','Vender el patrón o copiarlo y presentarlo como propio.'],size=11)-0.3
box_note(1.6,y,17.8,'Mundo Pequeños','© Mundo Pequeños. Todos los derechos reservados. Patrón diseñado para uso personal y para la venta de piezas cosidas a mano. Las imágenes de este libro son ilustraciones de referencia: tu libro puede verse un poco distinto según las telas que uses, y eso lo hace único.',col=SOFTPINK,edge=PINK)
c.setFillColor(BLUE); c.setFont('H',20); c.drawCentredString(P(W/2),P(5.5),'¡Gracias por coser con nosotras!')
c.setFillColor(GREY); c.setFont('T',11); c.drawCentredString(P(W/2),P(4.7),'Contanos cómo te quedó: Mundo Pequeños en Facebook')
c.showPage(); c.save()
print('pages',pg[0])
