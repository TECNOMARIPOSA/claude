import os,sys
os.environ['OUT']='../bonos/bono-2-mi-primer-proyecto-de-costura.pdf'
os.environ['TITLE']='Bono 2 · Mi primer proyecto de costura'
os.environ['BOOK']='Bono 2'
sys.path.insert(0,'.')
from bonos_lib import *
from data_ju import star
from data import pc
def heart():
    a=translate(Point(0,0).buffer(1.6,32),1.6,5.0); b=translate(Point(0,0).buffer(1.6,32),4.8,5.0)
    t=Polygon([(0.05,4.4),(6.35,4.4),(3.2,0)])
    return norm(unary_union([a,b,t]))
def casita():
    return norm(Polygon([(0,0),(6.0,0),(6.0,4.0),(3.0,7.0),(0,4.0)]))
PIEZAS=[pc('P1','Estrella',2,'Fieltro (o tela con entretela)','C',star(4.6,2.0),'Frente y dorso'),
        pc('P2','Corazón',2,'Fieltro (o tela con entretela)','C',heart(),'Frente y dorso'),
        pc('P3','Casita',2,'Fieltro (o tela con entretela)','C',casita(),'Frente y dorso')]

portada('COLECCIÓN DE CUENTOS DE TELA  ·  BONO 2','Mi primer proyecto','de costura','Una estrellita de fieltro, paso a paso, para empezar sin miedo','18-bono2-primer-proyecto-costura.jpg')

newpage('¡Bienvenida!','Nunca cosiste. Perfecto: este proyecto es para vos',outline='Bienvenida')
y=H-4.0
y=text(c,1.6,y,17.8,'Coser parece difícil hasta que hacés la primera puntada. Este bono te lleva de la mano con <b>un solo proyecto chiquito</b>: una <b>estrellita de fieltro rellena</b> que se cose a mano en menos de una hora. Con ella aprendés las cuatro puntadas que se usan en todos los libros de la colección.',size=12.5)-0.4
y=text(c,1.6,y,17.8,'No necesitás máquina, ni experiencia, ni telas caras. Si te sale chueca, no pasa nada: la primera siempre sale chueca y es la más linda porque es tuya.',size=12.5)-0.5
chip(1.6,y-0.2,'LO QUE VAS A LOGRAR',PINK,5.2); y-=1.0
y=bullets(c,1.6,y,17.6,['Enhebrar una aguja y hacer un nudo firme.','Coser a mano con <b>pespunte</b>, <b>punto atrás</b>, <b>punto ojal</b> y <b>puntada escondida</b>.','Rellenar y cerrar una pieza sin que se note la costura.','Terminar algo lindo para colgar, regalar o guardar en tu primer libro.'],size=11.5)-0.4
chip(1.6,y-0.2,'CUÁNTO TARDA',BLUE,3.6); y-=1.0
y=bullets(c,1.6,y,17.6,['Leer este bono: 15 minutos.','Coser la estrella: 45 a 60 minutos.','Con la segunda ya vas a tardar la mitad.'],size=11.5)-0.4
box_note(1.6,y,17.8,'Si te trabás','Volvé a leer el paso con calma y mirá el dibujo. Si la costura te queda mal, la descosés con una tijera chica y la repetís. Coser es de las pocas cosas donde equivocarse es gratis.',col=SOFTPINK,edge=PINK)

newpage('Qué necesitás','Todo cuesta poco y se consigue en cualquier mercería',outline='Materiales')
y=H-4.0
chip(1.6,y-0.2,'MATERIALES',PINK,3.4); y-=0.9
y=bullets(c,1.6,y,17.6,[
 '<b>Fieltro</b> de 20 × 20 cm, del color que quieras (el fieltro no se deshilacha: ideal para empezar).',
 '<b>Hilo</b> de coser a tono o <b>hilo de bordar</b> de un color que contraste (lo vas a ver, queda lindo).',
 '<b>Relleno</b> siliconado: un puñado (o vellón de una almohada vieja, bien limpio).',
 '<b>Cinta o hilo</b> de 20 cm para colgar la estrella.'],size=11)-0.2
chip(1.6,y-0.2,'HERRAMIENTAS',PINK,3.9); y-=0.9
y=bullets(c,1.6,y,17.6,[
 '<b>Aguja</b> de coser a mano mediana (con ojo no tan chico, que se enhebre fácil).',
 '<b>Tijera</b> chica y filosa. Alfileres o broches de ropa.',
 '<b>Lápiz</b> o tiza para marcar. Una <b>regla</b>.',
 'Opcional: <b>dedal</b>, un <b>enhebrador</b> y un <b>palito de brochette</b> para empujar el relleno.'],size=11)-0.3
chip(1.6,y-0.2,'CÓMO ENHEBRAR Y HACER EL NUDO',BLUE,8.0); y-=1.0
y=numbered(c,1.6,y,17.6,[
 'Cortá un hilo del <b>largo de tu brazo</b>, del codo a la punta de los dedos. Más largo que eso se enreda.',
 'Humedecé la punta del hilo, apretala entre los dedos y pasala por el ojo de la aguja. Dejá 10 cm de cola.',
 '<b>Nudo:</b> enrollá el extremo largo 3 veces en el dedo índice, deslizá el rulo hacia abajo con el pulgar y tirá. Queda un nudito firme.',
 'Para <b>terminar</b>: hacé dos puntadas chicas en el mismo lugar y cortá el hilo.'],size=11)-0.3
box_note(1.6,y,17.8,'Hilo doble o simple','Para coser rápido usá el hilo <b>simple</b>. Para algo que se va a usar mucho (como un muñeco) usalo <b>doble</b>: más firme, aunque se enreda más.')

newpage('Las 4 puntadas',None,outline='Puntadas')
y=H-3.6
y=tech(y,'1 · Pespunte (puntada corrida)',['Salí con la aguja por el derecho y entrá <b>4 mm</b> más adelante.','Volvé a salir 4 mm más allá y repetí, siguiendo la línea.','Sirve para unir rápido y para marcar bordes.'],d_running)
y=tech(y,'2 · Punto atrás (la costura firme)',['Salí con la aguja y volvé un paso hacia <b>atrás</b>, clavando al final de la puntada anterior.','Avanzá el doble y repetí. Queda una línea continua, firme como de máquina.','Es la puntada que más vas a usar.'],d_back)
y=tech(y,'3 · Punto ojal (el borde prolijo)',['Con la aguja salí por el borde, pasá el hilo por <b>debajo de la aguja</b> y tirá.','Cada puntada queda como una patita perpendicular al borde.','Sirve para unir dos piezas de fieltro dejando un borde decorativo.'],d_blanket)
y=tech(y,'4 · Puntada escondida (para cerrar)',['Doblá hacia adentro los dos bordes abiertos.','Pasá la aguja por el doblez de un lado y salí por el doblez del lado opuesto, enfrentada.','Tirá suave: se cierra y la costura desaparece.'],d_ladder)

pattern_pages('del proyecto',PIEZAS,outline='Moldes')
newpage('Cómo usar los moldes','Imprimí a tamaño real y medí el cuadrado de 3 cm',outline='Cómo usar el molde',check=True)
y=H-5.0
y=numbered(c,1.6,y,14.8,['Imprimí la hoja anterior en <b>«Tamaño real» o «100 %»</b>. No uses «Ajustar a página».','Medí el cuadrado de 3 cm de arriba a la derecha. Si mide 3 cm justos, seguí.','Elegí una forma (la estrella es la más fácil, después el corazón y la casita).','Recortá el molde por la <b>línea negra</b>. La línea punteada es por donde se cose.'],size=11.5)
box_note(1.6,y-0.2,17.8,'Con fieltro no necesitás margen de costura','El fieltro no se deshilacha: podés cortar justo por la línea negra y coser a 4 mm del borde.')

newpage('Paso a paso: la estrellita',None,outline='Paso a paso')
y=H-3.6
fig_label(1.6,y,'Antes de empezar: marcá y cortá'); y-=0.4
y=numbered(c,1.6,y,17.6,[
 'Calcá el molde con lápiz sobre el fieltro. Hacelo <b>dos veces</b>: una será el frente y otra el dorso.',
 'Cortá con la tijera chica, despacio, siguiendo la línea. En las puntas de la estrella cortá hacia el centro, sin apurarte.'],size=11)-0.3
fig_label(1.6,y,'A coser'); y-=0.4
y=numbered(c,1.6,y,17.6,[
 'Poné una pieza sobre la otra, bien alineadas. Sujetalas con 3 alfileres.',
 'Enhebrá un hilo de bordar de 2 hebras. Hacé el nudo.',
 'Salí por el medio de una de las puntas, entre las dos piezas, para que el nudo quede escondido.',
 'Coseles el borde con <b>punto ojal</b> (puntada 3), a 4 mm del borde. Hacé puntadas parejas, una al lado de la otra.',
 'Cuando falten 3 cm para cerrar, <b>parate</b>: rellená la estrella de a poquito con el palito, empujando hasta las puntas.',
 'No la llenes demasiado: tiene que quedar blandita, no dura.',
 'Seguí con el punto ojal hasta cerrar. Hacé dos puntadas de remate y escondé el hilo pasándolo entre las capas.',
 'Pasá la cinta por una punta y atala con un nudo. ¡Listo!'],size=11,gap=0.2)-0.3
frame(14.4,y+9.0,5.0,3.4) if False else None
box_note(1.6,y,17.8,'Tu estrella no es perfecta ¿y qué?','Las puntadas parejas llegan con la práctica. Si querés mejorar, hacé una segunda. Sale mejor y más rápido.',col=SOFTPINK,edge=PINK)

newpage('Variantes y problemas comunes',None,outline='Variantes y problemas')
y=H-3.6
chip(1.6,y-0.2,'PARA ANIMARTE A MÁS',PINK,5.8); y-=1.0
y=bullets(c,1.6,y,17.6,[
 '<b>Corazón y casita:</b> mismos pasos, misma puntada. El corazón es ideal para regalar.',
 '<b>Dos colores:</b> usá fieltro distinto en frente y dorso.',
 '<b>Decorada:</b> bordá una carita (dos nudos franceses y una sonrisa) o pegá un botón en el medio.',
 '<b>Imán o broche:</b> cosé un imán chato atrás y queda lista para la heladera.',
 '<b>Para vender:</b> en el bono 5 tenés etiquetas para presentarla.'],size=11)-0.4
chip(1.6,y-0.2,'SI ALGO SALE MAL',BLUE,4.4); y-=1.0
y=bullets(c,1.6,y,17.6,[
 '<b>El hilo se enreda:</b> usalo más corto (largo de antebrazo) y no lo tires de golpe.',
 '<b>Las puntadas salen desparejas:</b> marcá puntitos con lápiz cada 5 mm y seguilos.',
 '<b>Se ve el hilo en el borde:</b> usá un hilo del color del fieltro.',
 '<b>La estrella queda arrugada:</b> le pusiste mucho relleno; sacá un poquito con el palito.',
 '<b>La aguja no pasa por el fieltro:</b> usá un dedal y empujá desde el costado.',
 '<b>Se rompe el hilo:</b> es muy largo o muy fino; cortá uno nuevo y usalo doble.'],size=11)-0.4
box_note(1.6,y,17.8,'¿Y ahora qué?','Ya sabés las puntadas de los cuatro libros. Elegí el que más te guste (la casita es el más tranquilo para empezar) y arrancá por el <b>muñeco</b>, que es la parte más divertida. Y si no tenés máquina, mirá el <b>bono 3</b>: todo se puede coser a mano.')
cierre()
c.save() if False else None
print('pages',pg[0])
