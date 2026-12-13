---
fecha: 2026-12-13
pregunta: Modelar con landing-replicator la landing de sweetsmilingsoul.com/products/ultimate-storybook-collection (Impultienda, español Argentina, imágenes originales)
fuentes: [claude/skills/landing-replicator/SKILL.md, https://sweetsmilingsoul.com/products/ultimate-storybook-collection]
---
# Brief · Colección Completa de Cuentos de Tela

**Producto original:** 4 patrones PDF de libros de tela con una misma muñeca (Casita de Muñecas, Aventuras, Juegos, Navidad). 54,99 AUD frente a 119,96 AUD tachado (-54 %). Sin garantía (la política dice que no hay reembolso). Sin timer; urgencia solo estacional (Navidad, código XMAS10).

## Mapa estructural (replicado sin cambios)
Top bar + 9 secciones, 11 CTAs: Sec 1 (Add to cart + pago directo), Sec 2 carrusel, Sec 4 (x4, uno por libro), Sec 5, 6, 7 y 9. Sin CTA: top bar, Sec 3 (reseñas) y Sec 8 (FAQ).

## Diagnóstico
- Conservar: voz personal de la creadora, testimonios con historias reales, precio por libro, "una muñeca, cuatro mundos".
- Débil: sin garantía, descripción larga y pesada en Sec 1, urgencia mezclada, sin tiempos de costura.

## Avatar
Mujer de 50 a 75 años (abuela/tía), principiante o con años sin coser, que busca un regalo hecho a mano. Objeciones: ¿podré?, ¿necesito material?, ¿impresora?, ¿por qué no solo uno? (de las reseñas del original; solo 3 búsquedas web, hallazgos direccionales).

## Ángulo y titulares a testear
Ángulo: «Una muñeca, cuatro mundos: cosé uno esta semana, guardá los otros para todo el año».
1. Cosé una muñeca. Regalá cuatro mundos.
2. Tu primer proyecto de costura puede ser un regalo que se guarda para siempre.
3. Los 4 patrones por menos de la mitad.

## Decisiones aplicadas
- Plataforma Impultienda: HTML sin dependencias de Shopify, precio con `{{price}}` y CTAs a `/checkout`.
- Español rioplatense, imágenes originales (hotlink al CDN del original).
- Garantía: no inventada. Política de devolución como placeholder.
- Marca, historia, reseñas y fotos de clientas: placeholders (son de otra marca real).

## Pendientes
Precio en ARS y tachado; tu marca y nombre; reseñas y fotos propias; email de contacto; política de devoluciones; subir las imágenes a tu tienda (el hotlink depende del CDN ajeno); confirmar si tenés derechos para usar las fotos y los patrones.

Entregable: [[OUTPUTS/2026-12-13-landing-storybook-collection-arg.txt]]

## Ampliación de la investigación (6 búsquedas más, total 9)
Cobertura baja: casi no hay reseñas reales ni datos de Argentina en la web abierta. Todo es direccional.
- **Competencia en español:** los patrones de quiet book y casita de fieltro se venden en Etsy y Hotmart, en su mayoría en inglés. No encontré moldes PDF de muñeca de tela en Mercado Libre Argentina con precio en pesos, solo muñecas hechas (peponas desde ~$35.000). Hueco aparente: bundle de 4 libros en español argentino.
- **Qué valoran los compradores:** instrucciones claras e ilustradas, que sea apto para principiantes y que haya video. Se quejan cuando el diseño es demasiado difícil sin aviso.
- **Tiempo de costura:** fuentes de blogs hablan de 1 a 2 horas por día durante una semana para un libro chico, o un fin de semana o más. Para 4 libros conviene decir «uno por semana» y no prometer «este fin de semana» para todos.
- **Alternativa sin máquina:** hay quienes usan pegamento o costura a mano. Objeción posible: «no tengo máquina». Solo se puede afirmar si el patrón lo permite (verificar).
- **Precios de referencia:** patrones sueltos de dollhouse y quiet book entre USD 5 y 20 en Etsy; algunos sellers usan descuento por bundle (hasta 40 %).
- **Ads:** nada específico del nicho. Guía genérica: vender el bundle como historia de valor, testear una variable por vez y aprovechar la temporada de regalos.

Recomendación nueva: aclarar en la landing cuánto tarda cada libro y si se puede coser a mano (datos que el original no da; pedirlos a quien diseñó el patrón).

## Bonos agregados (aprobados 13/12)
Sección nueva sin CTA entre «Una muñeca, cuatro mundos» y «30 países» (ahora 10 secciones, 11 CTAs): 1 primer proyecto, 2 versión a mano, 3 retazos, 4 moldes para copistería, 5 muñecas personalizadas, 6 etiquetas y tarjetas (para entregar/vender), 7 cuento, 9 libro extra de playa. Pendiente: crearlos y definir la licencia sobre vender lo cosido.

## Bonos reducidos a 5 (13/12)
1 libro extra de playa (con cuento), 2 primer proyecto de costura, 3 versión a mano, 4 muñecas personalizadas, 5 etiquetas y tarjetas. Se fusionó el cuento en el libro de playa y se quitaron retazos y moldes para copistería.

## Bonos: 6 (13/12)
Se agrega el Bono 6 «Guía de materiales e impresión» (retazos y ropa vieja + moldes para la imprenta). Confirmado por el usuario: los patrones se pueden coser a mano o pegar, y se permite vender lo cosido (licencia ajustada en la landing).
