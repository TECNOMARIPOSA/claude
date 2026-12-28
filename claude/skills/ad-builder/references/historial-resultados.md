# Historial de resultados

Registro vivo de qué se produjo, qué corrió y qué pasó. **Se lee antes de producir. Se escribe apenas
hay números, en el mismo turno, sin esperar a que lo pidan.**

Sin esto, cada sesión repite los tests de la anterior.

---

## Cómo se usa

**Un bloque por producto**, agrupado por dashboard. El bloque se crea la primera vez que se produce
para ese producto — no hace falta crearlos todos por adelantado.

Plantilla del bloque:

````markdown
## <DASHBOARD> · <Nombre del producto>

- **Dashboard:** `<id>` · TZ `<-3|-4>`
- **Ticket front:** — · **AOV real (UTMify):** — · **CPA medio:** — · **CPA break-even:** —
- **Idioma / mercado:** —
- **Compliance:** riesgos específicos del nicho

| Fecha | ID | Ángulo | NC | Formato | Hook (resumen) | Spend | Ventas | CPA | ROAS | CTR | Hook rate | Veredicto |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | |

**Aprendido:**
- 24/12 (reporte COMPLETO del usuario, 23–24/12, por anuncio; 3 ventas ayer + **5 hoy = 8 compras**, coinciden con el pixel de Meta): **15,72 USD gastados** (ayer 8,01 y hoy 7,71), 5.713 impresiones, 68 clics en el enlace → **CTR 1,19 %**, CPC 0,23, CPM 2,75, 59 visitas (carga 87 %), 15 pagos iniciados, **8 compras → CPA 1,97 USD contra equilibrio 5,52** (ayer 2,67; hoy 1,54). Resultado neto ≈ **+28,4 USD** (8 × 5,52 − 15,72, dólar 1.900, comisión 1.500 fija, sin bumps). Por anuncio: **2Panda** (gancho de pantallas) 9,74 USD (62 % del gasto), 3.817 impresiones, CTR 1,05 %, CPC 0,24, 35 visitas (carga 87,5 %), 10 pagos iniciados, **5 compras a 1,95 USD** (visita → compra 14,3 %); **6-Gato** 3,50 USD, CTR 1,65 %, CPC 0,175, carga 95 %, 3 pagos, 1 compra a 3,50; **8-Panda** 1,46 USD, CTR 1,01 %, 1 compra a 1,46 (2 visitas); **5Zorro** 0,18 USD, 1 clic, 1 compra (anómalo, n = 1). Los otros 12 anuncios con <70 impresiones: sin lectura. **Conversión visita → compra 13,6 %** (8 de 59), visita → pago iniciado 25 %, pago iniciado → compra 53 %: 3–5 veces lo supuesto (2,5–4 %). Con CPM 2,75 y esa conversión el CTR de equilibrio es **~0,4 %** (CPM ÷ (1000 × 5,52 × carga × conversión)); con 5 % de conversión sería ~1,1 %, con 3 % ~1,8 %. Hipótesis: efecto Nochebuena (regalo/actividad de último momento) + oferta con cuenta regresiva en el checkout; puede bajar después del 25/12. Meta valora cada compra en ~7,33 USD (≈1.636 ARS/USD) contra 6,31 a 1.900: su ROAS está inflado ~16 % (ROAS real de 2Panda ≈ 3,24). Acumulado aproximado 19–24/12: ~12 ventas, ~41 USD, CPA ~3,45, neto ≈ +25 USD.
- 05/12: primer anuncio de concepto REG (regalo de Navidad) con estático IMG, no mosaico, para salir del ángulo «cantidad / primera pieza». Vigente hasta el 24/12.
- 04/12: dos anuncios nuevos (H08, H09) con el texto del anuncio de referencia «200+ proyectos paso a paso» y la cifra «+ de 150», sobre las fotos de H06d y H06. Sin «8 en 1» ni portadas. Pendiente: confirmar que la guía tiene +150 proyectos paso a paso; hoy la landing dice +60.
- 01/12: tres variaciones del ganador H06 (a, b, c). Mismo texto exacto y misma estructura; cambian las piezas y la paleta, con piezas simples de principiante y el paso «dibujo → pieza». Textos verificados uno por uno. Van al conjunto propio de H06.
- H20, día 2 (cierre): 11,5 USD, 29 clics (CTR 3,06%), 29 visitas (100% de los clics), 2 pagos iniciados (6,9%), 1 compra; CPA del día 11,5. Acumulado 2 días: 19,69 USD, 62 clics, 52 visitas, 4 pagos iniciados (7,7%), 2 compras, CPA 9,85. Aún < 2× ticket: sin veredicto.
- 20/11: nueva campaña con objetivo mensajes (WhatsApp) para México, Colombia y Chile; H31–H40 (10 anuncios) con link de pago; 2 con precio en el chat, 4 con oferta en el texto, 4 con precio en la imagen. Métrica clave: costo por conversación y compras por conversación.
- 20/11: el precio de venta pasó a US$ 9. Anuncios con precio rehechos por país (H37–H40 v2: MX $169 MXN, CO $35.900 COP, CL $8.490 CLP; conversión aproximada, por confirmar contra el link de pago). Pendiente: actualizar los textos que aún mencionan US$ 14.99 y 50% OFF si ese descuento ya no aplica.
- Tanda 1 (H19, H21, H18, H20; 17–20/11, conjunto): 39,67 USD, 73 visitas, 8 pagos iniciados (11,0%), 2 compras (H19 y H20), CPA 19,84 (ROAS ≈ 0,76 antes de comisiones). Dato dudoso: «clics en el enlace» = 9 con 73 visitas. Tanda 2 (H19a, H19b, H19c, H29): 3,1 USD, 7 clics (CTR 5,88%), 6 visitas, 1 pago iniciado, 1 compra (H29). Sin veredicto: tanda 1 está en 2,6× el ticket y bajo el punto de equilibrio; tanda 2 en 0,2×.
- H19 y H20 fueron los anuncios que vendieron (confirmado 20/11). 20/11: 5 variaciones (H19a–c, H20f–g) + 5 conceptos nuevos (H25–H29: lista de dolores, comparación, 3 pasos, por dentro, progresión).
- Acumulado 3 días (campaña): 30 USD, CPM 14,72, CPC 0,41, CTR 3,36%, 71 visitas, 5 pagos iniciados (7,0%), 2 compras, CPA 15,0 (ROAS ≈ 1,0 antes de comisiones). Día 3 (por diferencia): ~10,3 USD, 19 visitas, 1 pago iniciado, 0 compras. Visita → pago iniciado: 8,7% / 6,9% / ~5,3% por día.
- H20a–H20e (18/11): 5 variantes de H20, cada una cambia una sola cosa (3 láminas distintas, segunda línea, franja verde). Se suben al mismo conjunto del H20.
- H20 (día de venta, ~18/11): gasto del día 8,19 USD, 33 clics, 23 visitas (70% de los clics), 2 pagos iniciados (8,7% de las visitas), 1 compra; la venta vino de H20. Las métricas son de la campaña del día, no solo de H20. Gasto < 2× ticket: no concluir.
- H18–H24 (17/11): siete anuncios con titular que repite el de la landing reconstruida (H18 y H19 son los anuncios «Despeja la mente» con texto nuevo). Entregados en 1:1, 4:5 y 9:16. Siguen siendo DIR-N5.
- H15–H17: tres hooks nuevos sobre la estructura de H09 (autocuidado, sin saber dibujar, cambia el scroll por color). Siguen siendo DIR-N5: si alguno gana, es hook, no ángulo.
- H09 («Despeja la mente pintando», 4:5) **generó una venta** (dato del usuario; sin números de UTMify todavía). H11–H14 son 4 variaciones en 1:1 (formato que sirve en todas las ubicaciones de Meta) con el mismo ángulo, estructura y botón, cambiando 2.ª línea del titular, escena, lámina y gancho. Una venta no valida el ángulo: falta spend y CPA.
- H08–H10: tres hooks de venta directa (deja el celular / despeja la mente / relájate), tres escenas y tres láminas distintas, con la regla de textos grandes para celular. Las tres comparten ángulo DIR-N5: si una gana, cuenta como hook, no como ángulo nuevo.
- H07 v2: el usuario pidió textos más grandes, legibles en celular. Regla de producción para este producto: el texto más pequeño de una imagen 1080×1350 debe medir ≥ 26–27 px (≈ 9 px a 360 px de ancho), titular ≥ 80 px, y menos elementos de texto por pieza. Aplicar también a H03–H06 si se van a usar.
- H07: estilo de la referencia con tablet + hoja; la tablet muestra la portada real del ebook. Ángulo `SIM` (ya existía en la tabla).
- H06: estilo de una imagen de referencia del usuario (hoja a medio pintar con pincel, vela, titular con palabra manuscrita). Ángulo nuevo `CAL` añadido a la nomenclatura; copy sin promesa médica.
- H05 v2: el usuario pidió acercar la hoja y usar una ilustración más realista. Regla: en este producto, hoja grande que se sale del cuadro y lámina realista (paisaje con animales) funcionan mejor que la lámina plana.
- H05: formato de «contenido del producto» (hoja inclinada mitad numerada/mitad pintada + franja de beneficios + categorías), calcado en estructura de la referencia argentina. Usa la lámina más vistosa del ebook. Sin oferta dentro de la imagen.
- Feedback del usuario sobre H03/H04 v1: la imagen debe parecerse más a los anuncios de referencia, con la ilustración como protagonista, y **sin 50% OFF ni bonos dentro de la imagen** (la oferta va en el texto). Regla para próximas piezas de este producto. v2 aplica esto: hoja grande mitad numerada/mitad pintada con lámina real del ebook.
- H04 abre un ángulo nuevo (`REG`, agregado a la nomenclatura) con la estructura de los anuncios argentinos 2 y 4; escena de hogar con lámina real del ebook enmarcada. Se quitó «Día de la Madre» por ser fecha local.
- H03 toma el gancho del anuncio argentino 5 (celular «solo un minuto»), con diseño propio de marca (verde oliva + durazno, Fraunces) y una página real del ebook sobre la hoja. Si H03 y H02 comparten ángulo (PSL-N2), el ángulo es el mismo y cambia el hook: no cuentan como ángulos distintos.
- (prosa — vale más que la tabla)

**Sin atribuir:** anuncios que corrieron sin nomenclatura y no se pueden asignar a ningún ángulo.
````

Reglas:

- Los montos van en **USD ya convertidos** (UTMify los devuelve en centavos).
- `Hook rate` y retención solo aplican a video; en estáticos va `—`.
- Ninguna celda se completa "a ojo". Si el dato no está, va `—`.
- El veredicto sale de la tabla de `utmify-mapa.md` §4.
- **❌ mata el anuncio, nunca el ángulo.** Un ángulo se marca perdedor solo con ≥3 creativos
  distintos y gasto acumulado ≥ CPA break-even sin ventas — y eso se anota en **Aprendido**, no en la
  columna de veredicto.

Veredictos: ✅ Validado · 🟢 Vende · ⏳ En testeo · ❌ Descartar · 🔁 Fatigado · ⚠️ Inconcluso.

---

## Índice de bloques

*(vacío — se agrega un renglón por cada producto al crear su bloque)*


## LATAM · Calma en colores

- **Dashboard:** — · **Idioma / mercado:** español neutro, Latinoamérica
- **Ticket front:** 15 USD (precio normal 30 USD) · AOV real: — · CPA medio: — · CPA break-even: —
- **Compliance:** bienestar/estrés: sin promesa médica ni «cura»; prueba social solo con citas reales

| Fecha | ID | Ángulo | NC | Formato | Hook (resumen) | Spend | Ventas | CPA | ROAS | CTR | Hook rate | Veredicto |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-05 | PSL-N2_IMG_H01_v1 | Problema–solución | N2 | Estático 4:5 | «¿Terminas el día con la cabeza a mil?» | — | — | — | — | — | — | ⏳ Sin correr (reemplazada por H02) |
| 2026-11-05 | PSL-N2_IMG_H02_v1 | Problema–solución («tiempo para ti») | N2 | Estático 4:5 | «Un té. Unos colores. Una ilustración.» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-05 | PSL-N2_IMG_H03_v2 | Problema–solución («celular: un minuto → una hora») | N2 | Estático 4:5 | «Solo un minuto en el celular… y pasó una hora.» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-05 | REG-N3_IMG_H04_v2 | Regalo («no termina en un cajón, termina en tu pared») | N3 | Estático 4:5 | «Un regalo que no termina en un cajón: termina en tu pared.» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-05 | DIR-N4_IMG_H05_v2 | Venta directa («qué incluye») | N4 | Estático 4:5 | «Más de 100 ilustraciones para pintar por números» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-05 | CAL-N2_IMG_H06_v1 | Calma («dale un respiro a tu mente») | N2 | Estático 4:5 | «Dale un respiro a tu mente pintando» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-05 | SIM-N3_IMG_H07_v2 | Simplicidad («sin experiencia ni materiales especiales») | N3 | Estático 4:5 | «¡Pinta tu propia obra de arte!» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-05 | DIR-N5_IMG_H08_v1 | Venta directa («deja el celular») | N5 | Estático 4:5 | «Deja el celular y pinta un rato» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-05 | DIR-N5_IMG_H09_v1 | Venta directa («despeja la mente») | N5 | Estático 4:5 | «Despeja la mente pintando» | 27 | 1 | 27,00 | 0,56x | — (83 clics; CPC 0,31) | — | ⏳ En testeo · **vendió 1** (3 días; 70 visitas, 6 pagos iniciados) |
| 2026-11-05 | DIR-N5_IMG_H10_v1 | Venta directa («relájate») | N5 | Estático 4:5 | «Relájate con un ritual de colores» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-08 | DIR-N5_IMG_H11_v1 | Venta directa (variación de H09: «pintando») | N5 | Estático 1:1 | «Despeja la mente pintando» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-08 | DIR-N5_IMG_H12_v1 | Venta directa (variación de H09: «sin pantallas») | N5 | Estático 1:1 | «Despeja la mente sin pantallas» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-08 | DIR-N5_IMG_H13_v1 | Venta directa (variación de H09: «en 30 minutos») | N5 | Estático 1:1 | «Despeja la mente en 30 minutos» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-08 | DIR-N5_IMG_H14_v1 | Venta directa (variación de H09: «con una pausa») | N5 | Estático 1:1 | «Despeja la mente con una pausa» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-08 | DIR-N5_IMG_H15_v1 | Venta directa (hook nuevo: autocuidado) | N5 | Estático 1:1 | «Regálate 30 minutos solo para ti» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-08 | DIR-N5_IMG_H16_v1 | Venta directa (hook nuevo: sin saber dibujar) | N5 | Estático 1:1 | «Pinta sin saber dibujar» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-08 | DIR-N5_IMG_H17_v1 | Venta directa (hook nuevo: cambia el scroll) | N5 | Estático 1:1 | «Cambia el scroll por color» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-17 | DIR-N5_IMG_H18_v1 | Venta directa (titular alineado con la landing reconstruida) | N5 | Estático 1:1, 4:5 y 9:16 | «Cambia el celular por 30 minutos de calma (hero de la landing)» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-17 | DIR-N5_IMG_H19_v1 | Venta directa (titular alineado con la landing reconstruida) | N5 | Estático 1:1, 4:5 y 9:16 | «30 minutos de calma sin tener que meditar» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-17 | DIR-N5_IMG_H20_v1 | Venta directa (titular alineado con la landing reconstruida) | N5 | Estático 1:1, 4:5 y 9:16 | «¿Cabeza a mil? 30 minutos de calma» | 8,19 (día; total campaña) | 1 | 8,19 | ≈1,8x (15 USD; antes de comisiones) | 5,75% (33 clics; CPC 0,25; CPM 14,36) | — | ⏳ En testeo · **trajo la 1ª venta de la tanda H18–H24** · muestra mínima (23 visitas, 2 pagos iniciados = 8,7%, 1 compra) |
| 2026-11-17 | DIR-N5_IMG_H21_v1 | Venta directa (titular alineado con la landing reconstruida) | N5 | Estático 1:1, 4:5 y 9:16 | «¿Meditar no es lo tuyo? Pinta por números» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-17 | DIR-N5_IMG_H22_v1 | Venta directa (titular alineado con la landing reconstruida) | N5 | Estático 1:1, 4:5 y 9:16 | «Cero decisiones, solo sigue los números» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-17 | DIR-N5_IMG_H23_v1 | Venta directa (titular alineado con la landing reconstruida) | N5 | Estático 1:1, 4:5 y 9:16 | «Cambia el scroll por 30 minutos de calma» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-17 | DIR-N5_IMG_H24_v1 | Venta directa (titular alineado con la landing reconstruida) | N5 | Estático 1:1, 4:5 y 9:16 | «Un descanso para tu mente pintando por números» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-18 | DIR-N5_IMG_H20a_v1 | Venta directa (variante de H20: Lámina Santorini, misma copia que H20) | N5 | Estático 1:1, 4:5 y 9:16 | «¿Cabeza a mil?» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-18 | DIR-N5_IMG_H20b_v1 | Venta directa (variante de H20: Lámina lavanda, misma copia que H20) | N5 | Estático 1:1, 4:5 y 9:16 | «¿Cabeza a mil?» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-18 | DIR-N5_IMG_H20c_v1 | Venta directa (variante de H20: Lámina Torre Eiffel, misma copia que H20) | N5 | Estático 1:1, 4:5 y 9:16 | «¿Cabeza a mil?» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-18 | DIR-N5_IMG_H20d_v1 | Venta directa (variante de H20: H20 con segunda línea «pinta por números») | N5 | Estático 1:1, 4:5 y 9:16 | «¿Cabeza a mil?» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-18 | DIR-N5_IMG_H20e_v1 | Venta directa (variante de H20: H20 con franja «Sin meditar · sin saber dibujar») | N5 | Estático 1:1, 4:5 y 9:16 | «¿Cabeza a mil?» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-20 | DIR-N5_IMG_H19a_v1 | Venta directa (variante: «¿Cabeza a mil?» + «sin tener que meditar») | N5 | Estático 1:1, 4:5 y 9:16 | «¿Cabeza a mil? / sin tener que meditar» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-20 | DIR-N5_IMG_H19b_v1 | Venta directa (variante: frases invertidas) | N5 | Estático 1:1, 4:5 y 9:16 | «Sin tener que meditar / 30 minutos de calma» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-20 | DIR-N5_IMG_H19c_v1 | Venta directa (variante: lámina Machu Picchu) | N5 | Estático 1:1, 4:5 y 9:16 | «30 minutos de calma / sin tener que meditar» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-20 | DIR-N5_IMG_H20f_v1 | Venta directa (variante: lámina Ha Long) | N5 | Estático 1:1, 4:5 y 9:16 | «¿Cabeza a mil? / 30 minutos de calma» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-20 | DIR-N5_IMG_H20g_v1 | Venta directa (variante: botón «Empieza hoy tus 30 minutos») | N5 | Estático 1:1, 4:5 y 9:16 | «¿Cabeza a mil? / 30 minutos de calma» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-20 | PSL-N2_IMG_H25_v1 | Problema–solución (concepto nuevo: lista «¿Te pasa que…?») | N2 | Estático 1:1, 4:5 y 9:16 | «¿Te pasa que…?» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-20 | PSL-N3_IMG_H26_v1 | Problema–solución (concepto nuevo: meditar vs. pintar por números) | N3 | Estático 1:1, 4:5 y 9:16 | «Meditar vs. pintar por números» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-20 | SIM-N3_IMG_H27_v1 | Simplicidad (concepto nuevo: 3 pasos) | N3 | Estático 1:1, 4:5 y 9:16 | «Tu calma en 3 pasos» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-20 | CUR-N3_IMG_H28_v1 | Curiosidad (concepto nuevo: por dentro del libro) | N3 | Estático 1:1, 4:5 y 9:16 | «Así se ve por dentro» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-20 | TRA-N3_IMG_H29_v1 | Transformación (concepto nuevo: de números a obra) | N3 | Estático 1:1, 4:5 y 9:16 | «De números a obra de arte» | 3,1 | 1 | 3,10 | — | 5,88% | — | ⏳ En testeo · **vendió 1** (7 clics, 6 visitas, 1 pago iniciado); muestra mínima |
| 2026-11-20 | PSL-N3_VOZ_H30_v1 | Problema–solución (video: meditar no funcionó → efecto manos ocupadas; versión LATAM del anuncio que corre en Argentina) | N3 | Video 9:16, 31 s, subtitulado, sin voz | «Guarda el celular un rato» | — | — | — | — | — | — | ⏳ Sin correr |
| 2026-11-20 | PSL-N3_VOZ_H30_v2 | Problema–solución (mismo guion que H30 v1; imagen: mano pintando la lámina sobre foto de mesa) | N3 | Video 9:16, 31 s, subtitulado, sin voz | «Guarda el celular un rato» | — | — | — | — | — | — | ⏳ Sin correr · v1 se mantiene (no se sobrescribe) |
| 2026-11-20 | PSL-N2_IMG_H31_v1 | Mensajes WhatsApp · opción 1 (precio en el chat): cabeza a mil | N2 | Estático 1:1, 4:5 y 9:16 | «¿Cabeza a mil? / 30 minutos de calma» | — | — | — | — | — | — | ⏳ Sin correr (objetivo mensajes) |
| 2026-11-20 | PSL-N2_IMG_H32_v1 | Mensajes WhatsApp · opción 1: sin tener que meditar | N2 | Estático 1:1, 4:5 y 9:16 | «Sin tener que meditar / pinta por números» | — | — | — | — | — | — | ⏳ Sin correr (objetivo mensajes) |
| 2026-11-20 | CAL-N2_IMG_H33_v1 | Mensajes WhatsApp · oferta en el texto: cambia el scroll | N2 | Estático 1:1, 4:5 y 9:16 | «Cambia el scroll / por 30 minutos de calma» | — | — | — | — | — | — | ⏳ Sin correr (objetivo mensajes) |
| 2026-11-20 | SIM-N3_IMG_H34_v1 | Mensajes WhatsApp · oferta en el texto: 3 pasos | N3 | Estático 1:1, 4:5 y 9:16 | «Pídelo por WhatsApp en 3 pasos» | — | — | — | — | — | — | ⏳ Sin correr (objetivo mensajes) |
| 2026-11-20 | PSL-N2_IMG_H35_v1 | Mensajes WhatsApp · oferta en el texto: «¿Te pasa que…?» | N2 | Estático 1:1, 4:5 y 9:16 | «¿Te pasa que…?» | — | — | — | — | — | — | ⏳ Sin correr (objetivo mensajes) |
| 2026-11-20 | CUR-N3_IMG_H36_v1 | Mensajes WhatsApp · oferta en el texto: por dentro | N3 | Estático 1:1, 4:5 y 9:16 | «Así se ve por dentro» | — | — | — | — | — | — | ⏳ Sin correr (objetivo mensajes) |
| 2026-11-20 | DIR-N5_IMG_H37_v1 | Mensajes WhatsApp · precio en la imagen: producto | N5 | Estático 1:1, 4:5 y 9:16 | «Calma en Colores · US$ 14.99» | — | — | — | — | — | — | ⏳ Sin correr (objetivo mensajes) |
| 2026-11-20 | DIR-N5_IMG_H38_v1 | Mensajes WhatsApp · precio en la imagen: 50% OFF | N5 | Estático 1:1, 4:5 y 9:16 | «50% OFF solo hoy · US$ 14.99» | — | — | — | — | — | — | ⏳ Sin correr (objetivo mensajes) |
| 2026-11-20 | DIR-N5_IMG_H39_v1 | Mensajes WhatsApp · precio en la imagen: +100 ilustraciones | N5 | Estático 1:1, 4:5 y 9:16 | «+100 ilustraciones por solo US$ 14.99» | — | — | — | — | — | — | ⏳ Sin correr (objetivo mensajes) |
| 2026-11-20 | DIR-N5_IMG_H40_v1 | Mensajes WhatsApp · precio en la imagen: todo incluido | N5 | Estático 1:1, 4:5 y 9:16 | «Todo esto por US$ 14.99» | — | — | — | — | — | — | ⏳ Sin correr (objetivo mensajes) |
| 2026-11-20 | DIR-N5_IMG_H37_v2_MX | Mensajes WhatsApp · precio en la imagen (producto con precio) · México $169 MXN | N5 | Estático 1:1, 4:5 y 9:16 | «producto con precio» | — | — | — | — | — | — | ⏳ Sin correr · reemplaza v1 |
| 2026-11-20 | DIR-N5_IMG_H38_v2_MX | Mensajes WhatsApp · precio en la imagen (precio especial) · México $169 MXN | N5 | Estático 1:1, 4:5 y 9:16 | «precio especial» | — | — | — | — | — | — | ⏳ Sin correr · reemplaza v1 |
| 2026-11-20 | DIR-N5_IMG_H39_v2_MX | Mensajes WhatsApp · precio en la imagen (+100 ilustraciones) · México $169 MXN | N5 | Estático 1:1, 4:5 y 9:16 | «+100 ilustraciones» | — | — | — | — | — | — | ⏳ Sin correr · reemplaza v1 |
| 2026-11-20 | DIR-N5_IMG_H40_v2_MX | Mensajes WhatsApp · precio en la imagen (todo incluido) · México $169 MXN | N5 | Estático 1:1, 4:5 y 9:16 | «todo incluido» | — | — | — | — | — | — | ⏳ Sin correr · reemplaza v1 |
| 2026-11-20 | DIR-N5_IMG_H37_v2_CO | Mensajes WhatsApp · precio en la imagen (producto con precio) · Colombia $35.900 COP | N5 | Estático 1:1, 4:5 y 9:16 | «producto con precio» | — | — | — | — | — | — | ⏳ Sin correr · reemplaza v1 |
| 2026-11-20 | DIR-N5_IMG_H38_v2_CO | Mensajes WhatsApp · precio en la imagen (precio especial) · Colombia $35.900 COP | N5 | Estático 1:1, 4:5 y 9:16 | «precio especial» | — | — | — | — | — | — | ⏳ Sin correr · reemplaza v1 |
| 2026-11-20 | DIR-N5_IMG_H39_v2_CO | Mensajes WhatsApp · precio en la imagen (+100 ilustraciones) · Colombia $35.900 COP | N5 | Estático 1:1, 4:5 y 9:16 | «+100 ilustraciones» | — | — | — | — | — | — | ⏳ Sin correr · reemplaza v1 |
| 2026-11-20 | DIR-N5_IMG_H40_v2_CO | Mensajes WhatsApp · precio en la imagen (todo incluido) · Colombia $35.900 COP | N5 | Estático 1:1, 4:5 y 9:16 | «todo incluido» | — | — | — | — | — | — | ⏳ Sin correr · reemplaza v1 |
| 2026-11-20 | DIR-N5_IMG_H37_v2_CL | Mensajes WhatsApp · precio en la imagen (producto con precio) · Chile $8.490 CLP | N5 | Estático 1:1, 4:5 y 9:16 | «producto con precio» | — | — | — | — | — | — | ⏳ Sin correr · reemplaza v1 |
| 2026-11-20 | DIR-N5_IMG_H38_v2_CL | Mensajes WhatsApp · precio en la imagen (precio especial) · Chile $8.490 CLP | N5 | Estático 1:1, 4:5 y 9:16 | «precio especial» | — | — | — | — | — | — | ⏳ Sin correr · reemplaza v1 |
| 2026-11-20 | DIR-N5_IMG_H39_v2_CL | Mensajes WhatsApp · precio en la imagen (+100 ilustraciones) · Chile $8.490 CLP | N5 | Estático 1:1, 4:5 y 9:16 | «+100 ilustraciones» | — | — | — | — | — | — | ⏳ Sin correr · reemplaza v1 |
| 2026-11-20 | DIR-N5_IMG_H40_v2_CL | Mensajes WhatsApp · precio en la imagen (todo incluido) · Chile $8.490 CLP | N5 | Estático 1:1, 4:5 y 9:16 | «todo incluido» | — | — | — | — | — | — | ⏳ Sin correr · reemplaza v1 |

**Aprendido:**
- H02 calibrada con el copy y las imágenes reales de los 5 anuncios argentinos (pasados por el usuario). Foto de portada real del usuario.
- Primera pieza (H01) hecha sin poder leer los 5 anuncios de referencia de Argentina (la Biblioteca de Meta devolvió 403). Pendiente calibrar con su copy real.

**Lectura de campaña — Calma en colores LATAM (3 días, datos pasados por el usuario, sin desglose por anuncio):**
Inversión 30 USD · clics en el enlace 82 · visitas a la landing 84 · carga de landing 84% · ventas 1 · facturación 15 USD · CPC reportado 0,30 (30÷82 da 0,37) · CPV 0,357 · conversión reportada 1,45% (1÷84 da 1,19%) · ROAS reportado 0,61x (15÷30 da 0,50x). **Cifras que no cuadran entre sí: confirmar contra UTMify antes de decidir.**
CPA real = 30 USD vs. break-even ≈ 13 y CPA medio ≈ 7,5 → **no rentable todavía, pero muestra de 1 venta / 84 visitas: ⏳ en testeo, no ❌.** Anuncios sin ID atribuible → «sin atribuir» hasta tener el nombre de cada anuncio.
Hipótesis a revisar primero (no conclusiones): (1) la carga de la landing (84% implica que ~16% de los clics no llega a ver la página; imágenes PNG pesadas de 2K en hosting externo); (2) conversión de landing ~1,2–1,5% frente al objetivo de la metodología; (3) que el tráfico llegue con la oferta que el anuncio promete.

**Lectura por anuncio — H09 «Despeja la mente pintando» (4:5), 3 días, datos del usuario:** gasto 27 USD · 83 clics · 70 visitas a la página · 6 pagos iniciados · 1 venta (15 USD) · CPC 0,31 · conversión 1,43% (1÷70 ✓) · ROAS 15÷27 = 0,56x · CPA 27 USD.
Embudo: 83 clics → 70 visitas (84%) → 6 pagos iniciados (8,6% de las visitas) → 1 compra (**16,7% de los inicios; la referencia de `WIKI/diagnostico-de-checkout.md` es 25–30%**). Costo por pago iniciado ≈ 4,50 USD.
Conclusión provisoria: el anuncio sí trae tráfico que llega al pago (6 inicios con 27 USD); **la fuga está entre «pago iniciado» y «compra»**, no en el clic. Muestra: 6 inicios; no es concluyente. Esta lectura sustituye a la lectura agregada anterior (30 USD / 84 visitas), cuyas cifras no cuadraban con esta.


## ARG · Brillo Propio

- **Dashboard:** — · **Idioma / mercado:** español rioplatense, Argentina
- **Ticket front:** 16.900 ARS (neto 15.360, 91%) · AOV real: 16.900 · CPA medio: 8.450 ARS ≈ 4,0 USD · CPA break-even: 15.360 ARS ≈ **7,3 USD** (dólar tarjeta 2.100)
- **Compliance:** nicho dinero/manualidades: sin promesa de ingresos ni cifras; solo citas reales; sin «miles de personas»; correr aislado de la cuenta que sostiene la facturación

| Fecha | ID | Ángulo | NC | Formato | Hook (resumen) | Spend | Ventas | CPA | ROAS | CTR | Hook rate | Veredicto |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 25/11 | texto A | TRA | N2 | texto | «De un dibujo en una hoja a una pieza que podés llevar puesta» | — | — | — | — | — | — | sin correr |
| 25/11 | texto B | SIM | N2 | texto | «Si nunca bordaste, este es un buen lugar para empezar» | — | — | — | — | — | — | sin correr |
| 25/11 | texto C | REG | N2 | texto | «Este fin de año, regalá algo hecho por vos» | — | — | — | — | — | — | sin correr |
| 26/11 | TRA-N2_VOZ_H01_v1 | TRA | N2 | VOZ | «De un dibujo en una hoja a una pieza que podés llevar puesta» (= Video 2, 55 s, mismas tomas que el Video 1) | 22,05 | 3 | 7,35 | ~1,0 | ~4,8% | — | 🟢 vende, justo en break-even |
| 26/11 | DIR-N4_VOZ_H02_v1 | DIR | N4 | VOZ | «Aprendé joyería bordada desde cero… tu primera pieza esta semana» (= Video 1, 51 s, broches caracola/estrella) | 2,47 | 0 | — | — | ~6% | — | ⏳ en testeo (clic → LPV 35%) |
| 26/11 | SIM-N3_VOZ_H03_v1 | SIM | N3 | VOZ | «Si te gustaría aprender algo nuevo con las manos, desde casa» | — | — | — | — | — | — | sin correr |
| 26/11 | DIR-N4_MOS_H04_v1 | DIR | N4 | MOS | «+60 diseños para imprimir · paso a paso» (collage de 5 piezas) = Imagen 1 | 6,60 | 0 | — | — | ~3,0% | — | ⏳ al límite: pasó el CPA medio; ❌ al llegar a 7,3 USD sin venta |
| 26/11 | DIR-N4_MOS_H05_v1 | DIR | N4 | MOS | «10 tipos de joyería y accesorios · + 5 bonos incluidos» = Imagen 2 (dice 10, la oferta tiene 9) | 0 | — | — | — | — | — | sin gasto en 2 días |
| 26/11 | VEL-N2_MOS_H06_v1 | VEL | N2 | MOS | «Tu primera pieza esta semana · desde cero» (1:1, collage de proceso) = Imagen 3 | 3,85 | 2 | 1,93 | ~3,8 | ~6,4% | — | 🟢 vende (el que da ganancia) |
| 27/11 | SIM-N3_MOS_H07_v1 | SIM | N3 | MOS | «Paso a paso · aros, dijes y llaveros · desde cero» (abejita, corazón, flor, cerezas) = Imagen 4 | 2,97 | 0 | — | — | ~2,2% | — | ⏳ en testeo (corte a ~4 USD) |
| 01/12 | VEL-N2_MOS_H06a_v1 | VEL | N2 | MOS | variación de H06: corazones, rosa y coral | — | — | — | — | — | — | sin correr |
| 01/12 | VEL-N2_MOS_H06b_v1 | VEL | N2 | MOS | variación de H06: hojas y libélula, verde y turquesa | — | — | — | — | — | — | sin correr |
| 01/12 | VEL-N2_MOS_H06c_v1 | VEL | N2 | MOS | variación de H06: luna y estrella, azul y dorado | — | — | — | — | — | — | sin correr |
| 01/12 | VEL-N2_MOS_H06d_v1 | VEL | N2 | MOS | variación de H06 con los diseños del carrusel: gota lila, media luna con perlas, broche de loro | — | — | — | — | — | — | sin correr |
| 04/12 | DIR-N4_MOS_H08_v1 | DIR | N4 | MOS | «+ de 150 proyectos paso a paso» (fotos de H06d; texto modelado del anuncio «200+ proyectos» de LATAM) | — | — | — | — | — | — | reemplazado por v2 |
| 04/12 | DIR-N4_MOS_H08_v2 | DIR | N4 | MOS | igual a v1 con franja «Artesanías en mostacillas» | — | — | — | — | — | — | reemplazado por v3 |
| 04/12 | DIR-N4_MOS_H08_v3 | DIR | N4 | MOS | igual a v2 sin la mano apuntando | — | — | — | — | — | — | sin correr |
| 04/12 | DIR-N4_MOS_H09_v1 | DIR | N4 | MOS | «+ de 150 proyectos paso a paso» (fotos de H06) | — | — | — | — | — | — | reemplazado por v2 |
| 04/12 | DIR-N4_MOS_H09_v2 | DIR | N4 | MOS | igual a v1 con franja «Artesanías en mostacillas» | — | — | — | — | — | — | reemplazado por v3 |
| 04/12 | DIR-N4_MOS_H09_v3 | DIR | N4 | MOS | igual a v2 sin la mano apuntando | — | — | — | — | — | — | sin correr |
| 05/12 | REG-N2_IMG_H10_v1 | REG | N2 | IMG | «Esta Navidad · regalá algo hecho por vos» (caja de regalo con aros y broche de loro) | — | — | — | — | — | — | sin correr |

**Aprendido:**
- 05/12: acumulado 86 USD, $165.000 netos, precio $18.900. ROAS neto 0,91 con dólar 2.100 (≈10 ventas, CPA ~8,6 contra equilibrio 8,18). Desde el día 3, ~47,8 USD para ~5 ventas (estimado). Los 5 ventas del día 1 fueron la excepción: el costo por visita de 0,31 y 3,8 % de conversión predicen ~1 venta por día. Análisis en `OUTPUTS/2026-12-05-analisis-brillo-propio-86-usd-caida-ventas.md`.
- 01/12: primera lectura real (días 1–2, 29 USD, 1 conjunto con 6 anuncios; gastaron Imagen 1, 3 y 4 y Video 1 y 2). Campaña: 142 clics, 95 LPV (carga 67% según Meta, 92% según el trackeador), 11 inicios de pago, 5 ventas (todas el día 1), CPA 5,80 USD. El día 2, la visita → inicio de pago cayó de 23,5% a 4,9%. Por anuncio: Imagen 3 con 3,66 USD, 4 inicios de pago y 2 ventas; Video 2 con 72% del gasto, 5 inicios de pago y 3 ventas; Video 1 con carga del 35%. **Día 0 (landing A, v7 modelo Colombia):** 9,20 USD, 36 LPV, 3 inicios de pago, 0 ventas; la Imagen 1 se llevó 4,80. Acumulado 3 días: 38,2 USD, 5 ventas, CPA 7,64, 10,7% visita → pago. Con dólar tarjeta 2.100: gasto 80.220 ARS contra 76.800 netos, ROAS neto 0,96 (break-even). La Imagen 3 da la ganancia, el Video 2 empata y los otros tres suman ~12 USD de test sin venta. Imagen 1 lleva 6,60 USD sin venta: se corta a 7,3 USD. Mapeo confirmado: Imagen 1 = H04, Imagen 3 = H06, Imagen 4 = H07, Video 1 = voz H02. Ventas del día 1 aprobadas, neto 15.360 ARS por venta. La caída del día 2 se concentra en el Video 2 (CPC más barato y menos inicios de pago). La Imagen 3 es la mejor y el CBO le da poco presupuesto. Video 2 = voz H01 e Imagen 2 = H05 (sin gasto). **Los dos videos usan las mismas tomas** (caracola, estrella, piano) y solo cambia la voz: H01 vendió 3 y H02 tuvo clic → LPV de 35%. Señal a favor del gancho TRA «De un dibujo en una hoja…», con muestra chica. Ninguno de los dos tiene texto en pantalla, y las tomas son broches, no los aros ni los collares que promete la voz. Análisis en `OUTPUTS/2026-12-01-analisis-campana-brillo-propio-dias-1-2.md`.
- 27/11: cuarto mosaico (H07, 1:1) con piezas chicas y simpáticas pedidas por el usuario (aros de abejita, dije de corazón, llavero de flor, aros de cerezas y una cereza en proceso). Mensaje nuevo: paso a paso y desde cero con aros, dijes y llaveros; sin cifras ni precio. Ángulo SIM; si funciona, probar el mismo esqueleto con otros motivos.
- 26/11: tres mosaicos estáticos (H04–H06) adaptados de la imagen de un producto similar que el usuario vende en LATAM («8 en 1 · artesanías en chaquira · 200+ proyectos»): collage de 5 piezas + tarjeta central con la cifra grande + tira de portadas. Mismo esqueleto, tres mensajes (cantidad de diseños, cantidad de tipos y bonos, plazo). Sin precio. Textos verificados uno por uno. H04 y H05 comparten ángulo DIR: si uno gana, cuenta como hook; H06 es otro ángulo (VEL). Los tres en 1:1 por pedido del usuario: todas las imágenes de este producto van en 1:1.
- 26/11: tres audios de voz en off (H01–H03, ~53–61 s) modelados desde los tres videos de CasaFeliz (64, 101 y 75 s). Mismo cuerpo, distinta entrada. Se descartó todo lo que el producto no tiene (certificado, soporte, Excel, proveedores, 10 tutoriales, descuento) y toda prueba con cifras. Archivos en `CREATIVOS/entregas/2026-11-26/ARG-brillo-propio/`.
- 25/11: tres textos modelados desde el anuncio de video de CasaFeliz (punch needle, 64 s, ángulo ECO + SIM con historia de pedidos). Se tomó la estructura y se cambió ángulo, protagonista, prueba y cierre. Archivos en `CREATIVOS/entregas/2026-11-25/ARG-brillo-propio/`; audio transcripto en `CREATIVOS/swipe/`. Falta asignar IDs completos cuando haya creativo (imagen o video).

**Sin atribuir:** —

## (dashboard por definir) · Juguetes de papel 3D (2000+)

- **Dashboard:** — · TZ —
- **Ticket front:** 11.990 (ARS, plataforma Impultienda) · **AOV real (UTMify):** — · **CPA medio:** 4,82 USD (7 ventas, 33,74 USD, 19–23/12) · **CPA break-even:** 5,52 USD (venta neta 10.490 ARS = 11.990 − 1.500 de comisión, dólar 1.900; ROAS de equilibrio 1,14)
- **Idioma / mercado:** español rioplatense (Argentina)
- **Compliance:** producto infantil. Sin precio en la imagen (pedido del usuario). Sin promesas médicas: los beneficios son de actividad («estimula», «mejora el enfoque») y conviene suavizarlos si Meta rechaza. Sin personajes ni marcas registradas en las figuras.

| Fecha | ID | Ángulo | NC | Formato | Hook (resumen) | Spend | Ventas | CPA | ROAS | CTR | Hook rate | Veredicto |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 20/12 | AUT-N3_IMG_H01_v1 | Autonomía | N3 | IMG 4:5 | «¡Lo armaron ellos solos!» — niño con dragón de papel | — | — | — | — | — | — | ⏳ sin correr |
| 20/12 | AUT-N3_IMG_H02_v1 | Autonomía | N3 | IMG 4:5 | Igual, versión niña | — | — | — | — | — | — | ⏳ sin correr |
| 20/12 | AUT-N3_IMG_H01_v3 | Autonomía | N3 | IMG 4:5 | Edición de la referencia (mismo encuadre y figura), niño moreno claro | — | — | — | — | — | — | ⏳ sin correr |
| 20/12 | AUT-N3_IMG_H02_v2 | Autonomía | N3 | IMG 4:5 | Edición de la referencia, niña, textos más llamativos | — | — | — | — | — | — | ⏳ sin correr |
| 20/12 | SIM-N3_IMG_H03_v1 | Simplicidad | N3 | IMG 4:5 | «¡De una hoja plana a la magia 3D!» — hoja desplegada → elefante armado | — | — | — | — | — | — | ⏳ sin correr |
| 20/12 | SIM-N3_IMG_H04_v1 | Simplicidad | N3 | IMG 4:5 | Igual que H03 con panda y colores de texto de la referencia | — | ✅ con ventas | — | — | — | — | ganador (sin cifras aún) |
| 20/12 | SIM-N3_IMG_H05_v1 | Simplicidad | N3 | IMG 4:5 | Igual que H04 con gato gris | — | ✅ con ventas | — | — | — | — | ganador (sin cifras aún) |
| 20/12 | PSL-N3_IMG_H06_v1 | Problema–solución | N3 | IMG 4:5 | «Juego STEM sin pantallas que desarrolla el enfoque» — mamá e hija armando | — | — | — | — | — | — | ⏳ sin correr |
| 20/12 | PSL-N3_IMG_H06_v2 | Problema–solución | N3 | IMG 4:5 | Igual que v1 cambiando «STEM» por «Ciencia y construcción» | — | — | — | — | — | — | ⏳ sin correr |
| 20/12 | PSL-N3_IMG_H07_v1 | Problema–solución | N3 | IMG 4:5 | Igual que H06 v2 con papá e hijo, figuras: auto, robot, cohete, castillo | — | — | — | — | — | — | ⏳ sin correr |
| 20/12 | REG-N3_IMG_H08_v1 | Regalo / momento compartido | N3 | IMG 4:5 | «¡Un regalo que arman ellos solos!» — niño con Papá Noel de papel, vigente hasta el 25/12 | — | — | — | — | — | — | ⏳ sin correr |
| 20/12 | AUT-N3_TUT_H09_v1 | Autonomía | N3 | TUT 4:5 | «¡Que construya su propio mundo!» — pasos 1-2-3 con hoja → dinosaurio | — | — | — | — | — | — | ⏳ sin correr |
| 20/12 | REG-N3_IMG_H10_v1 | Regalo (económico) | N3 | IMG 4:5 | «El regalo de Navidad que no cuesta una fortuna» — niña con reno de papel | — | — | — | — | — | — | ⏳ sin correr |
| 20/12 | PSL-N3_IMG_H11_v1 | Problema–solución (pantallas) | N3 | IMG 4:5 | «¿Mucha pantalla? Dale algo para armar» — zorro, mismo esqueleto que panda/gato (H04/H05), tablet apagada al costado. Pedido por CTR 1,2–1,5 % | — | — | — | — | — | — | ⏳ sin correr |
| 20/12 | PSL-N3_IMG_H12_v1 | Problema–solución (pantallas) | N3 | IMG 4:5 | «¿Mucha pantalla? Dale algo para armar» — panda (misma base que H04, que ya vendió) | — | — | — | — | — | — | ⏳ sin correr |
| 20/12 | PSL-N3_IMG_H13_v1 | Problema–solución (pantallas) | N3 | IMG 4:5 | «¿Mucha pantalla? Dale algo para armar» — tigre (inspirado en el esqueleto del panda; no es copia del tigre del ejemplo original) | — | — | — | — | — | — | ⏳ sin correr |
| 20/12 | PSL-N3_IMG_H13_v2 | Problema–solución (pantallas) | N3 | IMG 4:5 | Igual que H13 v1 con el tigre del anuncio de ejemplo del usuario (naranja vivo, rayas finas, boca abierta con lengua rosa) | — | — | — | — | — | — | ⏳ sin correr |
| 20/12 | PSL-N3_VID_H14_clip1_v1 | Problema–solución (pantallas) | N3 | VID 3:4 · 4 s | Clip 1 de 2: la hoja plana del tigre se pliega sola hasta el cuerpo sin cabeza (Seedance 2.6, 720p, sin audio, 28 créditos). Falta clip 2 (cabeza + pose final) y texto en edición | — | — | — | — | — | — | ⏳ sin correr |
| 20/12 | PSL-N3_VID_H14_completo_v1 | Problema–solución (pantallas) | N3 | VID 3:4 · 8 s | Clip 1 + clip 2 empalmados: hoja plana del tigre → cuerpo → cabeza → tigre terminado (Seedance 2.6, 720p, sin audio, 56 créditos). Versión con texto: `..._VID_H14_texto_v1.mp4` (título 0–3,5 s, globo «+2000» desde 3,6 s, botón desde 5,6 s; hecho con ffmpeg) | — | — | — | — | — | — | ⏳ sin correr |
| 21/12 | PSL-N3_VID_H14_IG-9x16_v1 | Problema–solución (pantallas) | N3 | VID 9:16 · 8 s | Versión del usuario con voz (`Anuncio_video_tigre.mp4`, 1080×1440) adaptada a Reels/Stories 1080×1920: video centrado con fondo desenfocado del mismo video sin texto; título y botón dentro de zona segura | — | — | — | — | — | — | ⏳ sin correr |
| 23/12 | PSL-N3_VID_H14_V1_v1 | Problema–solución (pantallas) | N3 | VID 9:16 · 10,7 s | Gancho delante (2,6 s, texto animado): «Tu hijo no pide la tablet si hace esto» sobre la hoja plana; luego el video IG con voz | — | — | — | — | — | — | ⏳ sin correr |
| 23/12 | PSL-N3_VID_H14_V2_v1 | Problema–solución (pantallas) | N3 | VID 9:16 · 9,9 s | Gancho delante (1,8 s): tigre terminado + «Esto era una hoja…»; luego el video IG | — | — | — | — | — | — | ⏳ sin correr |
| 23/12 | PSL-N3_VID_H14_V3_v1 | Problema–solución (pantallas) | N3 | VID 9:16 · 10,7 s | Gancho delante (2,6 s): «Probá esto hoy con tu hijo · 10 minutos y a jugar» sobre la hoja plana | — | — | — | — | — | — | ⏳ sin correr |
| 23/12 | PSL-N3_VID_H14_V4_v1 | Problema–solución (pantallas) | N3 | VID 9:16 · 12,1 s | Gancho delante (4 s, Higgsfield MAGI-2, 10 créditos): chico aburrido con la tablet + «¿Y ahora qué hacemos?» | — | — | — | — | — | — | ⏳ sin correr |
| 23/12 | PSL-N3_VID_H14_V5_v1 | Problema–solución (pantallas) | N3 | VID 9:16 · 12,1 s | Gancho delante (4 s, Higgsfield MAGI-2, 10 créditos): manos cortando, doblando y pegando papel + «10 minutos y listo» (el tigre de la toma final no es el diseño del producto) | — | — | — | — | — | — | ⏳ sin correr |
| 23/12 | CUL-N2 (plan) | Anti-culpa | N2 | IMG ×3 + VID | Brief en `CREATIVOS/entregas/2026-12-23/juguetes-de-papel/CUL-brief-anti-culpa.md`: «Darle la tablet un rato no es un pecado. Tené un plan B.» — H17–H20 por producir | — | — | — | — | — | — | ⏳ sin producir |
| 23/12 | CUL-N2_IMG_H17_v1 | Anti-culpa | N2 | IMG 4:5 | «Mientras cocinás, que arme.» — cocina, adulto de espaldas, chico armando; «+2000 juguetes de papel para imprimir» (Nano Banana Pro, 2 créditos) | — | — | — | — | — | — | ⏳ sin correr |
| 24/12 | CUL-N2_IMG_H17_v2 | Anti-culpa | N2 | IMG 9:16 + 4:5 + 1:1 | Igual a H17 v1 con foto base sin texto (cocina, tigre chico, pirata y robot de papel originales) y sello grande «+2000 juguetes de papel para imprimir»; titular y sello dentro de la zona segura de todas las ubicaciones (2 créditos) | — | — | — | — | — | — | ⏳ sin correr |
| 24/12 | CUL-N2_IMG_H17_v3 | Anti-culpa | N2 | IMG 4:5 | Edición de H17 v1 (la imagen que gustó): tigre chico + pirata + robot originales sobre la mesa, titular más grande y sello amarillo «+2000 juguetes de papel para imprimir» en la esquina inferior derecha (colores del sello de la imagen H13 v2); el texto del sello se corrigió a mano porque la IA lo duplicó («para para») | — | — | — | — | — | — | ⏳ sin correr |
| 24/12 | CUL-N2_IMG_H19_v2 | Anti-culpa | N2 | IMG 4:5 | Edición de H19 v1: misma escena, titular más grande y sello amarillo «+2000 juguetes de papel para imprimir» abajo a la derecha | — | — | — | — | — | — | ⏳ sin correr |
| 24/12 | CUL-N2_IMG_H17_v3 / H19_v2 · versión 9:16 | Anti-culpa | N2 | IMG 9:16 | Misma imagen 4:5 centrada sobre un fondo extendido de 1080×1920, subida 85 px para que el sello quede sobre el margen inferior de Stories y Reels | — | — | — | — | — | — | ⏳ sin correr |
| 24/12 | REC-01…05 (recreados de referencia) | Catálogo / personajes originales | N3 | IMG 4:5 ×5 | Cinco anuncios recreados a partir de ejemplos de un competidor de Brasil, con personajes ORIGINALES de estilo cuadrado (cabeza cúbica grande), sin precio, «+2000 juguetes de papel para imprimir» y «+3 bonos gratis»; personas con otro color de piel y cabello; princesas con un hada; pirata y robot en la imagen 1 (8 créditos de regeneración + 10 de la primera tanda) | — | — | — | — | — | — | ⏳ sin correr |
| 24/12 | REC-02 y REC-04 · versión vibrante | Catálogo / personajes originales | N3 | IMG 4:5 ×2 | Mismas escenas con los muñecos recoloreados en tonos saturados (rosa magenta, turquesa, violeta, verde lima, amarillo); 4 créditos | — | — | — | — | — | — | ⏳ sin correr |
| 24/12 | VAC-N2_IMG_01 y 02 · VAC_03 video | Vacaciones | N2 | IMG 4:5 + 9:16 ×2, VID 12 s | «60 días de vacaciones. ¿Ya sabés qué hacer?» (patio), «Para el auto, la playa y el hotel» (auto), video con gancho de siesta de calor + tigre (sin voz); Nano Banana ×2 + Seedance 2.6 (28 créditos) | — | — | — | — | — | — | ⏳ sin correr |
| 24/12 | VAL-N3_IMG_01 y 03 · CAT_02 | Comparación de valor / catálogo | N3 | IMG 4:5 + 9:16 ×3 | «Un juguete dura una semana. Esto, mil tardes.», mosaico «+2000 Juguetes de Papel», «¿Cuántos juguetes caben en una impresora?» (6 créditos); se retocó la marca de la impresora de la imagen 3 | — | — | — | — | — | — | ⏳ sin correr |
| 24/12 | PACK-ANUNCIOS | — | — | 14 piezas ×2 formatos | Carpeta final con CUL, REC, VAC y VAL-CAT en 4:5 y 9:16, textos e índice en `CREATIVOS/entregas/2026-12-24/juguetes-de-papel/PACK-ANUNCIOS/` | — | — | — | — | — | — | ⏳ sin correr |
| 23/12 | CUL-N2_IMG_H19_v1 | Anti-culpa | N2 | IMG 4:5 | «Vos trabajás. Él arma.» — home office con chico armando un dragón (Nano Banana Pro, 2 créditos) | — | — | — | — | — | — | ⏳ sin correr |
| 23/12 | CUL-N2_VID_H20_v1 | Anti-culpa | N2 | VID 9:16 · 12 s | Gancho de cocina (Seedance 2.6, 28 créditos) + cuerpo del tigre H14; textos en pantalla; **sin voz** (la agrega el usuario) | — | — | — | — | — | — | ⏳ sin correr |
| 21/12 | PSL-N3_IMG_H15_v1 | Problema–solución (pantallas) | N3 | IMG 4:5 | «¿Mucha pantalla? ¡Mirá lo que armó!» — niña con dragón (variación de gancho de AUT-N3_IMG_H02_v2); tarjetas suavizadas: «Estimula la creatividad», «Se arma en minutos», «Sin pilas ni pantallas», «Para jugar en familia» | — | — | — | — | — | — | ⏳ sin correr |
| 21/12 | PSL-N3_IMG_H16_v1 | Problema–solución (pantallas) | N3 | IMG 4:5 | Igual que H15 con el niño (variación de AUT-N3_IMG_H01_v3) | — | — | — | — | — | — | ⏳ sin correr |

**Aprendido:**
- 28/12 (decisión del usuario): cargó un conjunto nuevo con **REC_05 + VAL_03 + VAL_01** (catálogo del molde y héroe, impresora, juguete roto vs mil tardes) en la campaña «Testeo Mundo Papel 20/12». Resultados al cierre del día; se leen a nivel conjunto con 11–16 USD de gasto (2–3 × CPA objetivo), no a mitad de jornada.
- 27/12 CERRADO (campaña «Testeo Mundo Papel 20/12», presupuesto 9, gastó **11,23 USD**, **4 compras → CPA 2,81**, ROAS Meta 4,82; neto ≈ +10,9 USD): 83 visitas (0,135 USD/visita), 13 pagos iniciados (15,7 % de visitas, el mejor del período; regalo de Reyes de vuelta en la landing) y **31 % de pagos iniciados que compran** (4/13; 26/12 fue 25 %; hasta las 13–15 h iban 1/9: las compras llegaron a la tarde-noche, **no juzgar el día a mitad de jornada**). Por anuncio: **2Panda** 5,51 USD, 46 visitas, 11 pagos, 3 compras (1,84); **6-Gato** 3,01 USD, 23 visitas, 2 pagos, 1 compra (3,01); **T3 zorro** 2,63 USD (23 % del gasto por su mínimo del 30 %), 13 visitas, 0 pagos, 0 compras. T1/T2/T3 reparto real: Gato 27 %, T2 ≈ 49 % (no llegó a su mínimo de 60 %), T3 23 %. Acumulado 20–27/12 ≈ 83,9 USD y ≈ 26 compras (CPA ≈ 3,2; neto ≈ +60 USD). Origen del pixel verificado: la prueba con UTM de Facebook sumó en la tabla de Facebook de Impultienda (el HTML publicado no bloquea).
- 27/12 (parcial, datos del usuario; presupuesto 9 USD, 8,2 gastados): 66 visitas, 9 pagos iniciados (13,6 %, la tasa más alta de los últimos días tras reponer el regalo de Reyes), **1 compra** (11 % de los pagos iniciados contra 65 % del 20 al 25/12 y 25 % el 26/12) → costo ≈ 8,2 USD. Pago verificado: hay una venta, el flujo anda. Impultienda: tabla de inicios de Facebook marcó 0 mientras Meta marcaba 3–9 al principio del día; prueba con URL con UTM suma en Facebook, así que la landing no bloquea el origen. 20–23/12 sin pico navideño: 7 compras con 34,71 USD = **4,96 USD por compra** (casi equilibrio 5,52); 26–27/12: 3 compras con ≈ 20 USD = ≈ 6,9. Plan: mañana base 6 USD si hoy cierra > 5,5; tanda de vacaciones como conjunto aparte; recuperar carritos abandonados; order bump 2 (Plan 60 días).
- 26/12 COMPLETO (reporte del usuario): **11,66 USD, 2 compras (ambas 2Panda) → CPA 5,83** (equilibrio 5,52), 81 visitas, 8 pagos iniciados (≈ 10 % de las visitas, normal) pero **solo 2 compras de 8 pagos iniciados = 25 %** (20–25/12: 20 de 31 = 65 %; con 65 % hubiera dado ≈ 5; probabilidad de ≤ 2 de 8 ≈ 2,5 %). Visita→compra 2,5 % (antes ≈ 8 %). Costo por visita 0,144 USD: con 2,5 % de conversión el CPA queda en ≈ 5,8, o sea que el equilibrio exige ≥ 2,6 % de visita→compra. CTR 0,94 % (Panda) / 1,64 % (Gato), CPM 1,3. Neto del día ≈ −0,6 USD. **Cambios del día:** el regalo de Navidad (Papá Noel y Polo Norte, vigente hasta el 25) salió de la landing; el bump «Tiendita» estaba desde el 24/12 16 h y la finalización de pagos se mantuvo en 67 % y 71 % el 24 y el 25, así que el bump no explica la caída. Reparto 26: T2 76 %, T1 20 %, T3 4 % (T3 sigue sin llegar a su mínimo del 30 %). Hipótesis a probar: sin regalo bajó la intención al pagar; verificar en Impultienda pagos rechazados o pedidos pendientes.
- 26/12 (reportes día por día 20–26, T1 = anuncios con guion medio, T2 = sin guion, T3 = «T3-rep»; presupuesto diario 7 / 7 (T2 apagado a 2,53) / 7→10 por la mañana (cierre 15,49) / 7 / 7→9 (16 h)→11 (20 h) / 11 / 12,4; checkout: bump «Tiendita» y portadas nuevas desde 24/12 16 h; reporte de hoy 13 h; límites de gasto desde 26/12: T2 mín 60 %, T1 máx 25 %, T3 mín 30 %). **Día | gasto | compras | CPA | visitas | pagos:** 20: 7,71 · 2 · 3,86 · 23 · 3 | 21: 2,53 · 0 · – · 22 · 0 | 22: 15,49 · 2 · 7,75 · 30 · 3 | 23: 8,98 · 3 · 2,99 · 32 · 6 | 24: 10,70 · 8 · 1,34 · 44 · 12 | 25: 15,55 · 5 · 3,11 · 88 · 7 | 26 (13 h): 8,64 · 0 · – · 57 · 3. Neto diario (compras × 5,52 − gasto): +3,3 / −2,5 / −4,5 / +7,6 / +33,5 / +12,1 / −8,6 (parcial) = **≈ +41 USD**. El usuario aclara que la atribución en Meta tarda solo 2–5 minutos: el salto del 24 (de 5 a 8) pudo ser por ventas posteriores del mismo día y no por reatribución, así que **el 0 de las 13 h del 26 se toma como real** salvo que el usuario compare con los pedidos de Impultienda; solo las compras de clics de hoy hechas al día siguiente (ventana 7 días clic / 1 visualización) pueden sumarse después. Visitas cada vez más baratas (0,34 USD el 20, 0,15 el 26; CPM de 3 a 1,3) con menos pagos iniciados por visita (27 % el 24, 8 % el 25, 5 % el 26). Pagos iniciados → compra: 65 % en el período, sin caída tras el bump. Acumulado 20–25 por anuncio-grupo: 2Panda 37,25 USD / 12 compras (3,10); Gato 20,3 / 5 (4,06). El 26 el reparto fue T2 79 %, T1 16 %, T3 5 % (T3 no llegó a su 30 %).
- 26/12 (reporte del día, parcial, sin hora): **7,71 USD, 0 compras**, 5.600 impresiones, 47 visitas (2Panda 33 con 3 pagos iniciados, 6-Gato 13 con 0, T3 zorro 1), CTR 0,90 % (Panda) y 1,43 % (Gato), carga 82–87 %, **CPM 1,2–1,4 USD (antes 2,2–2,8)**. Pagos iniciados por visita ≈ 6 % (antes ≈ 13 %). Lectura: tráfico más barato y de menor intención el primer día no festivo; con 47 visitas y ~7 % de conversión esperada, 0 ventas tiene ≈ 3–5 % de probabilidad: raro, no concluyente. Regla V3: no se baja con menos de 11 USD sin ventas. T3 (repetición de T2) recibió 0,38 USD (≈ 5 % del gasto, no el 30 % mínimo previsto).
- 26/12 (reporte del usuario 20–26/12, por anuncio): **61,73 USD gastados, 20 compras → CPA 3,09** (equilibrio 5,52), 28.622 impresiones, 313 clics (CTR 1,09 %, CPC 0,20), 242 visitas a la página (carga 77 %), 31 pagos iniciados; visita→compra 8,3 %. Neto ≈ +48 USD (20 × 5,52 − 61,73). ROAS Meta 2,42 (Meta valora la compra a ~7,46 USD), **ROAS real ≈ 2,04**. Por diferencia con los cortes anteriores: 25–26/12 ≈ 22,7 USD y 8 compras (CPA ≈ 2,8), pero con el corte de 26/12 (ver abajo) ese bloque era en realidad [CORREGIDO 26/12 con los reportes día por día: **25/12 = 15,55 USD y 5 compras (CPA 3,11)**; las ventas se reatribuyen al día del clic, por eso los cortes parciales no cuadran] Por anuncio: **2Panda** 30,94 USD, 12 compras, CPA 2,58 (CTR 0,95 %, 112 visitas, 18 pagos iniciados); **6-Gato** 19,14 USD, 5 compras, CPA 3,83 (CTR 0,92 %, 91 visitas, 10 pagos); 8-Panda 2,35 USD, 2 compras (solo 3 visitas: muestra chica); 5Zorro 1,79 USD, 1 compra con CTR 5,9 % pero carga del 36 % (19 visitas de 53 clics: sospechoso, no escalar). Panda + Gato = 81 % del gasto y 17 de 20 compras. Sin ventas: 1, 2, 3Nena, 5-Dinosaurio y 6Video tigre (≈ 5,8 USD en total, 3–6 clics cada uno: sin lectura). Los tres «T3-rep t2» (zorro, tigre, nene) siguen en «programado» con 0 gasto.
- 23/12 (campaña 19–23/12, reporte del usuario): **7 ventas, 33,74 USD, CPA 4,82 contra equilibrio 5,52** (dólar 1.900): resultado neto **+4,91 USD**, ROAS neto 1,15 (bruto 1,31 contra 1,14 de equilibrio). Solo hoy: 8,01 USD, 3 ventas, CPA 2,67. Conjunto **T-1 20/12** (reactivado; parecen ser los anuncios originales): 13,13 USD, CTR 1,28 %, CPC 0,24, carga 83 %, 3 ventas, CPA 4,38. Conjunto **T2 21/12** (anuncios nuevos con gancho de pantallas): 20,61 USD, CTR 1,76 %, CPC 0,21, carga 61 %, 4 ventas, CPA 5,15. **5Zorro** es anómalo: 53 clics a CPC 0,03 (CTR 6,2 %) con solo 36 % de carga y 1 venta: clics de baja calidad que inflan el CTR del T2 y bajan su carga; sin él, T2 queda en CTR 0,97 %, carga 89 % y CPA 6,35 (por encima del equilibrio). **CTR real de la cuenta sin Zorro: 1,12 %.** Por anuncio (acumulado): **6-Gato** (original) 7,89 USD, CTR 1,47 %, carga 92 %, 2 ventas, CPA 3,94; **2Panda** (gancho nuevo) 15,82 USD, CTR 1,01 %, carga 88 %, 3 ventas, CPA 5,27; **8-Panda** (original) 1,51 USD, CTR 0,98 %, 1 venta (407 impresiones). El gancho de pantallas **no mostró mejora de CTR** en el panda (1,01 % contra 0,98 %, muestra original chica). Sin datos suficientes: 6Video tigre (210 impresiones, CTR 1,43 %, 3 clics), 1Tigre, 3Nena, 3Nene, 7-Elefante, 5-Dinosaurio, 9/10 Navidad, 3 y 4 (familia).
- 22/12 (campaña, 19–22/12, reporte del usuario): conjunto **T-1 20/12** (apagado por error el 22/12): 7,71 USD, CTR 1,25 %, CPC 0,25, carga 81 %, 2 compras, CPA 3,86 (ROAS neto 1,51). Conjunto **T2 21/12**: 15,63 USD, CTR 1,81 % (inflado por el 21/12: ~5 % de CTR con 36 % de carga; el 22/12 fue 0,80 %), CPC 0,19, carga 54 %, 2 compras, CPA 7,82 (ROAS neto 0,75). Total: 4 ventas, 23,34 USD, ROAS neto 0,95 con dólar 1.900 (−1,26 USD; T-1 +3,33, T2 −4,59). Hoy (22/12) T2: 13,03 USD, CPM 3,74, CTR 0,80 %, CPC 0,47, carga 89 %, 2 compras. Anuncio 2Panda concentró el 81 % del gasto del 22/12 (CTR 0,76 %, 2 compras a 5,30 USD); Tigre, Zorro, Nene, Nena y Video tigre quedaron con <350 impresiones: sin lectura. Con conversión visita → compra realista de 2,5–4 % hace falta CTR de ~1,7–2,7 % para llegar al equilibrio (dólar 1.900). Acción: reactivar T-1, vigilar carga (≥85–90 %), probar order bump.
- 20/12: CTR de los anuncios entre 1,2 y 1,5 % (bajo la meta de 1,5–2 %). Decisión del usuario: nuevos anuncios con el problema de las pantallas en el texto de la imagen y en el texto del anuncio. H11 (zorro) es el primero. Defecto: el botón quedó a ~91 % de altura, aún en la zona insegura de Meta; H12 y H13 repitieron el defecto aunque se pidió 78 %: la IA no respeta la posición, hay que recortar o mover el botón a mano. Comparación limpia: H12 (panda + pantallas) contra H04 (panda original).
- 20/12 (reporte del usuario): H04 (panda) y H05 (gato) ya trajeron ventas; los demás todavía sin ventas. Ambos son ángulo SIM («de una hoja plana a la magia 3D», hoja desplegada → animal armado). Hipótesis: lo que convierte es el antes/después hoja → figura con un animal tierno. Faltan spend, CPA y ROAS para el veredicto fino.
- 20/12: ambos desciende de un anuncio ganador de otra marca en inglés («They Built It Themselves!»), recreado desde cero (no editado) en español, con otra paleta, otros niños y otras figuras. Pendiente: no hay datos propios todavía; la fila queda ⏳. Defecto conocido: el botón «¡Lo quiero ahora!» cae en el ~84–90 % de altura, dentro de la zona insegura inferior de Meta (22 %). Si la plataforma lo tapa con su propio botón, subir el cartel.


## 2026-12-24 · Restyling del pack (sin resultados aún)
Las 12 imágenes del pack (CUL_01-02, REC_01-05, VAC_01-02, VAL_01, CAT_02, VAL_03) se rehicieron con el estilo de textos del anuncio de referencia (título sobre pincel amarillo, cinta rosa, sello «+3 bonos gratis», sin panel de íconos ni botón) y colores de personajes más vibrantes. Los videos CUL_03 y VAC_03 siguen con el estilo anterior.
