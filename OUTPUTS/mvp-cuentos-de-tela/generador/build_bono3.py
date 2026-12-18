import os,sys
os.environ['OUT']='../bonos/bono-3-version-a-mano-sin-maquina.pdf'
os.environ['TITLE']='Bono 3 · Versión a mano, sin máquina'
os.environ['BOOK']='Bono 3'
sys.path.insert(0,'.')
from bonos_lib import *

portada('COLECCIÓN DE CUENTOS DE TELA  ·  BONO 3','Versión a mano','sin máquina','Todo el libro se puede coser a mano, o casi pegar','19-bono3-a-mano-sin-maquina.jpg')

newpage('¡Se puede, y queda igual de lindo!','Cómo hacer los 4 libros sin máquina de coser',outline='Bienvenida')
y=H-4.0
y=text(c,1.6,y,17.8,'La máquina ayuda, pero <b>no hace falta</b>. Los libros de la colección están pensados con apliques pegados con entretela y costuras simples, así que casi todo se puede hacer a mano. Este bono te explica qué cambia y cómo organizarte.',size=12.5)-0.4
chip(1.6,y-0.2,'LO QUE SE PEGA Y LO QUE SE COSE',PINK,7.6); y-=1.0
y=bullets(c,1.6,y,17.6,[
 '<b>Se pega (sin coser):</b> todos los apliques de las escenas, con entretela fusible doble faz y plancha.',
 '<b>Se cose a mano:</b> el borde de cada hoja, la tapa con el forro, la unión del lomo, y las piezas rellenas (muñecos y accesorios).',
 '<b>Sin dobladillos ni dar vuelta:</b> también podés coser pieza sobre pieza, con los derechos hacia afuera y los bordes a la vista (hay una página para eso).',
 '<b>Pespuntes decorativos</b> (a 2 mm del borde de cada aplique): opcionales a mano. Para que no se despeguen, usá cola para tela además de la plancha.'],size=11.5)-0.4
chip(1.6,y-0.2,'CUÁNTO TARDA',BLUE,3.6); y-=1.0
y=text(c,1.6,y,17.6,'A mano lleva más o menos <b>el doble</b> de tiempo que a máquina. Una escena pasa de 2 horas a unas 4. Si cosés una por semana, en un mes tenés un libro.',size=11.5)-0.4
box_note(1.6,y,17.8,'Lo bueno de coser a mano','Cosés mirando una serie, en el sillón, sin ruido. La mayoría de los libros se terminan mucho más tranquilos a mano.',col=SOFTPINK,edge=PINK)

newpage('Tu kit para coser a mano',None,outline='Kit')
y=H-3.4
chip(1.6,y-0.2,'LO QUE NECESITÁS',PINK,5.2); y-=1.0
y=bullets(c,1.6,y,17.6,[
 '<b>Agujas:</b> de coser a mano medianas para tela común (número 7 o 8), y de bordar (con ojo más grande) para el hilo de bordar y el relleno.',
 '<b>Hilo:</b> de coser a tono, mejor si es de poliéster mercerizado. Para la unión del lomo usá hilo <b>doble</b> o hilo de bordar de 6 hebras.',
 '<b>Dedal:</b> te salva el dedo en el lomo, donde atravesás varias capas.',
 '<b>Cera de abejas</b> (opcional): pasá el hilo por la cera y no se enreda.',
 '<b>Broches o alfileres</b> y una <b>plancha</b>, que reemplaza a la máquina para fijar los apliques.',
 '<b>Cola vinílica o cola para tela</b>, para reforzar bordes de apliques y cerrar tramos chicos.'],size=11)-0.3
chip(1.6,y-0.2,'POSTURA Y LUZ',BLUE,3.6); y-=1.0
y=bullets(c,1.6,y,17.6,['Cosé con buena luz, <b>de día</b> o con una lámpara que te alumbre el hilo.','Hacé pausas cada 30 minutos para descansar las manos y los ojos.','Si la aguja cuesta, no apretés más fuerte: usá el dedal y empujá con el costado.'],size=11)-0.3
box_note(1.6,y,17.8,'Hilo del largo justo','Un hilo del largo del <b>antebrazo</b> (40 a 50 cm) es lo ideal. Más largo se enreda y te cansa; más corto te obliga a enhebrar de nuevo.')

newpage('Las puntadas a mano',None,outline='Puntadas')
y=H-3.6
y=tech(y,'1 · Pespunte (para unir rápido)',['Salí con la aguja por el derecho y entrá <b>3 a 4 mm</b> más adelante.','Volvé a salir 3 a 4 mm más allá y repetí.','Para uniones que no se esfuerzan, como el borde de un cartel o un forro.'],d_running)
y=tech(y,'2 · Punto atrás (el reemplazo de la máquina)',['Salí con la aguja y volvé un paso hacia atrás, clavando al final de la puntada anterior.','Avanzá el doble y repetí. Queda una línea continua y firme.','Con hilo doble sirve para coser <b>el borde de las hojas y el lomo</b>.'],d_back)
y=tech(y,'3 · Punto ojal (para fieltro)',['Con la aguja salí por el borde, pasá el hilo por debajo de la aguja y tirá.','Cada puntada queda perpendicular al borde.','Sirve para el borde de apliques de fieltro y para cerrar sin vuelta.'],d_blanket)
y=tech(y,'4 · Puntada escondida (para cerrar)',['Doblá hacia adentro los dos bordes abiertos.','Pasá la aguja por el doblez de un lado y salí por el doblez del lado opuesto.','Tirá suave: la costura desaparece.'],d_ladder)

newpage('Coser sin dar vuelta: bordes a la vista',None,outline='Bordes a la vista')
y=H-3.4
y=text(c,1.6,y,17.8,'Hay otra forma de coser que no usa dobladillos ni «revés»: ponés <b>una pieza sobre la otra con los derechos hacia afuera</b> y cosés el borde. Los bordes quedan a la vista, como un detalle decorativo. No hay que dejar abertura, ni dar vuelta, ni hacer cortecitos. Es más rápido, ideal para empezar.',size=11.5)-0.3
def d_exposed(x,y):
    frame(x,y); c.setFillColor(HexColor('#cfe0f4')); c.setStrokeColor(BLUE); c.setLineWidth(1.0)
    c.roundRect(P(x+.5),P(y-2.7),P(4.4),P(2.2),P(.3),stroke=1,fill=1)
    c.setStrokeColor(INK); c.setLineWidth(1.0); c.setDash(2.2,1.6); c.roundRect(P(x+.8),P(y-2.4),P(3.8),P(1.6),P(.2),stroke=1,fill=0); c.setDash()
y=tech(y,'Cómo se hace',['Cortá las dos piezas. Para que el borde quede prolijo, <b>cortá por la línea punteada</b> (la línea de costura, sin margen).','Poné una pieza sobre la otra, <b>con los derechos hacia afuera</b>, y sujetalas con alfileres o broches.','Cosé a <b>4 a 5 mm del borde</b>, dando la vuelta completa. A mano usá <b>punto ojal</b> o punto atrás; a máquina, puntada recta o zigzag angosto.','Si la pieza se rellena (corona, galletita, estrella), dejá <b>3 cm sin coser</b>, rellená con un palito y terminá de coser. No hace falta cerrar a escondidas.'],d_exposed,h=4.2)
chip(1.6,y-0.2,'DÓNDE QUEDA MEJOR',PINK,5.4); y-=1.0
y=bullets(c,1.6,y,17.6,['<b>Fieltro:</b> no se deshilacha, así que el borde queda perfecto.','<b>Accesorios:</b> corona, medias, galletita, estrellas, gorro, regalitos y libritos.','<b>Bolsillos, carteles y apliques decorativos</b> que querés que se vean cosidos.','<b>Hojas y tapa del libro:</b> poné tapa y forro de revés con revés y bordeá todo el contorno con punto ojal. Los bordes de la tela quedan visibles, por eso conviene usar tela con entretela termoadhesiva (se deshilacha menos).'],size=11)-0.3
chip(1.6,y-0.2,'CON TELA DE ALGODÓN',BLUE,5.0); y-=1.0
y=bullets(c,1.6,y,17.6,['Se deshilacha un poco en el borde. Pasá antes una línea de <b>cola para tela</b> en el borde y dejala secar, o terminá el contorno con <b>punto ojal</b> o zigzag.','Si querés que se deshilache a propósito (aspecto «rústico»), lavá la pieza una vez y recortá los hilos que sobren.'],size=11)-0.3
box_note(1.6,y,17.8,'Lo bueno y lo que cambia','<b>Ventajas:</b> mucho más rápido, sin vuelta ni relleno complicado, y el borde decorativo queda lindo. <b>Cambia:</b> las piezas se cortan sin margen de costura, y la costura queda a la vista (usá hilo de un color que combine).',col=SOFTPINK,edge=PINK)

newpage('De la máquina a la mano',None,outline='Equivalencias')
y=H-3.6
y=text(c,1.6,y,17.8,'Cada vez que un paso dice «cosé a máquina», usá la columna de la derecha:',size=12)-0.3
rows=[('En el libro dice…','Hacelo a mano así'),
 ('Pespunteá a 2 mm del borde (apliques)','Pegalos con plancha y reforzá con cola para tela. Si querés pespunte, punto atrás chiquito (3 mm).'),
 ('Cosé frente y dorso y dejá 2 cm abiertos (accesorios)','Punto atrás o punto ojal a 4 mm del borde. Cerrá con puntada escondida.'),
 ('Bolsillo: cosé costados y base','Punto atrás con hilo doble. Dejá arriba libre.'),
 ('Cosé las dos páginas derecho con derecho (hojas)','Punto atrás a 0,5 cm del borde, con hilo doble, puntadas de 3 mm. Dejá 6 cm abierto.'),
 ('Unión de las hojas sobre el lomo','Punto atrás con hilo doble o hilo de bordar de 6 hebras. Es la costura más difícil: hacela con dedal.'),
 ('Tapa y forro: cosé todo el contorno','Punto atrás por el contorno. Cerrá la abertura con puntada escondida. O coselos revés con revés, bordes a la vista, con punto ojal.'),
 ('Cualquier pieza con «dar vuelta»','Opción sin vuelta: pieza sobre pieza, derechos hacia afuera, punto ojal a 4 mm del borde (ver página anterior).')]
yy=y
for i,(a,b) in enumerate(rows):
    h=1.35 if i else 0.7
    c.setFillColor(BLUE if i==0 else (HexColor('#f2ead9') if i%2 else CREAM))
    c.rect(P(1.4),P(yy-h),P(18.2),P(h),stroke=0,fill=1)
    pa=Paragraph(a,style(10,font='TB' if i==0 else 'T',color=white if i==0 else INK)); pb=Paragraph(b,style(10,font='TB' if i==0 else 'T',color=white if i==0 else INK))
    _,ha=pa.wrapOn(c,P(7.0),P(10)); _,hb=pb.wrapOn(c,P(9.4),P(10))
    pa.drawOn(c,P(1.7),P(yy-h/2)-ha/2); pb.drawOn(c,P(9.4),P(yy-h/2)-hb/2)
    yy-=h
y=yy-0.5
box_note(1.6,y,17.8,'Un truco importante','Antes de coser un borde a mano, marcá la línea de costura con lápiz de tela. Coser sobre una línea marcada es mucho más fácil que hacerlo a ojo.')

newpage('Armar el libro a mano',None,outline='Armado a mano')
y=H-3.6
y=text(c,1.6,y,17.8,'El armado final es igual al de cada libro, con estos cambios:',size=12)-0.3
y=numbered(c,1.6,y,17.8,[
 '<b>Hojas:</b> cosé los cuatro lados de cada hoja con <b>punto atrás</b>, puntadas de 3 mm y hilo doble. Dejá abiertos 6 cm en el borde de abajo (nunca del lado del lomo).',
 'Cortá las esquinas, dá vuelta, planchá y cerrá la abertura con puntada escondida.',
 '<b>Tapa:</b> alfilerá el forro con los derechos enfrentados y cosé todo el contorno con punto atrás, dejando 8 cm abiertos abajo. Dá vuelta, planchá y cerrá.',
 '<b>Lomo:</b> poné las hojas una sobre otra, centradas sobre la línea del medio de la tapa, y sujetalas con broches (no con alfileres: son muchas capas).',
 'Cosé sobre la línea del lomo con <b>hilo doble o de bordar de 6 hebras</b>, atravesando todo con punto atrás. Usá dedal y tomate tu tiempo: son cuatro hojas.',
 'Terminá con un nudo sobre el lomo, tapado por la cinta del cierre.'],size=11,gap=0.2)-0.3
box_note(1.6,y,17.8,'Si la aguja no pasa','No fuerces. Con las pinzas de depilar o una tenaza chica tirá de la aguja desde el otro lado. O hacé primero un agujerito con un punzón o una aguja más gruesa y después pasá el hilo.',col=SOFTPINK,edge=PINK)

newpage('Plan de costura y consejos',None,outline='Plan y consejos')
y=H-3.6
chip(1.6,y-0.2,'UN PLAN TRANQUILO (4 SEMANAS POR LIBRO)',PINK,9.4); y-=1.0
y=bullets(c,1.6,y,17.6,[
 '<b>Semana 1:</b> los muñecos y los accesorios (casi todo es costura a mano).',
 '<b>Semana 2:</b> la tapa y las primeras escenas: casi todo es pegar con plancha.',
 '<b>Semana 3:</b> las escenas que faltan.',
 '<b>Semana 4:</b> armado final. Dos tardes alcanzan.'],size=11.5)-0.4
chip(1.6,y-0.2,'SI QUERÉS PEGAR TODO Y COSER MENOS',BLUE,8.0); y-=1.0
y=bullets(c,1.6,y,17.6,[
 'Podés pegar los bordes de las hojas con <b>cola para tela</b> y dejarlos prensar bajo un libro pesado 24 horas. Es una opción práctica para libros de decoración o de uso suave.',
 'Los accesorios chicos (medias, galletita, estrellas) se pueden pegar con cola entre dos capas de fieltro. Revisá que no queden rebabas.'],size=11)-0.4
chip(1.6,y-0.2,'PROBLEMAS Y SOLUCIONES',PINK,5.6); y-=1.0
y=bullets(c,1.6,y,17.6,[
 '<b>El hilo se enreda:</b> más corto, con cera, y no tires de golpe.',
 '<b>Las puntadas salen desparejas:</b> marcá puntitos cada 4 mm con lápiz.',
 '<b>Me duelen los dedos:</b> usá dedal y hacé pausas.',
 '<b>Se ve el nudo:</b> empezá entre las dos capas, así queda escondido.'],size=11)-0.3
cierre()
print('pages',pg[0])
