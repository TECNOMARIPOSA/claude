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
