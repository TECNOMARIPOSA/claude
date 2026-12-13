---
fecha: 2026-12-13
pregunta: Modelar la oferta de sweetsmilingsoul.com «Fabric Doll & Dollhouse PDF Sewing Pattern» (patrón PDF de muñeca y casa de muñecas de tela).
fuentes: [WIKI/seleccion-y-modelado-de-oferta.md, WIKI/funnel-hacking.md, WIKI/validacion-de-oferta.md, WIKI/segmentos-de-mercado.md, WIKI/internacionalizacion.md, RAW/prompts/prompt-modelar-ofertas.md, "página de producto y products.json de sweetsmilingsoul.com (leídos el 2026-12-13)"]
---

# Modelado de oferta · Muñeca y casa de muñecas de tela

## 0. Veredicto antes de modelar

**Hay señales de que la oferta vende, pero tiene dos banderas rojas y un problema de producción.** Lo que no está verificado lo marco como tal.

| Criterio de `WIKI/funnel-hacking.md` | Lo que vi | Estado |
|---|---|---|
| Otro mercado | Australia (precios en AUD), venta global en inglés, también en Etsy | ✅ Hay que confirmar que no corra fuerte en el mercado destino |
| Señal de venta | 124 reseñas en la tienda, 429 «Verified Reviews» (la página lo dice, probablemente sumando Etsy), 93% de 5 estrellas, compradores en «30+ países» | ✅ Señal real de ventas, pero **no es** señal de anuncios |
| Es un funnel escalado | Tienda de 9 productos, producto publicado en 2025-08, página editada hoy | 🟡 Es una tienda viva, no necesariamente una oferta con tráfico pago |
| 10–15+ anuncios activos al mismo URL | **No lo pude comprobar** (no tengo acceso a la Biblioteca de Anuncios ni a AdsPro) | ❓ **Pendiente: revisarlo vos** |
| Sin marca personal | Es una creadora individual: se muestra ella, tutoriales propios en YouTube («sew along with me»), «small creator» | 🔴 Según la regla, se descarta. Matiz abajo |
| Backend visible | Escalera clara: patrón 23,99 AUD → pack muñeca + casa + libro de aventuras 33,99 → colección de 4 a 54,99 (suelto: 119,96) | ✅ Es la señal más útil |

**Sobre la bandera de marca personal.** La regla existe porque esas ofertas pujan por CPAs de 100–200 USD con tickets de 1.000+ (`WIKI/funnel-hacking.md`). Acá la escalera termina en 54,99 AUD, así que el riesgo de competir contra un CPA inflado es mucho menor. Lo que sí es cierto es que **el activo es ella y su YouTube**: lo que se puede modelar es la oferta y el ángulo, no la confianza.

**Segmento.** Es manualidades / hobby, que según `WIKI/segmentos-de-mercado.md` «se puede pegar, pero con menos potencial por falta de urgencia». Coincide con Calma en Colores y Brillo Propio. El gancho de urgencia acá es **regalo** (relaciones) y la fecha.

**Problema de producción (el más serio).** Un patrón de costura es un producto que hay que **diseñar y probar cosiendo**: piezas que encajan, escala, instrucciones con fotos. No se arma en 10 minutos con Gamma como un ebook de colorear (`WIKI/creacion-de-productos-digitales.md`). Y no se puede usar el patrón de ella: tiene licencia de uso personal y es su diseño. Ver sección 6.

---

## 1. El ADN de la oferta

- **Big Idea:** *un mundito en miniatura que cosés con tus manos, con retazos que ya tenés.* No vende un patrón, vende una tarde lenta y un objeto con alma.
- **Mecanismo:** una «casa-libro» de tela plegable (20×22 cm) con 6 ambientes + una muñeca de 14–15 cm con ropa, cada parte con pasos escritos, fotos y un video tutorial.
- **Enemigo:** la pila de retazos que da culpa, las pantallas, los regalos impersonales. No es «aprender a coser»: es **usar lo que ya tenés**.
- **Voz:** cálida, calmada, de taller casero. Cero urgencia agresiva. Frases tipo «proyecto lento y reconfortante», «hazlo con tus manos».
- **Por qué funciona (hipótesis, sin datos de anuncios):** mezcla tres compradores — la costurera principiante (se hace a sí misma), la mamá/abuela que regala, y la coleccionista (necesita las 4). Eso coincide con `WIKI/psicologia-del-comprador.md`: emocional + lógico (ahorro: usa retazos) + regalo.
- **Lo flojo (donde está la oportunidad):** la promesa es descriptiva («beginner-friendly»), no concreta. No dice cuánto tarda, ni qué se siente al terminar, ni muestra el antes/después de una persona que nunca cosió. Tampoco hay tabla de valor ni bonos: **vende cada cosa por separado**.

## 2. El stack modelado (1 core + 5 bonos)

Patrón de `WIKI/seleccion-y-modelado-de-oferta.md`: lo que ella cobra como productos aparte pasa a ser bonos de un solo producto, y lo empaquetamos como Nx1.

Nombre propuesto de la oferta: **«Mi Casita de Tela: la muñeca y su casa-libro»** (nombre provisional; sacar 5 variantes con la IA y elegir por país, como indica la wiki).

| Componente | Nombre | Entregable | Fricción que ataca | Valor |
|---|---|---|---|---|
| **CORE** | Mi Casita de Tela | PDF con muñeca niña **y** niño (14–15 cm), su ropa, y la casa-libro plegable de 6 ambientes (dormitorio, baño, living, comedor, taller, ropero) + accesorios (libro, toalla, manta, almohadón). Pasos con fotos. A4 y carta | «Quiero hacer algo lindo con mis manos» | 97 |
| **BONO 1** · Velocidad | Tu primera muñeca en una tarde | Versión express: la muñeca sola con un vestido, una página de patrón, lista en 2–3 horas | «Va a tardar mucho» | 47 |
| **BONO 2** · Hazlo por mí | 12 outfits y 30 accesorios listos para imprimir | Hoja de plantillas de ropa, mochilas, sombreros, mascotas y muebles, más una guía de qué retazo va con qué | «No sé cómo vestirla / es difícil» | 67 |
| **BONO 3** · Objeción interna | Si nunca cosiste: tu primer día | Guía de 8 puntadas a mano con dibujos + los 10 errores de principiante y cómo arreglarlos | «Yo no soy buena para esto» | 37 |
| **BONO 4** · Objeción externa | Sin máquina, sin tela nueva, sin tiempo | Todo se cose a mano. Qué prenda vieja sirve, cómo cortar sin desperdicio, el proyecto dividido en sesiones de 20 minutos | «No tengo máquina / tiempo / plata» | 47 |
| **BONO 5** · Siguiente nivel | El libro de aventuras de tela | Escenarios de juego plegables (carpa, picnic, plaza) para que la muñeca salga de la casa. Es el producto que ella vende aparte | «Terminé la casa… ¿y ahora qué?» | 97 |
| **TOTAL** | | | | **392** |

**Anclaje real de precio** (no inventado): ella cobra 29,99 AUD el patrón suelto y 119,96 AUD la colección de 4. Esto sirve para justificar el «valor por separado» en la landing, siempre que lo expreses en tu moneda y sin atribuirle nada a ella.

**Qué agregué respecto a su oferta** (palancas de la wiki, en orden): bundle Nx1, bonos tomados de sus upsells, tabla de valor, acceso a una comunidad (opcional, ver gaps). **Lo que no hay que cambiar:** el formato de anuncio — la wiki manda respetar el formato creativo del modelado. Eso hay que verlo en su Ad Library.

## 3. Precio y moneda

Hoy su patrón vale 23,99 AUD, o sea **unos 15 USD** (conversión aproximada, verificala). Cae en el mismo rango que la regla low-ticket de la wiki (14,99 USD). Para Argentina, la referencia de Brillo Propio fue 14.900 ARS con precio tachado 29.900. Los precios de los bonos conviene dejarlos tachados y el total «por separado» calculado como en la v3 de esa landing. La decisión de moneda y de países está en [[internacionalizacion]].

## 4. Ángulos para el test (3, uno por nivel de conciencia)

Ver [[angulos-publicitarios]]; los tres cambian el **enfoque**, no solo el texto.

1. **Regalo (el más cercano a una venta)** — «El regalo que nadie más va a hacer.» Para una abuela o madre que quiere dar algo hecho a mano. Con la fecha encima: estamos a 12 días de Navidad y a un mes de Reyes en LatAm.
2. **Retazos (el de ahorro)** — «Esa bolsa de retazos del placard puede ser una casita.» Es el único que no necesita que la persona ya quiera una muñeca.
3. **Tarde lenta (el emocional)** — «Una tarde sin pantallas.» Para la costurera que busca calma. Conecta con el tono de Calma en Colores.

Para cada uno, hook de 3 segundos a partir de `WIKI/hooks.md`. El formato (imagen o video con voz en off) lo define lo que corra la competencia.

## 5. Plan de validación

Según `WIKI/validacion-de-oferta.md`: **100 USD, una semana, 6 creativos** (3 foto + 3 video) en una CBO por oferta ([[metodo-v3]]). Corto si no hay una venta con 100 USD. Se mira costo por visita en las primeras horas y después costo por compra contra el neto de Impultienda.

Antes de gastar:

1. **Revisá la Ad Library por su dominio** (`sweetsmilingsoul.com`) y por sus fanpages. Mínimo 10–15 anuncios al mismo URL y 10+ días activos, como pide `WIKI/funnel-hacking.md`. **Si no hay anuncios, esto es una tienda orgánica con buenas reseñas, no una oferta validada con pauta**, y el modelado pasa a ser una apuesta tuya.
2. Buscá en tu mercado destino con palabras clave en español: «molde muñeca de tela», «casita de muñecas de tela patrón», «libro de tela». **Si ya hay muchos anunciantes locales, seguí buscando.**
3. Revisá si ella corre anuncios en inglés dirigidos a tu mercado destino. Si es así, el «primero en el mercado» no se cumple.

## 6. Riesgos y huecos

- **Producción.** Hay que tener un prototipo cosido de verdad y probado: las piezas, las medidas, las fotos de cada paso. Opciones: (a) coserla vos o encargarla a una costurera y fotografiarla, (b) comprar su patrón para estudiar el formato y rehacerlo con diseño propio, no con el suyo. El material no te dice cómo hacerlo; esto no está en tu wiki.
- **Diseño original.** No copies sus piezas, sus nombres de ambientes con sus ilustraciones, sus fotos ni su texto. Su licencia es de uso personal y sostiene el reclamo; `WIKI/seleccion-y-modelado-de-oferta.md` ya advierte del riesgo de cese y desista.
- **Imágenes de IA.** Si mostrás en el anuncio una muñeca generada por IA que no coincide con lo que se entrega, aumentás disputas y reembolsos (`WIKI/disputas-y-reembolsos.md`, límite del 1%). Las fotos deben ser del prototipo real.
- **Producto con consumo físico.** El cliente tiene que imprimir (A4 en Argentina), coser y esperar. La tasa de reembolso puede ser distinta a la de un ebook de colorear.
- **Estacionalidad.** Hoy es 13 de diciembre: el ángulo regalo tiene fecha. Lo realista es lanzar la validación para Reyes / Día del Niño, no para el 25.
- **Dependencia de ella.** Si baja el precio, saca un pack o corre anuncios en español, la ventaja de ser el primero se evapora. Se revisa a los 2–3 días, como pide la wiki.

## 7. Siguientes pasos, en orden

1. Ad Library: confirmar anuncios y su formato (el dato que falta).
2. Decidir mercado destino y moneda.
3. Producir el prototipo y las fotos reales.
4. Armar la landing sobre la estructura de [[pagina-de-ventas]] y la de Brillo Propio (misma plataforma: Impultienda).
5. Subir 6 creativos y validar con 100 USD.

> Esto no está en tu wiki: la conversión de AUD a USD y mi lectura de por qué esta oferta vende son contexto general e hipótesis. El resto sale de las páginas citadas arriba y de la página del producto.

---

## Versión 2 · Se modela la «Ultimate Storybook Collection»

Corrección del pedido: la oferta a modelar es la **colección de 4 libros** (`sweetsmilingsoul.com/products/ultimate-storybook-collection`, 54,99 AUD, precio tachado 119,96). Lo de arriba (ADN, ángulos, plan de validación, riesgos) sigue valiendo; **el stack cambia**:

- **Producto principal:** la muñeca niña y niño + la casa-libro de 6 ambientes («Mi Casita de Tela»). La muñeca es la misma para todos los libros, así que va en el core.
- **Los otros 3 libros pasan a bonos** (cada uno es un producto que ella vende por 23,99–29,99 AUD): Aventuras (7 escenas), Juegos (8 escenas) y Navidad (7 escenas, con carta a Papá Noel y corona).
- **Bono 4:** bolsita para guardar la muñeca y accesorios (viene en su colección).
- **Bono 5:** guía para principiantes sin máquina (propio, no está en su colección).

| Componente | Valor (ARS) |
|---|---|
| Core · Mi Casita de Tela | 29.900 (precio original) |
| Bono 1 · Libro de aventuras | 9.900 |
| Bono 2 · Libro de juegos | 9.900 |
| Bono 3 · Libro de Navidad | 9.900 |
| Bono 4 · Bolsita para guardar | 4.900 |
| Bono 5 · Principiantes sin máquina | 5.900 |
| **Por separado** | **70.400** (se vende hoy a 14.900, ahorro 55.500) |

**Cambio de riesgo importante:** ahora hay que diseñar y probar **4 patrones**, no uno. Es mucho más trabajo de producción antes de poder entregar. Si hace falta, el MVP puede salir con el core + 1 bono (Navidad por fecha) y sumar el resto después; en ese caso la landing y el resumen se ajustan. Con Navidad a 12 días, el bono de Navidad no se llega a producir para el 25: lo realista es Reyes (6/1) o Navidad del año que viene.

Landing actualizada: `OUTPUTS/2026-12-13-landing-mi-casita-de-tela-muneca-y-casa-de-tela.txt`.
