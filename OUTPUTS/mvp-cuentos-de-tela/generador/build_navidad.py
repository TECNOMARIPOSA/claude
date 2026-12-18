import sys,os
os.environ['OUT']='../navidad-en-tela-patron.pdf'
os.environ['TITLE']='Libro de Navidad de Tela · Patrón paso a paso'
os.environ['BOOK']='Navidad'
sys.path.insert(0,'.')
from common import *
from data_na import *
from data_ju import ring
import math as _m

PS_L=PAGE_SETUP; PS_R=PAGE_SETUP.replace('1,5 cm a la izquierda','1,5 cm a la derecha')
def fig_label(x,y,t):
    c.setFont('TB',9); c.setFillColor(BLUE); c.drawString(P(x),P(y),t)

# portada
newpage(outline='Portada')
c.setFillColor(BLUE); c.rect(0,P(H-7.6),P(W),P(7.6),stroke=0,fill=1)
c.setFillColor(HexColor('#f6dfe5')); c.setFont('TB',11); c.drawCentredString(P(W/2),P(H-1.8),'COLECCIÓN DE CUENTOS DE TELA  ·  LIBRO 4')
c.setFillColor(white); c.setFont('H',38); c.drawCentredString(P(W/2),P(H-4.0),'Libro de Navidad')
c.drawCentredString(P(W/2),P(H-5.6),'de Tela')
c.setFont('T',13.5); c.drawCentredString(P(W/2),P(H-6.8),'Casita, árbol, chimenea, trineo y más · con muñeca nena y muñeco nene')
c.drawImage(ImageReader(IMG+'14-navidad-arbol-y-chimenea.jpg'),P(2.2),P(6.6),P(16.6),P(11.0),preserveAspectRatio=True)
c.setFillColor(INK); c.setFont('H',15); c.drawCentredString(P(W/2),P(4.8),'Patrón paso a paso con moldes a tamaño real')
c.setFillColor(GREY); c.setFont('T',11); c.drawCentredString(P(W/2),P(4.0),'Se cose a máquina, a mano o se pega · Para imprimir en A4 o Carta')
c.setFillColor(PINK); c.setFont('TB',13); c.drawCentredString(P(W/2),P(2.7),'Mundo Pequeños')
footer()

# bienvenida
newpage('¡Bienvenida!','Qué vas a hacer y cómo recorrer este libro',outline='Bienvenida')
y=H-4.0
y=text(c,1.6,y,17.8,'Con este patrón vas a coser un <b>libro de Navidad para jugar y guardar</b>: una tapa con casita nevada, <b>8 páginas</b> (carta a Papá Noel, árbol, chimenea, salita, regalos, reno, trineo y noche de nieve) y <b>dos muñecos</b> con sus accesorios: gorro de Papá Noel, corona, medias, galletita de jengibre y más.',size=12.5)-0.4
y=text(c,1.6,y,17.8,'Cada pieza tiene su molde, cada escena su mapa y cada paso está explicado con palabras simples. Una escena por tarde es un buen ritmo.',size=12.5)-0.5
c.drawImage(ImageReader(IMG+'13-navidad-tapa-con-munecos.jpg'),P(11.3),P(11.0),P(8.4),P(8.4),preserveAspectRatio=True)
c.drawImage(ImageReader(IMG+'15-navidad-trineo-y-renos.jpg'),P(11.3),P(5.4),P(8.4),P(5.0),preserveAspectRatio=True)
y0=y
chip(1.6,y0-0.5,'LO QUE VAS A TENER AL FINAL',PINK,6.6); y=y0-1.2
y=bullets(c,1.6,y,9.2,['Un libro de <b>20 × 22 cm</b> que se cierra con una cinta.','<b>8 páginas</b> para jugar en Navidad.','10 accesorios: gorro de Papá Noel, corona, medias, galletita, regalitos, libro de villancicos y suéteres.','Una <b>muñeca nena</b> y un <b>muñeco nene</b> de 15 cm.'],size=11.5)-0.3
chip(1.6,y-0.2,'CÓMO USAR ESTE LIBRO',BLUE,4.8); y-=1.0
y=bullets(c,1.6,y,9.2,['<b>Materiales, impresión y técnicas</b> primero.','<b>Muñecos y accesorios:</b> se cosen primero.','<b>Tapa y escenas:</b> piezas, moldes, mapa y paso a paso.','<b>Armado final:</b> unir todo y cerrar el libro.'],size=11.5)-0.3
box_note(1.6,y,9.2,'Tiempo estimado','Muñecos: 3 a 4 horas · Accesorios: 3 horas · Tapa: 2 horas · Cada escena: 2 a 3 horas · Armado final: 2 horas. A mano lleva el doble, pero queda igual de lindo.')

# materiales
newpage('Qué necesitás','Todo se consigue en una mercería o sale de tus retazos',outline='Materiales')
y=H-4.0
chip(1.6,y-0.2,'TELAS',PINK,2.4); y-=0.9
y=bullets(c,1.6,y,17.6,[
 '<b>Tapa y forro:</b> 50 cm de algodón rojo con lunares (afuera) y 50 cm de algodón liso (adentro).',
 '<b>Base de las 8 páginas:</b> 70 cm de lino o algodón grueso crudo.',
 '<b>Piel de los muñecos:</b> 25 × 40 cm de lino o algodón color piel.',
 '<b>Retazos para las escenas:</b> algodones rojos, verdes y crudos, vichy rojo y verde, florcitas, copos de nieve, corderoy marrón y bordó, felpa o toalla blanca. Con unos 2 m² alcanza; sirve la ropa vieja.',
 '<b>Fieltro</b> en verde, rojo, marrón, caramelo, amarillo, dorado, naranja, azul marino, celeste, negro y blanco.'],size=11)-0.2
chip(1.6,y-0.2,'OTROS MATERIALES',PINK,4.0); y-=0.9
y=bullets(c,1.6,y,17.6,[
 '<b>Entretela fusible doble faz:</b> 2 m. <b>Entretela termoadhesiva</b> para las páginas: 1,5 m. Entretela no tejida para dar cuerpo a la tapa.',
 '<b>Relleno</b> siliconado: 100 g. Hilos a tono; hilo de bordar rojo, verde, dorado y negro.',
 '<b>Cinta</b> de raso verde de 1 cm: 2 m. <b>Cordón</b> fino rojo, verde y marrón: 1 m en total. Cinta o hilo dorado: 40 cm.',
 '<b>Botones</b> de colores (8 chicos) y 2 botones marrones. Abrojo (velcro) de 30 cm, elástico fino, cola vinílica o cola para tela.',
 '<b>Marcador permanente</b> negro y de colores para escribir sobre tela (se fija con plancha).'],size=11)-0.2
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
y=box_note(1.6,y,17.8,'Los códigos','<b>TN</b> = tapa, <b>V</b> = carta a Papá Noel, <b>A</b> = árbol, <b>H</b> = chimenea, <b>S</b> = salita, <b>R</b> = regalos, <b>E</b> = reno, <b>Z</b> = trineo, <b>N</b> = noche de nieve, <b>X</b> = accesorios, <b>M</b> = muñecos.')
y=box_note(1.6,y,17.8,'Las líneas naranjas del mapa','En los mapas, las líneas naranjas punteadas no son piezas: son un <b>cordón</b> (guirnalda de luces, banderines) que se cose siguiendo la línea después de pegar las piezas.',col=SOFTPINK,edge=PINK)

tech_pages()
# técnicas de navidad
newpage('Técnicas de Navidad',None,outline='Técnicas de Navidad')
y=H-3.4
fig_label(1.6,y,'H · Carteles escritos con marcador')
yy=bullets(c,1.6,y-0.4,17.6,['Planchá entretela fusible en el revés del lienzo crudo y recortá el cartel por el molde.','Escribí con <b>marcador permanente</b> para tela. Practicá antes en un retazo; si querés, marcá las letras con lápiz muy suave.','Fijá la tinta planchando <b>2 minutos</b> por el revés, sin vapor. Después pegá el cartel y pespuntea el borde.'],size=10.5)
y=yy-0.3
fig_label(1.6,y,'I · Guirnalda de luces')
yy=bullets(c,1.6,y-0.4,17.6,['Cosé el cordón fino siguiendo la línea naranja, con puntadas largas (1 cm).','Pegá las bombitas colgando del cordón, con la punta hacia abajo, y pespuntea cada una.','Alternás colores: rojo, verde, amarillo, azul.'],size=10.5)
y=yy-0.3
fig_label(1.6,y,'J · Nieve de felpa')
yy=bullets(c,1.6,y-0.4,17.6,['La nieve es una tira ondulada de <b>felpa o toalla blanca</b>. Cortala con entretela fusible por el revés para que no se deshilache.','Pegala en el borde de abajo y pespuntea con una línea ondulada.'],size=10.5)
y=yy-0.3
fig_label(1.6,y,'K · Árbol con adornos')
yy=bullets(c,1.6,y-0.4,17.6,['Pegá el árbol y bordá una cinta dorada en diagonal con puntada pespunteada (o cosé cinta de 5 mm).','Cosé un botón chico en cada intersección. Si es para menores de 3 años, bordá círculos con hilo en vez de coser botones.'],size=10.5)
y=yy-0.3
fig_label(1.6,y,'L · Bolsillos con cierre de cinta')
bullets(c,1.6,y-0.4,17.6,['Los bolsillos «Christmas box» y de regalos se cosen en los costados y la base, con el borde de arriba doblado 1 cm.','Para que no se escape la estrella, cosé una cintita de 6 cm en el borde de arriba, atada con un moñito.'],size=10.5)
doll_section('Una nena y un nene de 15 cm para jugar',img='14-navidad-arbol-y-chimenea.jpg')

# accesorios
newpage('Los accesorios','Gorro, corona, medias, galletita y todo lo que se guarda en el libro',outline='Accesorios')
y=H-4.2
y=materials_table(y,ACCES)-0.4
y=box_note(1.6,y,17.8,'Cómo se usan','Los accesorios <b>no van cosidos a las páginas</b>: se guardan en el bolsillo de regalos y se llevan a cualquier escena. Podés agregar un trocito de <b>abrojo</b> donde quieras que se queden. Las medias se cuelgan con la presilla de la chimenea.')
newpage('Cómo se cosen los accesorios','Un paso a paso corto para cada uno',outline='Accesorios · paso a paso')
numbered(c,1.6,H-4.2,17.8,[
 '<b>Piezas con dos capas</b> (gorro, corona, medias, galletita, regalito, libro, suéter): enfrentá los derechos, cosé por la línea punteada dejando 2 cm abiertos, hacé cortecitos en las curvas, dalas vuelta y cerrá con puntada escondida.',
 '<b>Gorro de Papá Noel (X1 a X3):</b> cosé el lado largo del cono derecho contra derecho. Sin dar vuelta, cosé el puño blanco en el borde de abajo y doblalo hacia afuera. Cosé el pompón entre dos capas y rellenalo. Pegalo o coselo en la punta.',
 '<b>Corona verde (X4):</b> cortá dos piezas de tela. Cosé cinta verde de 25 cm en cada punta lateral, antes de coser el contorno. Dala vuelta, planchá y cosé a 3 mm. Se ata atrás de la cabeza del muñeco con un moñito.',
 '<b>Medias (X5 y X6):</b> cosé frente y dorso, dejando la boca de arriba abierta. Dalas vuelta, cosé el puño blanco por afuera y un trocito de cinta o abrojo para colgarlas.',
 '<b>Galletita de jengibre (X7):</b> bordá los ojitos y la boca con 2 nudos franceses y un punto atrás, y dos botoncitos con hilo verde o rojo. Cosé frente y dorso con punto ojal y rellená apenas.',
 '<b>Regalito (X8):</b> coserlo a máquina o a mano, rellenar apenas y atar un moñito de cinta por encima.',
 '<b>Libro de villancicos (X9):</b> bordá dos notitas musicales en la tapa y cosé los dos lados. La tapa de vichy y las hojas de lienzo van pegadas por el lomo.',
 '<b>Suéter (X10):</b> pegá un bolsillito de vichy en el frente, cosé frente y forro derecho contra derecho, dalo vuelta y cerrá. Se ata con una cinta o se cierra con abrojo atrás.'],size=10.5,gap=0.2)
pattern_pages('Accesorios',ACCES,outline='Moldes · Accesorios')

# tapa y escenas
ambiente('TN','La tapa del libro','Una casita nevada con ventana, puerta con corona y cartel de Feliz Navidad',
 'La tapa es lo primero que se ve. Se cose sobre un rectángulo de <b>algodón rojo con lunares de 41 × 23 cm</b>: la mitad derecha es la tapa y la mitad izquierda la contratapa.',
 ['Cordón fino de 25 cm para la guirnalda de luces. Marcador permanente negro y rojo.','Cinta de raso de 1 cm: 2 tiras de 40 cm para el cierre.','Un botón dorado para el picaporte y cinta roja para el moño de la corona.'],
 ['Cortá el rectángulo de la tapa (41 × 23 cm). La línea del medio, a 20,5 cm de cada lado, es el lomo.',
  'Pegá la nieve (TN1) en el borde de abajo, con entretela fusible, y pespuntea.',
  '<b>Ventana:</b> pegá el marco (TN2) y los cuatro vidrios (TN3). Pespuntea todo.',
  '<b>Puerta:</b> pegá la puerta (TN4) con el arco para arriba. Sobre ella, la corona (TN5) y el moño (TN6). Cosé el botón dorado como picaporte.',
  '<b>Cartel:</b> escribí «Feliz Navidad» en el cartel (TN7) con marcador (técnica H). Pegá el poste (TN8) y, arriba, el cartel.',
  '<b>Luces:</b> cosé el cordón por la línea naranja y pegá las seis bombitas (TN9) colgando (técnica I).',
  'Dejá la tapa a un lado: se une con el forro en el armado final.'],TAPA,mp=MAP_NA,lomo='L',
 note=('Ojo con el margen','En la tapa, las medidas del mapa se cuentan desde el borde <b>derecho</b> de la tapa, sin contar el lomo.'))
ambiente('V','Carta a Papá Noel','Un sobre-bolsillo donde guardar la carta y la tarjeta',
 'La primera página es el sobre de la carta: un <b>bolsillo grande</b> con una tarjeta para Papá Noel, un sello y hojitas de acebo. Adentro se guarda lo que escribas.',
 ['Marcador negro para la dirección. Hilo de bordar rojo y verde.',PS_L],
 ['Preparás la página (ver arriba).',
  '<b>Sobre (V1):</b> doblá 1 cm el borde de arriba y cosé. Ubicalo como indica el mapa y pespuntea por los costados y la base, dejando <b>arriba libre</b>.',
  'Pegá la solapa (V7) y la cenefa (V6) sobre el borde de arriba. Pespuntea.',
  'Escribí en la tarjeta (V2): «Para Papá Noel — Polo Norte» y pegala en el frente del sobre (técnica H).',
  'Pegá el sello (V3), las hojas (V4) y las bayas (V5) como un ramito de acebo.',
  'Guardá una carta de papel o lienzo y probá que entre.',
  'Repasá que ningún borde esté levantado.'],CARTA,mp=MAP_NA,lomo='L')
ambiente('A','Árbol de Navidad','Un árbol con estrella, ventana nevada y banderines',
 'El árbol es el centro del libro: tres pisos de tela verde, una estrella dorada y una maceta de vichy. A la izquierda, una ventana con vidrios celestes, y un bolsillo donde vive la estrella del árbol.',
 ['Cinta dorada de 40 cm. Botones de colores (6). Cordón fino de 20 cm para los banderines.',PS_R],
 ['Preparás la página (ver arriba).',
  'Pegá el marco (A1) y los cuatro vidrios (A2) de la ventana. Pespuntea.',
  '<b>Árbol:</b> pegá el tronco (A4) y la maceta (A5), y encima el árbol (A3) (técnica K).',
  'Bordá o pegá la cinta dorada en diagonal sobre el árbol y cosé los botones.',
  'Pegá la estrella (A6) en la punta del árbol.',
  '<b>Banderines:</b> cosé el cordón por la línea naranja y pegá los tres banderines (A7) colgando (técnica I).',
  '<b>Bolsillo (A8):</b> cosé los costados y la base, dejando arriba libre. Guardá la estrella.'],ARBOL,mp=MAP_NA,lomo='R')
ambiente('H','Chimenea','Una chimenea de ladrillos con fuego y medias colgadas',
 'La chimenea es la escena más cálida: ladrillos de fieltro, un fuego de dos llamas, troncos, una guirnalda de hojas y luces arriba. Las medias del libro se cuelgan de la repisa.',
 ['Cordón fino de 25 cm. Cinta roja de 8 cm para las presillas.',PS_L],
 ['Preparás la página (ver arriba).',
  'Pegá el cuerpo (H1) y, adentro, el hueco del hogar (H2). Pegá la base (H6) debajo.',
  'Pegá los ladrillitos (H10) y los troncos (H7). Después las dos llamas, la chica sobre la grande (H3 y H4).',
  'Pegá la repisa (H5). Encima, la guirnalda de hojas (H8) y las bayas (H9).',
  'Cosé las dos presillas (H11) de cinta colgando de la repisa.',
  '<b>Luces:</b> cosé el cordón por la línea naranja y pegá las bombitas (H12) (técnica I).',
  'Colgá las medias de las presillas.'],CHIMENEA,mp=MAP_NA,lomo='L')
ambiente('S','Salita','Un sillón, alfombra, cuadro y una mesita con vela',
 'La salita es el rincón para descansar: un sillón rojo con almohadón, una alfombra de vichy, un cuadro con flor de Pascua y una mesita con vela.',
 ['Hilo de bordar rojo y verde para la flor del cuadro.',PS_R],
 ['Preparás la página (ver arriba).',
  'Pegá la alfombra (S1). Encima, el asiento (S3) y el respaldo (S2) del sillón. Pegá el almohadón (S4).',
  'Bordá una flor de Pascua en la lámina (S6) y pegala dentro del marco (S5).',
  'Pegá las patas (S8) y la tapa de la mesita (S7).',
  'Pegá la vela (S9) y, arriba, la llama (S10). Pespuntea todo.',
  'Sentá a la muñeca en el sillón.',
  'Repasá que no haya bordes levantados.'],SALITA,mp=MAP_NA,lomo='R')
ambiente('R','Regalos','Una pila de regalos con moños y un bolsillo para guardar',
 'La pila de regalos es una página para jugar y para guardar: tres regalos de tela con moños, etiquetas y un bolsillo oval donde se esconden los accesorios.',
 ['Cintas finas o fieltro para los tres moñitos. Hilo de bordar dorado.',PS_L],
 ['Preparás la página (ver arriba).',
  '<b>Bolsillo (R1):</b> doblá 1 cm el borde de arriba y cosé. Pespuntea por los costados y la base, dejando <b>arriba libre</b>.',
  'Pegá los tres regalos (R2, R3 y R4), uno sobre otro, como indica el mapa.',
  'Pegá los moñitos (R5) y la estrellita (R6) arriba.',
  'Pegá las etiquetas (R8) y escribí nombres con marcador.',
  '<b>Bolsillo «Christmas box» (R7):</b> cosé los costados y la base, dejando arriba libre.',
  'Guardá los accesorios y probá que entren.'],REGALOS,mp=MAP_NA,lomo='L')
ambiente('E','Reno','Un reno con collar verde, nariz roja y cartel del Polo Norte',
 'El reno espera atado al trineo. Tiene cuerpo, cuello y cabeza de fieltro, cuernos de retazo floreado, una nariz roja y un cartelito del Polo Norte.',
 ['Cordón fino marrón de 30 cm para las riendas. Botón rojo (opcional) para la nariz.',PS_R],
 ['Preparás la página (ver arriba).',
  'Pegá las cuatro patas (E4) y el cuerpo (E1) encima.',
  'Pegá el cuello (E2) y la cabeza (E3). Sumá la oreja (E6) y la nariz roja (E7).',
  'Pegá los cuernos (E5) por detrás de la cabeza y el collar (E8) en el cuello.',
  'Pegá el poste (E10) y el cartel (E9) y escribí «Polo Norte» con marcador (técnica H).',
  'Pegá la nieve (E11) en el borde de abajo.',
  'Las riendas llegan hasta el lomo y se continúan en la página del trineo.'],RENO,mp=MAP_NA,lomo='R',
 note=('Ojo con el lomo','Las riendas no cruzan el lomo: se cosen en cada página hasta 1 cm del borde y se ven completas cuando el libro está abierto.'))
ambiente('Z','Trineo','Papá Noel en su trineo con el saco de regalos',
 'Papá Noel viaja en un trineo verde con copos, con su saco de regalos atado con un moño. Es la escena más completa: tomate tu tiempo.',
 ['Cordón fino marrón de 30 cm para las riendas. Cinta verde de 15 cm para el moño del saco.',PS_L],
 ['Preparás la página (ver arriba).',
  'Pegá el patín (Z2) y, arriba, el trineo (Z1).',
  'Pegá el cuerpo de Papá Noel (Z3) apoyado dentro del trineo, con la cabeza (Z4) arriba.',
  'Pegá la barba (Z7), el gorro (Z5) y el pompón (Z6).',
  'Pegá el brazo (Z8) y el guante (Z9) estirado hacia el reno.',
  'Pegá el saco (Z10) y atá el moño (Z11).',
  'Pegá la nieve (Z12) y cosé las riendas desde el guante hasta el lomo.'],TRINEO,mp=MAP_NA,lomo='L')
ambiente('N','Noche de nieve','Un muñeco de nieve, pinos y un cielo con estrellas',
 'La última escena es una noche tranquila: un muñeco de nieve con bufanda, dos pinos y un cielo con estrellas y luna.',
 ['Dos botones negros chicos para los ojos y tres para el cuerpo.',PS_R],
 ['Preparás la página (ver arriba).',
  'Pegá la nieve (N11) en el borde de abajo.',
  'Pegá el muñeco: la base (N1), el cuerpo (N2) y la cabeza (N3).',
  'Pegá el sombrero (N4 y N5), la bufanda (N6) y la zanahoria (N7). Cosé los botones y los ojos.',
  'Pegá los dos pinos (N8).',
  'Pegá la luna (N10) y las estrellas (N9). Pespuntea todo.',
  'Poné a los muñecos de pie al lado del muñeco de nieve.'],NIEVE,mp=MAP_NA,lomo='R')

# armado
newpage('Armado final','Se unen las cuatro hojas y la tapa',outline='Armado final')
y=H-4.0
y=text(c,1.6,y,17.8,'Ya tenés la tapa, las 8 páginas, los accesorios y los muñecos. Falta darle forma de libro. Antes de empezar, revisá que todos los apliques estén bien pegados.',size=12)-0.3
y=numbered(c,1.6,y,17.8,[
 '<b>Hojas:</b> unís las páginas de a dos: <b>hoja 1 = carta + árbol</b>, <b>hoja 2 = chimenea + salita</b>, <b>hoja 3 = regalos + reno</b>, <b>hoja 4 = trineo + noche de nieve</b>.',
 'Enfrentá los derechos (con las escenas hacia adentro). Girá el dorso como si pasaras una página, así los dos lomos quedan juntos. Alfilerá y cosé los cuatro lados a 0,5 cm, dejando 6 cm abierto en el borde de abajo (nunca del lado del lomo).',
 'Cortá las esquinas, dalas vuelta con cuidado, planchá y cerrá la abertura con puntada escondida. Pespuntea todo el borde a 2 mm.',
 '<b>Tapa:</b> cortá el forro (41 × 23 cm). Poné las cintas de cierre en el medio de los bordes derecho e izquierdo de la tapa, apuntando hacia adentro.',
 'Poné el forro sobre la tapa con los derechos enfrentados, alfilerá y cosé todo el contorno, dejando 8 cm abierto abajo. Dalo vuelta, planchá y cerrá la abertura.',
 '<b>Unir el libro:</b> poné las hojas 1 a 4 una sobre otra, con el lomo de 1 cm hacia la izquierda, y centralas sobre la línea del medio de la tapa.',
 'Cosé sobre la línea del lomo, atravesando todo. Son cuatro hojas: usá aguja para jean (90/14) y cosé despacio, o cosé a mano con punto atrás y hilo doble.',
 'Cerrá el libro y atá las cintas con un moño. Guardá los accesorios en el bolsillo de regalos.',
 '<b>Bolsa para guardar el libro (opcional):</b> cortá un rectángulo de 26 × 30 cm de algodón rojo con lunares. Doblalo por el medio (derecho con derecho), cosé los costados, hacé una jareta de 2 cm arriba y pasá un cordón de 70 cm. El libro entra justo.'],size=10.5,gap=0.17)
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
