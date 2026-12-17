import sys,os
os.environ['OUT']='../casita-de-munecas-de-tela-patron.pdf'
os.environ['TITLE']='Casita de Muñecas de Tela · Patrón paso a paso'
os.environ['BOOK']='Casita de Muñecas'
sys.path.insert(0,'.')
from common import *
# ======================================================================
# 1. PORTADA
# ======================================================================
newpage(outline='Portada')
c.setFillColor(BLUE); c.rect(0,P(H-7.6),P(W),P(7.6),stroke=0,fill=1)
c.setFillColor(HexColor('#f6dfe5')); c.setFont('TB',11); c.drawCentredString(P(W/2),P(H-1.8),'COLECCIÓN DE CUENTOS DE TELA  ·  LIBRO 1')
c.setFillColor(white); c.setFont('H',38); c.drawCentredString(P(W/2),P(H-4.0),'Casita de Muñecas')
c.drawCentredString(P(W/2),P(H-5.6),'de Tela')
c.setFont('T',13.5); c.drawCentredString(P(W/2),P(H-6.8),'Un libro para coser, jugar y regalar · con muñeca nena y muñeco nene')
c.drawImage(ImageReader(IMG+'04-casita-tapa-con-munecos.jpg'),P(4.2),P(5.6),P(12.6),P(12.6),preserveAspectRatio=True)
c.setFillColor(INK); c.setFont('H',15); c.drawCentredString(P(W/2),P(4.3),'Patrón paso a paso con moldes a tamaño real')
c.setFillColor(GREY); c.setFont('T',11); c.drawCentredString(P(W/2),P(3.5),'Se cose a máquina, a mano o se pega · Para imprimir en A4 o Carta')
c.setFillColor(PINK); c.setFont('TB',13); c.drawCentredString(P(W/2),P(2.4),'Mundo Pequeños')
footer()

# ======================================================================
# 2. BIENVENIDA
# ======================================================================
newpage('¡Bienvenida!','Qué vas a hacer y cómo recorrer este libro',outline='Bienvenida')
y=H-4.0
y=text(c,1.6,y,17.8,'Gracias por elegir este patrón. Con él vas a coser un <b>libro de tela con una casita de muñecas</b> adentro: una tapa con puerta y ventana, seis ambientes para jugar (dormitorio, baño, living, comedor, cuarto de hobbies y placard) y <b>dos muñecos</b> que se visten y se duermen en su camita.',size=12.5)-0.4
y=text(c,1.6,y,17.8,'Está pensado para que lo puedas hacer aunque nunca hayas cosido un libro de tela. Cada pieza tiene su molde, cada ambiente tiene su mapa y cada paso está explicado con palabras simples. Andá de a poco: un ambiente por tarde es un buen ritmo.',size=12.5)-0.5
c.drawImage(ImageReader(IMG+'05-casita-exterior-abierta.jpg'),P(11.3),P(11.0),P(8.4),P(8.4),preserveAspectRatio=True)
c.drawImage(ImageReader(IMG+'06-casita-interior-habitaciones.jpg'),P(11.3),P(2.4),P(8.4),P(8.4),preserveAspectRatio=True)
y0=y
chip(1.6,y0-0.5,'LO QUE VAS A TENER AL FINAL',PINK,6.6)
y=y0-1.2
y=bullets(c,1.6,y,9.2,['Un libro de <b>20 × 22 cm</b> que se cierra con una cinta.','Tapa con puerta arqueada, ventana de 4 vidrios y maceta.','<b>6 ambientes</b> con muebles y detalles de tela.','Una <b>muñeca nena</b> y un <b>muñeco nene</b> de 15 cm, con ropita.'],size=11.5)-0.3
chip(1.6,y-0.2,'CÓMO USAR ESTE LIBRO',BLUE,4.8)
y-=1.0
y=bullets(c,1.6,y,9.2,['<b>Páginas 4 a 6:</b> materiales, impresión y técnicas.','<b>Muñecos:</b> se cosen primero (así los probás en cada ambiente).','<b>Tapa y ambientes:</b> lista de piezas, moldes, mapa y paso a paso.','<b>Armado final:</b> unir todo y cerrar el libro.'],size=11.5)-0.3
box_note(1.6,y,9.2,'Tiempo estimado','Muñecos: 3 a 4 horas · Tapa: 2 horas · Cada ambiente: 2 a 3 horas · Armado final: 2 horas. Con máquina es más rápido; a mano lleva el doble, pero queda igual de lindo.')

# ======================================================================
# 3. MATERIALES
# ======================================================================
newpage('Qué necesitás','Todo se consigue en una mercería o sale de tus retazos y ropa vieja',outline='Materiales')
y=H-4.0
chip(1.6,y-0.2,'TELAS',PINK,2.4); y-=0.9
y=bullets(c,1.6,y,17.6,[
 '<b>Tapa y forro:</b> 50 cm de lino o algodón grueso (para afuera) y 50 cm de algodón liso (para adentro).',
 '<b>Base de las 6 páginas:</b> 50 cm de lino o algodón grueso, en crudo, beige o rosa suave (podés mezclar colores).',
 '<b>Piel de los muñecos:</b> 25 × 40 cm de lino o algodón color piel.',
 '<b>Retazos para los muebles:</b> algodones estampados (florcitas, lunares, vichy, rayas), jean o gabardina, corderoy, felpa o toalla, voile liviano. Con unos 1,5 m² en total alcanza; sirve la ropa vieja.',
 '<b>Fieltro</b> en verde, marrón, mostaza, beige, celeste y rojo (una plancha de cada uno).'],size=11)-0.2
chip(1.6,y-0.2,'OTROS MATERIALES',PINK,4.0); y-=0.9
y=bullets(c,1.6,y,17.6,[
 '<b>Entretela fusible doble faz</b> (la que se pega con plancha): 1,5 m.',
 '<b>Entretela termoadhesiva</b> o guata fina para darle cuerpo a las páginas: 1,2 m.',
 '<b>Relleno</b> siliconado: 100 g. Hilo del color de cada tela y hilo de bordar (marrón y negro).',
 '<b>Cinta</b> de raso de 1 cm: 1 m (cierre del libro y moños). <b>Cordón</b> fino: 30 cm. <b>Puntilla</b> de algodón: 30 cm.',
 '<b>Botones</b> (8 chicos y 1 mediano), abrojo (velcro) de 20 cm, cola vinílica o cola para tela.'],size=11)-0.2
chip(1.6,y-0.2,'HERRAMIENTAS',PINK,3.3); y-=0.9
y=bullets(c,1.6,y,17.6,[
 'Tijera para tela y tijera chica, alfileres, agujas, regla, lápiz o tiza para tela.',
 'Plancha, un palito de brochette (para dar vuelta las partes finitas) y pinzas o broches.',
 '<b>Máquina de coser</b>: ayuda, pero no es obligatoria. Toda la casita se puede coser a mano con punto atrás.'],size=11)-0.3
box_note(1.6,y,17.8,'Un consejo antes de comprar','Si recién empezás, comprá primero lo básico (tela de base, entretela, fieltro y relleno) y usá retazos para los muebles. Así probás sin gastar de más, y cada mueble puede tener la tela que tengas en casa.',col=SOFTPINK,edge=PINK)

# ======================================================================
# 4. IMPRESIÓN
# ======================================================================
newpage('Cómo imprimir y usar los moldes',None,outline='Impresión',check=True)
y=H-3.2
y=numbered(c,1.6,y,14.8,[
 'Abrí el PDF y elegí <b>Imprimir</b>. En «Escala» marcá <b>«Tamaño real» o «100 %»</b>. No uses «Ajustar a página».',
 'Imprimí una sola hoja y <b>medí el cuadrado de 3 cm</b> que está arriba a la derecha. Si mide 3 cm justos, seguí; si no, revisá la escala.',
 'Servís en <b>A4 o Carta</b>: los moldes entran en ambos tamaños, sin tocar los bordes.',
 'Recortá cada molde por la línea negra. Los moldes <b>«con margen»</b> ya incluyen 0,5 cm para la costura (línea punteada). Los <b>«sin margen»</b> se cortan justo por la línea y se pegan.',
 'Pasá el molde a la tela con lápiz o tiza. Si la pieza es de las lisas, podés calcar sobre el papel de la entretela.'],size=11.5)-0.3
y=box_note(1.6,y,17.8,'Los códigos','Cada molde tiene un código: <b>M</b> = muñecos, <b>T</b> = tapa, <b>D</b> = dormitorio, <b>B</b> = baño, <b>L</b> = living, <b>C</b> = comedor, <b>H</b> = hobbies, <b>P</b> = placard. El mismo código aparece en la lista de piezas, en el mapa y en el paso a paso.')
y=box_note(1.6,y,17.8,'Cantidades','Debajo de cada molde dice «Cortá 2» o «Cortá 4». Eso significa cuántas piezas necesitás de esa forma. Si una pieza es simétrica, dala vuelta para cortar la segunda.',col=SOFTPINK,edge=PINK)


tech_pages()
doll_section('Una nena y un nene de 15 cm para vivir en la casita')
PAGE_SETUP_R=PAGE_SETUP.replace('1,5 cm a la izquierda','1,5 cm a la derecha')
ambiente('T','La tapa de la casita','Puerta arqueada, ventana de cuatro vidrios y una maceta',
 'La tapa es lo primero que ve quien recibe tu libro, así que está pensada para que se vea linda y sea simple. Se cose sobre un rectángulo de <b>lino o algodón grueso de 41 × 23 cm</b>: la mitad derecha es la tapa y la mitad izquierda es la contratapa.',
 ['Tela de la tapa (afuera): 41 × 23 cm, con entretela termoadhesiva por el revés.','Un botón mediano para la perilla de la puerta.','Cinta de raso de 1 cm: 2 tiras de 30 cm para el cierre.'],
 ['Cortá el rectángulo de la tapa (41 × 23 cm). Marcá la línea del lomo: es la línea del medio, a 20,5 cm de cada lado.',
  'Cortá las piezas T1 a T5 siguiendo los moldes (todas se pegan con entretela fusible: técnica A).',
  'Sobre la mitad derecha, <b>ubicá las piezas</b> como indica el mapa (las reglas empiezan en el borde derecho de la tapa, 0,5 cm hacia adentro del borde).',
  'Pegá con la plancha el marco de la ventana (T1) y encima los cuatro vidrios (T2), separados 0,6 cm. Pegá la puerta (T3), la maceta (T4) y las tres hojas (T5).',
  'Pespuntea todos los bordes a 2 mm (técnica B). En la puerta, usá hilo de otro color para que se vea el detalle.',
  'Cosé el botón en la puerta, a 1,5 cm del borde derecho y a media altura.',
  'Dejá la tapa a un lado: se une con el forro recién en el armado final.'],TAPA,
 note=('Ojo con el margen','Las medidas del mapa de la tapa se cuentan desde el borde <b>derecho</b> de la tapa, sin contar el lomo.'),lomo='L')
ambiente('D','Dormitorio','Una camita-bolsillo para que la muñeca duerma tapadita',
 'Acá duerme la muñeca. La camita tiene un <b>bolsillo</b> en el que se mete el cuerpo, y la almohada y la cabecera se ven como en una cama de verdad.',
 ['Puntilla de algodón de 20 cm (opcional, para decorar el borde de arriba).','Hilo de bordar para la ramita y un botón para cada cajón.',PAGE_SETUP.replace('<b>','<b>')],
 ['Preparás la página (ver arriba): rectángulo de 22 × 23 cm con entretela y marcado de 20 × 22 cm.',
  'Pegá y pespuntea la cabecera (D1) y la cómoda (D4), con los cajones (D5), las patas (D6) y el florero (D7).',
  'Pegá la ramita (D8), la cajita (D9), el estante (D10) y los tres libritos (D11). Pespuntea.',
  '<b>Almohada:</b> cosé las dos piezas D2 derechos enfrentados, dejá 2 cm abierto, dala vuelta, rellená y cerrá con puntada escondida. Cosela sobre la cabecera, un poquito inclinada.',
  '<b>Frazada-bolsillo (D3):</b> doblá 1 cm de margen en el borde de arriba y cosé. Ubicala sobre la cabecera como indica el mapa y pespuntea por los dos costados y la base, <b>dejando arriba libre</b> (técnica G).',
  'Cosé un botón en cada cajón de la cómoda.',
  'Probá si la muñeca entra en el bolsillo: tiene que quedar con la cabeza y los hombros afuera, apoyada en la almohada.'],DORM,lomo='L')
ambiente('B','Baño','Bañera con patitas, cortina liviana y una alfombrita',
 'El baño tiene una <b>bañera con patas</b>, una cortina que se corre y una toalla suave. La cortina de voile queda detrás de la bañera, colgada de un cordón.',
 ['Cordón o palito de 12 cm para la barra de la cortina.','Hilo de coser a tono. Toalla de felpa o polar chiquita.',PAGE_SETUP_R],
 ['Preparás la página (ver arriba).',
  'Pegá la bañera (B1) con las patas (B2) y pespuntea. Pegá las dos hojas largas (B8).',
  '<b>Cortina (B3):</b> doblá 1 cm el borde de arriba, cosé y pasá el cordón por el hueco, frunciendo la tela hasta que mida 7 cm de ancho. Cosé los extremos del cordón a la página.',
  '<b>Toalla (B4):</b> pegala sobre la bañera. Pespuntea solo el borde de abajo y dejá el resto suelto, así se puede levantar.',
  '<b>Alfombra (B5):</b> cosé las dos piezas derechos enfrentados, dejá 3 cm abierto, dala vuelta, planchá y cerrá a mano. Cosela sobre la página.',
  '<b>Bolsa (B6 y B7):</b> cosé las dos piezas por los costados y la base, dala vuelta, doblá el borde de arriba 1 cm y pegá el asa por dentro. Pegá la bolsa con abrojo.',
  'Repasá que ningún borde de aplique se esté levantando.'],BANO,lomo='R')
ambiente('L','Living','Un sillón mullido, una ventana con cortinas y una lámpara de pie',
 'El living es el ambiente más «de casa»: el sillón se arma con cuatro piezas y las cortinas se atan con un lazo para dejar ver la ventana.',
 ['Relleno para el cojín.','Hilo de bordar para una costura decorativa en el sillón.',PAGE_SETUP],
 ['Preparás la página (ver arriba).',
  'Pegá la ventana: marco (L1) y los 4 vidrios (L2). Pespuntea.',
  'Pegá las cortinas (L3) con la punta hacia arriba, de modo que caigan a los costados de la ventana. Pegá los lazos (L4) a media altura y pespunteá.',
  '<b>Sillón:</b> pegá primero el respaldo (L5) y las patas (L9). Después pegá los brazos (L6) a los costados y el asiento (L7) abajo, y pespuntea cada pieza.',
  '<b>Cojín (L8):</b> cosé las dos piezas derechos enfrentados, dejá 2 cm abierto, dalo vuelta, rellená y cerrá. Cosé el cojín en el sillón con unas pocas puntadas, así se mueve.',
  '<b>Lámpara:</b> pegá la base (L12), el pie (L11) y la pantalla (L10). Pespuntea.',
  'Probá sentar a la muñeca en el sillón.'],LIVING,lomo='L')
ambiente('C','Comedor','Mesa con mantel, dos sillas y un libro para leer',
 'En el comedor siempre hay algo para hacer: tomar el té, leer un cuento o dibujar. La mesa lleva un mantel que cae por los costados.',
 ['Hilo de bordar para la ramita del cuadro.',PAGE_SETUP_R],
 ['Preparás la página (ver arriba).',
  'Pegá la mesa con mantel (C1) y las patas (C2). Pespuntea.',
  'Pegá las sillas: respaldo (C3), asiento (C4) y patas (C5). Hacé dos sillas iguales, enfrentadas.',
  '<b>Libro (C6):</b> cosé las dos piezas derechos enfrentados, dejá 2 cm abierto, dalo vuelta y cerrá. Pegalo sobre la mesa con unas puntadas del lado del lomo.',
  'Pegá el marco del cuadro (C7) y la lámina (C8); bordá una ramita en la lámina antes de pegarla.',
  'Pegá los platos (C9) sobre la mesa y la pantalla colgante (C10). Pespuntea todos.',
  'Revisá que la muñeca entre sentada en la silla.'],COMEDOR,lomo='R')
ambiente('H','Cuarto de hobbies','Caballete, canasta con ovillos y banderines',
 'Este cuarto es para las cosas que más nos gustan hacer: pintar, tejer y jugar. Tiene un <b>caballete con su pintura</b>, una canasta con ovillos y una guirnalda de banderines.',
 ['Hilo de lana o de bordar de colores (ovillos).','Cordón de 20 cm para la guirnalda.',PAGE_SETUP],
 ['Preparás la página (ver arriba).',
  'Pegá las patas (H3) y el travesaño (H4); sobre ellos, el lienzo (H1) y la pintura (H2) (bordá o pintá la pintura antes de pegarla).',
  'Pegá el estante (H7) y los tres frascos (H8).',
  'Pegá la canasta (H5) y, encima, los tres ovillos (H6) levemente superpuestos. Pespuntea.',
  'Pegá las dos pelotas (H10) y los banderines (H9) colgados del cordón arriba.',
  'Cosé el cordón de los banderines a la página, por los extremos.',
  'Pespuntea todos los bordes.'],HOBBIES,lomo='L')
ambiente('P','Placard','Un armario de verdad, con puertas que se abren',
 'El placard tiene <b>dos puertas que se abren</b>, percheros para colgar la ropa de los muñecos y un cajón. Es el ambiente que más les gusta a quienes juegan: pueden cambiar a la muñeca todas las veces que quieran.',
 ['Abrojo (velcro) de 10 cm para colgar la ropa.','Botones chicos para las puertas. Los vestiditos y remeras de los muñecos (moldes M6 a M9) para colgar.',PAGE_SETUP_R],
 ['Preparás la página (ver arriba).',
  'Pegá el interior del placard (P1) sobre la página y pespuntea.',
  '<b>Puertas:</b> cosé de a dos las piezas P2 con derechos enfrentados, dejando abierto solo el lado del medio (el que va hacia el centro). Dalas vuelta, planchá y pespuntea.',
  'Cosé cada puerta a la página por el borde exterior, con una costura de 0,5 cm, para que abra como una puerta. Agregales un botón.',
  'Pegá las tres perchas (P3) dentro del placard, con abrojo en la punta para colgar ropita.',
  'Pegá el cajón (P4) en la base y cosele un botón.',
  'Pegá los zapatitos (P5) en la base del placard.'],PLACARD,lomo='R')

# ======================================================================
# 9. ARMADO FINAL
# ======================================================================
newpage('Armado final','Se unen las tres hojas y la tapa: es la parte más linda',outline='Armado final')
y=H-4.0
y=text(c,1.6,y,17.8,'Ya tenés la tapa, los 6 ambientes y los muñecos. Falta darle forma de libro. Antes de empezar, revisá que todos los apliques estén bien pegados.',size=12)-0.3
y=numbered(c,1.6,y,17.8,[
 '<b>Hojas:</b> unís las páginas de a dos: <b>hoja 1 = dormitorio + baño</b>, <b>hoja 2 = living + comedor</b>, <b>hoja 3 = hobbies + placard</b>. Enfrentá los derechos (con los ambientes hacia adentro), alfilerá y cosé los cuatro lados a 0,5 cm, dejando 6 cm abierto en el borde de abajo (nunca del lado del lomo). Para enfrentar frente y dorso, girá el dorso como si pasaras una página: así los dos lomos quedan juntos.',
 'Cortá las esquinas, dalas vuelta con cuidado, planchá y cerrá la abertura con puntada escondida. Pespuntea todo el borde a 2 mm.',
 '<b>Tapa:</b> cortá el forro (41 × 23 cm). Poné la cinta de cierre (30 cm) en el medio del borde derecho de la tapa, apuntando hacia adentro, y la otra en el borde izquierdo.',
 'Poné el forro sobre la tapa con los derechos enfrentados, alfilerá y cosé todo el contorno, dejando 8 cm abierto abajo. Dalo vuelta, planchá y cerrá la abertura.',
 '<b>Unir el libro:</b> poné las hojas 1, 2 y 3 una sobre otra, con el lomo de 1 cm hacia la izquierda, y centralas sobre la línea del medio de la tapa (el lomo del libro).',
 'Cosé de arriba hacia abajo, sobre la línea del lomo, atravesando todo. Si tu máquina no pasa, cosé a mano con punto atrás y hilo doble: queda aún más firme.',
 'Cerrá el libro y atá las cintas con un moño. Poné los muñecos adentro: ¡listo!'],size=10.5,gap=0.17)
box_note(1.6,y-0.2,17.8,'Si te quedan dudas','Con paciencia todo se arregla: si un aplique se despega, volvé a planchar; si una costura queda mal, descosé y repetí. Las piezas tienen margen suficiente.',col=SOFTPINK,edge=PINK)

# ======================================================================
# 10. VENDER Y CUIDADOS
# ======================================================================
newpage('Cuidados, usos y licencia',None,outline='Cuidados y licencia')
y=H-3.2
chip(1.6,y-0.2,'CUIDADOS Y SEGURIDAD',BLUE,5.2); y-=0.9
y=bullets(c,1.6,y,17.6,['Lavado a mano en agua fría y secado a la sombra. Evitá el centrifugado fuerte.','Los muñecos y las piezas chicas (botones, ovillos) <b>no son aptos para menores de 3 años</b> sin supervisión. Para esa edad, bordá los ojos y no uses botones.','Si vas a regalarlo a un bebé, reemplazá los botones por apliques bordados.'],size=11)-0.3
chip(1.6,y-0.2,'PODÉS VENDER LO QUE COSAS',PINK,5.8); y-=1.0
y=bullets(c,1.6,y,17.6,['Podés <b>coser y vender</b> los libros y muñecos que hagas con este patrón, en ferias, redes y tu propia tienda.','Si lo vendés, podés usar las fotos de tus propias piezas. Nos encantaría que cuentes que está hecho con el patrón de Mundo Pequeños.','Mirá el bono de <b>etiquetas y tarjetas</b> de la colección: sirve para presentar tu producto como una tienda.'],size=11)-0.3
chip(1.6,y-0.2,'LO QUE NO ESTÁ PERMITIDO',BLUE,5.4); y-=1.0
y=bullets(c,1.6,y,17.6,['Compartir, reenviar, subir o revender este PDF o sus moldes, ni en parte ni completos.','Vender el patrón o copiarlo y presentarlo como propio.'],size=11)-0.3
box_note(1.6,y,17.8,'Mundo Pequeños','© Mundo Pequeños. Todos los derechos reservados. Patrón diseñado para uso personal y para la venta de piezas cosidas a mano. Las imágenes de este libro son ilustraciones de referencia: tu casita puede verse un poco distinta según las telas que uses, y eso la hace única.',col=SOFTPINK,edge=PINK)
y-=3.4
c.setFillColor(BLUE); c.setFont('H',20); c.drawCentredString(P(W/2),P(5.5),'¡Gracias por coser con nosotras!')
c.setFillColor(GREY); c.setFont('T',11); c.drawCentredString(P(W/2),P(4.7),'Contanos cómo te quedó: Mundo Pequeños en Facebook')
c.showPage(); c.save()
print('pages',pg[0])
