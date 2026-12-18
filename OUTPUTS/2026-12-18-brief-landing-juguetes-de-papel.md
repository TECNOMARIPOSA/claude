---
fecha: 2026-12-18
pregunta: Modelar con landing-replicator la landing de craft.epicbundles.in (150+ juguetes de papel imprimibles); el producto del usuario es el mismo
fuentes: [claude/skills/landing-replicator/SKILL.md, WIKI/pagina-de-ventas.md, WIKI/seleccion-y-modelado-de-oferta.md, https://craft.epicbundles.in/]
---
# Brief · Landing «Más de 150 juguetes de papel»

**Original:** pack digital de 150+ juguetes de papel en 3D (animales, robots, autos, personajes, ciencia, castillos…) + 3 bonos (500+ páginas para colorear, guía de taller creativo, pack de motricidad fina). Pago único, ₹296 contra ₹1.899 tachado (~84 %), garantía 7 días, India, en inglés.

## Mapa estructural (replicado sin cambios)
Top bar + 13 secciones + footer + barra fija. **6 CTAs**: hero (1), colección (2), desafío de pantallas (3), oferta (4), CTA final (5), barra fija (6). Sin CTA: creaciones, impacto, 4 pasos, bonos, reseñas, acceso, garantía, FAQ.
Orden: hero (+ tira de 4 pasos) · creaciones reales · colección (carrusel de 8) · impacto en el desarrollo (6) · desafío de pantallas · 4 pasos · 3 bonos · reseñas (6) · acceso instantáneo (4) · oferta · garantía · FAQ (8) · CTA final.

## Qué se cambió y por qué
- **Contador fijo «09:59» no copiado.** Era un valor estático. Se usa el patrón del proyecto: urgencia solo con `DEADLINE` real (vacío = oculta).
- **«Hasta 90 % off» → ahorro en dinero** (`{{savings}}`). El 90 % ni coincidía con los precios, y la wiki manda hablar en dinero, no en porcentaje.
- **Reseñas como placeholders.** Las 6 del original (con cargos como «pediatra») no se pueden verificar y son de otra marca.
- **Claims reducidos:** «60 a 90 minutos de foco» y «respaldado por ciencia» no tienen fuente; se dejaron en versión descriptiva («un buen rato», «proyectos de ciencia»).
- **Mercado:** español rioplatense, A4/Carta, sin UPI/Paytm; medios de pago a completar con los de Impultienda.
- Imágenes: el original solo tiene placeholders vacíos; todas quedan como espacios por llenar.

## Avatar y ángulo (direccional, sin búsquedas web adicionales)
Madre/padre de chicos de 4 a 9 que quiere bajar el tiempo de celular y tablet y no sabe qué ofrecerles. Objeciones: ¿necesito materiales caros?, ¿es difícil?, ¿para qué edad?, ¿llega rápido?
Ángulo: «Cambiá el celular por algo que arman ellos». Titulares alternativos para testear:
1. Cuando apagás la tablet y llega el «me aburro», tené 150 planes listos para imprimir.
2. Más de 150 juguetes de papel en 3D: imprimís, cortás, doblás y a jugar.
3. Juguetes que tus hijos arman solos, sin pantallas y sin gastar en plástico.

## Pendientes del usuario
Precio y precio original en Impultienda · imágenes (hero, 8 colecciones, 3 bonos, oferta, fotos de chicos) · 6 reseñas reales · nombre de marca y email de soporte · medios de pago · confirmar que la garantía de 7 días es la que ofrecés · fecha real si querés urgencia · confirmar que los datos del producto (cantidad de diseños, contenido de los bonos, edades) coinciden con tus archivos · confirmar si el original tenía CTA en otra sección (el reporte lo ubicaba en «bundle»; se puso tras la colección).

Entregable: [[OUTPUTS/2026-12-18-landing-juguetes-de-papel-modelo-craft-epicbundles.txt]]
