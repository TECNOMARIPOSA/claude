import os,sys
os.environ['OUT']='../bonos/bono-6-guia-de-materiales-e-impresion.pdf'
os.environ['TITLE']='Bono 6 · Guía de materiales e impresión'
os.environ['BOOK']='Bono 6'
sys.path.insert(0,'.')
from bonos_lib import *

portada('COLECCIÓN DE CUENTOS DE TELA  ·  BONO 6','Guía de materiales','e impresión','Retazos, ropa vieja y moldes para la imprenta','22-bono6-materiales-e-impresion.jpg')

def tabla(y,filas,xs,ws,hdr=True,fs=9.5,rowh=0.95):
    for i,fila in enumerate(filas):
        h=rowh
        c.setFillColor(BLUE if (hdr and i==0) else (HexColor('#f2ead9') if i%2 else CREAM))
        c.rect(P(1.4),P(y-h),P(18.2),P(h),stroke=0,fill=1)
        for x,w,t in zip(xs,ws,fila):
            p=Paragraph(t,style(fs,font='TB' if (hdr and i==0) else 'T',color=white if (hdr and i==0) else INK))
            _,hp=p.wrapOn(c,P(w),P(10)); p.drawOn(c,P(x),P(y-h/2)-hp/2)
        y-=h
    return y

newpage('Retazos y ropa vieja','Lo que ya tenés en casa sirve para casi todo',outline='Retazos y ropa vieja')
y=H-4.0
y=text(c,1.6,y,17.8,'Los libros están pensados para usar <b>retazos</b>: así gastás poco, aprovechás lo que tenés y cada libro queda único. Acá te cuento qué sirve, qué no y cómo prepararlo.',size=12)-0.4
chip(1.6,y-0.2,'QUÉ SIRVE (Y PARA QUÉ)',PINK,6.0); y-=1.0
y=tabla(y,[('Material','Qué prendas o telas sirven','Para qué lo usás'),
 ('Algodón liso o estampado','Sábanas, camisas, remeras de algodón, manteles','Apliques, ropa de los muñecos, fondos'),
 ('Lino o algodón grueso','Cortinas, delantales, bolsas de tela','Base de las páginas y tapa'),
 ('Jean y corderoy','Pantalones, camperas finas','Pared de la pileta, chimenea, sillón'),
 ('Felpa o toalla','Toallas viejas (blancas o de color)','Nieve, agua, mantas'),
 ('Vichy y rayas','Camisas, mantelitos, repasadores','Mesas, mantas, cenefas'),
 ('Polar o peluche','Frazadas finas, buzos','Osito'),
 ('Fieltro','Se compra por metro o en láminas','Apliques que no se deshilachan')],[1.6,6.0,12.6],[4.2,6.4,5.6],rowh=0.95)
y-=0.4
chip(1.6,y-0.2,'QUÉ NO CONVIENE',BLUE,4.8); y-=1.0
y=bullets(c,1.6,y,17.6,['Telas muy elásticas (remeras gastadas, lycra): se deforman al planchar la entretela.','Telas muy finas o transparentes (gasa): se ven las costuras.','Telas con manchas, olor fuerte o muy gastadas: duran poco.'],size=11)-0.3
box_note(1.6,y,17.8,'Ropa vieja: mejor usarla sin dudas','Una camisa con una mancha en el codo tiene un metro de tela buena. Cortá primero las zonas lisas y descartá las costuras gruesas, botones y cierres.',col=SOFTPINK,edge=PINK)

newpage('Cómo preparar las telas',None,outline='Preparar las telas')
y=H-3.4
y=numbered(c,1.6,y,17.8,[
 '<b>Lavá</b> todo antes de usarlo, sobre todo si viene de ropa. Así encoge ahora y no cuando el libro ya esté hecho. Separá los colores fuertes: el rojo puede desteñir.',
 '<b>Planchá</b> bien. Una tela arrugada se corta chueca y se despega.',
 '<b>Cortá</b> los rectángulos grandes primero (tapa, páginas, forro) y guardá los retazos chicos para apliques.',
 '<b>Entretela fusible:</b> se plancha del lado rugoso sobre el revés de la tela, 5 segundos y sin vapor. Probá siempre en un retazo.',
 '<b>Guardá</b> los retazos por color en bolsitas o cajas. Rotulalas: «verdes», «estampados», «lisos claros».'],size=11,gap=0.22)-0.4
chip(1.6,y-0.2,'SI NO CONSEGUÍS ALGO, REEMPLAZALO',PINK,9.0); y-=1.0
y=tabla(y,[('Si no conseguís…','Usá…'),('Fieltro','Polar fino o cualquier tela con entretela fusible por el revés'),('Lino','Algodón grueso, tusor o lienzo'),('Relleno siliconado','Vellón de almohada vieja, bien limpio y seco'),('Cinta de raso','Tiras de tela de 1 cm o puntilla'),('Entretela fusible doble faz','Cola para tela (se pega y se pespuntea el borde)')],[1.6,8.0],[6.0,9.6],rowh=0.9)

newpage('Qué comprar para los 4 libros',None,outline='Qué comprar')
y=H-3.4
y=text(c,1.6,y,17.8,'Los cuatro libros piden casi lo mismo. Esta lista es <b>aproximada para uno</b> y te sirve para calcular. Si hacés los cuatro, multiplicá por cuatro lo que no puedas reutilizar (como el lino) y compartí el resto.',size=11.5)-0.4
y=tabla(y,[('Material','Por libro','Notas'),
 ('Algodón grueso o lino (tapa y base)','1 m','50 cm afuera de la tapa + 70 cm de base'),
 ('Algodón liso (forro de la tapa)','50 cm',''),
 ('Algodón color piel (muñecos)','25 × 40 cm','Sirve el mismo para los dos muñecos'),
 ('Retazos de telas estampadas','2 m² en total','Ropa vieja alcanza'),
 ('Fieltro de varios colores','1 m aprox.','Láminas sueltas sirven'),
 ('Entretela fusible doble faz','2 m',''),
 ('Entretela termoadhesiva','1,5 m','Para las páginas'),
 ('Relleno siliconado','100 a 150 g',''),
 ('Cinta de raso 1 cm','1,5 a 2 m','Para el cierre'),
 ('Hilos y botones','varios','Hilo de bordar para ojos, rayos y detalles')],[1.6,8.6,11.6],[6.8,3.0,6.2],rowh=0.9)
y-=0.3
box_note(1.6,y,17.8,'Un consejo de ahorro','No compres todo de golpe. Empezá con lo básico (base, entretela, fieltro y relleno) y usá los retazos de casa para el resto. Después, completá con lo que te falte según el libro que armes.')

newpage('Imprimir en casa',None,outline='Imprimir en casa',check=True)
y=H-3.2
y=numbered(c,1.6,y,14.8,[
 'Abrí el PDF del libro y elegí <b>Imprimir</b>. En <b>«Escala»</b> marcá <b>«Tamaño real» o «100 %»</b>. Nunca «Ajustar a página» ni «Reducir».',
 'Elegí <b>A4</b> o <b>Carta</b>, el que tenga tu impresora. Los moldes entran en los dos sin tocar los bordes.',
 'Imprimí una hoja de prueba y <b>medí el cuadrado de 3 cm</b>. Si mide 3 cm justos, seguí. Si no, revisá la escala.',
 'Papel común de 75 a 80 g alcanza. Si querés que los moldes duren, usá papel de 100 a 120 g.',
 'Para gastar menos tinta: <b>blanco y negro</b> y «borrador» o «ahorro de tinta». Los moldes se ven igual.'],size=11.5,gap=0.25)-0.4
y=box_note(1.6,y,17.8,'Qué hojas imprimir de cada libro','Solo hace falta imprimir las <b>hojas de moldes</b> (y las caritas de los muñecos). El resto (explicaciones, mapas y paso a paso) lo podés leer en pantalla. En la página siguiente tenés los números de página exactos.')
y=box_note(1.6,y,17.8,'Los mapas','Los mapas están al 88 % para que entren en la hoja con las reglas. Si querés imprimirlos como referencia, no los uses para medir: medí siempre con los moldes.',col=SOFTPINK,edge=PINK)

newpage('Hojas para imprimir de cada libro',None,outline='Hojas a imprimir')
y=H-3.4
y=text(c,1.6,y,17.8,'Esta es la lista de páginas con moldes (incluye los de los muñecos y la guía de la carita). Imprimí solo estas, en «Tamaño real».',size=11.5)-0.3
y=tabla(y,[('Libro','Páginas a imprimir','Total'),
 ('Casita de muñecas','8, 9, 10, 14, 18, 19, 23, 24, 28, 29, 33, 37, 38, 42, 43, 44','16 hojas'),
 ('Aventuras','9, 10, 11, 15, 16, 19, 23, 24, 28, 29, 33, 37, 38, 42, 43, 47, 48, 52, 56, 57','20 hojas'),
 ('Juegos','9, 10, 11, 16, 17, 18, 20, 24, 25, 29, 30, 34, 38, 39, 43, 44, 48, 49, 53, 54, 58','21 hojas'),
 ('Navidad','9, 10, 11, 16, 17, 19, 20, 24, 25, 29, 33, 34, 38, 42, 46, 50, 54, 55','18 hojas')],[1.6,5.8,16.8],[4.0,10.8,2.2],rowh=1.5,fs=10)
y-=0.4
box_note(1.6,y,17.8,'Cómo pedir solo esas páginas','En el cuadro de impresión de tu programa, en <b>«Páginas»</b> escribí los números separados por comas (por ejemplo: <b>8,9,10,14,18</b>). Si tu PDF cambió de numeración, buscá las hojas que dicen «Moldes ·» arriba.',col=SOFTBLUE,edge=BLUE)

newpage('Para llevar a la imprenta',None,outline='Para la imprenta')
y=H-3.4
y=text(c,1.6,y,17.8,'Si no tenés impresora, podés imprimir en una librería, fotocopiadora o imprenta. Llevá el PDF en un pendrive o mandalo por mail, y mostrá esta hoja.',size=11.5)-0.3
cx,cy,cw,ch=1.6,y-0.2-11.5,17.8,11.5
c.setStrokeColor(PINK); c.setLineWidth(1.5); c.setDash(4,3); c.roundRect(P(cx),P(cy),P(cw),P(ch),P(0.5),stroke=1,fill=0); c.setDash()
c.setFillColor(BLUE); c.setFont('H',16); c.drawString(P(cx+0.7),P(cy+ch-1.2),'Pedido de impresión')
text(c,cx+0.7,cy+ch-1.6,cw-1.4,'• <b>Archivo:</b> el PDF del libro.<br/>• <b>Páginas a imprimir:</b> ____________________________________<br/>• <b>Tamaño de papel:</b> A4 (o Carta).<br/>• <b>Escala:</b> <b>«Tamaño real» o «100 %»</b>. <b>No ajustar a página. No reducir.</b><br/>• <b>Color:</b> blanco y negro.<br/>• <b>Caras:</b> una sola cara.<br/>• <b>Papel:</b> común de 80 g, o de 120 g si preferís que dure más.<br/>• <b>Copias:</b> 1.<br/>• <b>Importante:</b> las hojas llevan un cuadrado de 3 cm en una esquina. Verificá que mida 3 cm exactos antes de imprimir todas las copias.',size=11)
y=cy-0.5
box_note(1.6,y,17.8,'Antes de irte','Pedí que impriman <b>una sola hoja de prueba</b> y medí el cuadrado de 3 cm. Si mide 3 cm justos, imprimí el resto. Si no, que revisen la escala y vuelvan a probar.',col=SOFTPINK,edge=PINK)

newpage('Cuidar y guardar los moldes',None,outline='Guardar moldes')
y=H-3.4
chip(1.6,y-0.2,'MOLDES QUE DURAN',PINK,4.8); y-=1.0
y=bullets(c,1.6,y,17.6,['Pegá los moldes en <b>cartulina o cartón fino</b> (de caja de cereales) con cola en barra. Calcar con lápiz queda mucho mejor.','Para las piezas que más vas a repetir (ropa de los muñecos, estrellas), hacelos en <b>cartulina plástica</b> o acetato.','Marcá cada molde por detrás con su código (M1, X3, etc.) y el nombre del libro.'],size=11)-0.3
chip(1.6,y-0.2,'ORDENARLOS',BLUE,3.2); y-=1.0
y=bullets(c,1.6,y,17.6,['Un sobre por libro y una bolsita por escena. Escribí afuera el contenido.','Guardá los sobres de pie en una caja, con los retazos de cada libro al lado.','Si hacés para vender, guardá los moldes ya recortados y rotulados: ahorrás horas.'],size=11)-0.3
chip(1.6,y-0.2,'PREGUNTAS FRECUENTES',PINK,6.0); y-=1.0
y=bullets(c,1.6,y,17.6,['<b>¿Puedo ampliar o reducir los moldes?</b> Sí, pero todas las piezas del mismo libro al mismo porcentaje, y las medidas de las hojas también.','<b>¿Y si imprimo en una hoja más grande?</b> Los moldes se imprimen en A4/Carta. Imprimilos igual y recortalos.','<b>¿Puedo compartir el PDF?</b> No: es para tu uso. Sí podés vender lo que cosas con los moldes.'],size=11)-0.3
cierre()
print('pages',pg[0])
