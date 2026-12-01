---
fecha: 2026-12-01
pregunta: Análisis de los dos primeros días de la campaña de Brillo Propio (Meta Ads, Argentina). Clics que no llegan a la web, caída de inicios de pago y ventas el día 2.
fuentes: [WIKI/lectura-de-resultados.md, WIKI/metricas-y-kpis.md, WIKI/tracking-y-atribucion.md, WIKI/diagnostico-de-checkout.md, WIKI/pagina-de-ventas.md, WIKI/metodo-v3.md, WIKI/testeo-de-creativos.md, WIKI/optimizacion-de-roas.md, claude/skills/ad-builder/references/historial-resultados.md, métricas y landing (brillo-propio-con-carrusel.html) enviadas por el usuario]
---

# Brillo Propio · campaña Meta Ads · días 1 y 2

Un conjunto con 6 anuncios (4 imágenes, 2 videos). Gastaron 5: Imagen 1, 3 y 4 y Video 1 y 2. La Imagen 2 no tuvo gasto.

## 1. Embudo de la campaña

| | Día 1 | Día 2 | **Total** | KPI de la wiki |
|---|---|---|---|---|
| Gasto (USD) | 11 | 18 | **29** | |
| Clics en el enlace | 46 | 96 | **142** | |
| CPC (USD) | 0,24 | 0,19 | **0,20** | LatAm 0,10–0,50 ✅ |
| Visitas según Meta (LPV) | 34 | 61 | **95** | |
| Carga según Meta (LPV ÷ clics) | 74% | 64% | **67%** | 60–90%: dentro, pero bajo |
| Visitas según el trackeador | 44 | 87 | **131** | |
| Carga según el trackeador | 96% | 91% | **92%** | |
| Costo por visita según Meta (USD) | 0,32 | 0,30 | **0,31** | |
| Inicios de pago | 8 | 3 | **11** | |
| Visita → inicio de pago (Meta) | 23,5% | **4,9%** | **11,6%** | ≥ 10% |
| Visita → inicio de pago (trackeador) | 18,2% | 3,4% | 8,4% | ≥ 10% |
| Ventas | 5 | 0 | **5** | |
| Inicio de pago → venta | 62,5% | 0% | **45%** | 25–30% ✅ |
| Ventas ÷ visitas (Meta) | 14,7% | 0% | **5,3%** | ≥ 2–2,5% ✅ |
| CPA (USD) | 2,20 | — | **5,80** | |

Fuentes de los KPI: `WIKI/metricas-y-kpis.md` y `WIKI/pagina-de-ventas.md` (carga).

**Lectura:** los dos días juntos están sanos, y el día 1 está fuera de rango por arriba. Un 14,7% de visitas que compran y un 62,5% de pagos que se cierran no es un ritmo sostenible. Es lo que suele pasar con pocas visitas y con los primeros compradores que encuentra Meta. Lo que cayó el día 2 fue el paso **visita → inicio de pago**, de 23,5% a 4,9%. La gente siguió llegando a un costo parecido, pero casi nadie tocó el botón.

**¿Puede ser mala suerte?** Con el CPA acumulado de 5,80 USD, la probabilidad de gastar 18 USD sin una venta es de alrededor del 4,5% (fórmula de `WIKI/lectura-de-resultados.md`: e^(−gasto ÷ CPA)). Es poco probable, pero posible. Lo más probable es una mezcla: el día 1 fue mejor de lo normal y el día 2 peor. Hay que descartar tres cosas antes de concluir:

1. **Ventas del día 2 que todavía no aparecen:** pagos pendientes (efectivo, transferencia) o el retraso del pixel. Mirá las órdenes del día 2 en Impultienda, incluidas las pendientes.
2. **Un cambio en la landing entre el día 1 y el día 2**, por ejemplo el carrusel.
3. **Otro tipo de tráfico:** el día 2 el CTR subió y el CPC bajó. Eso puede significar clics más baratos y menos interesados, si Meta abrió ubicaciones como Reels, Stories o Audience Network.

## 2. Por anuncio (los dos días)

| Anuncio | Gasto | Clics | LPV | Carga | Inicios de pago | Ventas | CPA |
|---|---|---|---|---|---|---|---|
| Imagen 1 | 1,80 | 12 | 10 | **83%** | 0 | 0 | — |
| **Imagen 3** | 3,66 | 23 | 18 | **78%** | **4 (22%)** | **2** | **1,83** |
| Imagen 4 | 0,48 | 5 | 3 | 60% | 1 | 0 | — |
| Video 1 | 2,21 | ~17* | 6 | **35%** | 0 | 2 (?) | — |
| Video 2 | 20,59 | ~86* | 59 | 69% | 5 (8,5%) | 3 | 6,86 |

\* El día 1 los dos videos figuran con 11 clics, pero no coincide con el gasto ÷ CPC. Video 1: 0,40 ÷ 0,13 ≈ **3 clics**. Video 2: 7,30 ÷ 0,30 ≈ **24 clics**. Con esos valores la suma da 47, igual a los 46 de la campaña. Parece un error al copiar, a confirmar.

Lo que muestra la tabla:

- **La pérdida de clics no es pareja: está en los videos.** Las imágenes cargan entre 78% y 83%. El Video 2 carga 69% y el Video 1, 35%. Si la causa fuera solo el peso de la landing, todos los anuncios perderían más o menos lo mismo, porque llevan a la misma página. Que pierdan más los videos apunta a **clics de baja calidad en ciertas ubicaciones** (toques accidentales en Reels, Stories o Audience Network). Se confirma con el desglose por ubicación.
- **El Video 2 se lleva el 72% del gasto** y convierte peor que la Imagen 3. Según `WIKI/lectura-de-resultados.md`, que un solo creativo sostenga casi todo el gasto es una alarma. Con estas muestras todavía es ruido: la Imagen 3 tiene 3,66 USD de gasto y `WIKI/metodo-v3.md` advierte sobre los ROAS altos de muestra chica. Es la señal a seguir, no una decisión.
- **Video 1, día 1: 2 ventas sin ningún inicio de pago y con 1 sola visita.** Probablemente son atribuciones por visualización (1 día de vista) o desde otro dispositivo, no compras que pasaron por ese clic. Además, la suma de ventas por anuncio del día 1 da **7** y la campaña dice **5**. La verdad son las órdenes de Impultienda (`WIKI/tracking-y-atribucion.md`).

## 3. ¿Los clics no llegan, o Meta no los cuenta? (tu hipótesis)

Tu hipótesis: la gente entra y se va tan rápido que el pixel no llega a dispararse, por eso el trackeador ve más visitas que Meta.

**Veredicto: es probable en parte, pero no está demostrada.** Esto la apoya:

- Meta cuenta una visita (LPV) recién cuando el pixel se dispara con la página cargada. Un script de trackeo liviano suele dispararse antes. Si la persona se va en ese intervalo, la ve el trackeador y no Meta.
- **La landing es pesada arriba:** la imagen del hero y las 6 del carrusel se cargan de entrada (`loading="eager"`). Medido sobre los archivos originales, si son los mismos que subiste, suman **~4,2 MB**. En el carrusel se muestran a ~200 px de ancho, pero pesan como imágenes de 1400 px. Achicadas al tamaño real bajan a **~0,4 MB, 10 veces menos**. En el navegador de Instagram, con datos móviles, esa diferencia demora la carga y el pixel. Ver `WIKI/pagina-de-ventas.md` (lazy load) y `WIKI/imagenes-y-mockups.md` (comprimir).

Esto la debilita o hay que descartarlo:

- La pérdida se concentra en los videos (ver §2), y eso no lo explica el peso de la página.
- **El trackeador puede contar visitas que no vienen de los anuncios:** las tuyas mientras editás la landing, el robot de revisión de Meta, tráfico orgánico y recargas.
- **En el HTML no está el pixel.** Hay un comentario donde va el código. Si lo inyecta Impultienda desde su configuración, hay que comprobar que se dispare en la landing y no solo en el checkout.

**En la práctica, da igual quién tenga razón:** quien se va en menos de 2 segundos no vio la landing, la cuente Meta o no. La pregunta útil es cuántos se quedan más de 3 segundos.

**Cómo verificarlo (15 minutos):**

1. En el trackeador, filtrá solo las visitas con `utm_source` de Meta o `fbclid` en los días 1 y 2. Si bajan de 87 a ~60, el exceso era tráfico que no viene de los anuncios.
2. En el trackeador, mirá cuántas visitas duran menos de 3 segundos. Si son ~25–30% (la diferencia entre los dos conteos), la hipótesis se confirma.
3. En Meta, desglosá por **ubicación** y por **dispositivo**: carga y CTR de Reels, Stories, Feed y Audience Network.
4. Abrí el anuncio desde Instagram en el celular, con datos móviles, y medí cuánto tarda en verse el hero. Pasá la URL por PageSpeed Insights en modo móvil.
5. Administrador de eventos: PageView contra LPV, y la extensión Meta Pixel Helper en la landing.

## 4. La landing (versión con carrusel) y lo que puede bajar el inicio de pago

- **El mensaje no coincide:** el anuncio vende «joyería bordada con el método de bordado hindú, tu primera pieza esta semana». El hero de la landing dice «artesanías con mostacillas… animalitos, flores» y no nombra el método ni el plazo. La persona que hizo clic por una promesa no la encuentra arriba.
- **El primer botón está muy abajo:** después del hero, el carrusel, los dolores, los logros, la galería, las 3 tarjetas y los 5 bonos. En el celular son unas 10 pantallas, y la barra fija también aparece recién después de los bonos. Es una decisión tuya, y protege de los inicios de pago falsos (`WIKI/diagnostico-de-checkout.md`, causa 1). Pero con tráfico frío puede estar costando inicios de pago. Es para un test A/B más adelante, no para cambiar ya.
- **Errores visibles que restan confianza:**
  - «CMostacillas».
  - `<p class="lead">.</p>`: un punto suelto.
  - «Convierte un pasatiempo entrada extra»: frase rota y en tuteo.
  - La FAQ dice «10 tipos» y «coronas».
  - El resumen dice «+7 tipos» y la lista de la oferta dice «6 tipos».
  - «Empiezas con menos de lo que cuesta un almuerzo»: no está comprobado, y está en tuteo.
- **HTML roto:** en la sección de dolores falta el `</div>` que cierra `grid2`, así que el texto de cierre queda dentro de la grilla.
- **Promesa de ingresos:** volvió «Un oficio… que también podés vender» y «entrada extra». Con el riesgo del nicho dinero, conviene sostener la versión suave.

## 5. Qué hacer ahora y qué no

**No tocar:** ni presupuesto ni anuncios por el día 2. `WIKI/metricas-y-kpis.md`: «Analizar siempre en máximo… Días sin ventas: son normales». `WIKI/metodo-v3.md`: no se juzga un conjunto antes de gastar 2–3 veces el CPA objetivo. Con 29 USD y 5 ventas, el acumulado está bien.

**Hacer:**

1. Verificar las ventas reales del día 2 en Impultienda, aprobadas y pendientes.
2. Hacer los 5 chequeos de la §3.
3. **Achicar las imágenes:** hero a 800 px y carrusel a 420 px, con `eager` solo en las 2 primeras del carrusel. Es un cambio sin riesgo y con efecto en la carga.
4. Corregir los errores de la §4 y volver a poner en el hero «método de bordado hindú» y «tu primera pieza esta semana».
5. Si el desglose muestra que una ubicación trae clics que no cargan (por ejemplo, Audience Network), sacarla.

---

## Actualización (01/12, con datos confirmados por el usuario)

**Datos nuevos:** Imagen 1 = «Joyería bordada +60» (`DIR-N4_MOS_H04_v1`), Imagen 3 = «Tu primera pieza esta semana» (`VEL-N2_MOS_H06_v1`), Imagen 4 = «Paso a paso» (`SIM-N3_MOS_H07_v1`). Clics del día 1 corregidos: Video 1 = 3, Video 2 = 24. Landing y precio (16.900 ARS) sin cambios entre los dos días. Los 3 inicios de pago del día 2 son visitas al checkout sin datos cargados. Las 5 ventas del día 1 están aprobadas y acreditadas: **neto 76.800 ARS (15.360 por venta, 91% del precio)**. CBO 12 USD/día, Argentina, 18–65. Tracker: UTMify. Video 1 recibido: 51 s, voz en off = guion `DIR-N4_VOZ_H02_v1` sobre tomas de broches de caracola y estrella.

**Números de referencia** (dólar supuesto a 1.450 ARS, confirmar): CPA break-even ≈ **10,6 USD** · CPA medio (ticket ÷ 2) ≈ **5,8 USD** · corte sano ~2 tickets ≈ 23 USD.

| Anuncio | Gasto 2 días | Clics | LPV Meta | Clic → LPV | Inicios de pago | Ventas | CPA | ROAS aprox. |
|---|---|---|---|---|---|---|---|---|
| Imagen 3 · H06 «esta semana» | 3,66 | 23 | 18 | 78% | 4 | 2 | **1,83** | ~5,8 |
| Video 2 | 20,59 | 86 | 59 | 69% | 5 | 3 | 6,86 | ~1,5 |
| Imagen 1 · H04 «+60» | 1,80 | 12 | 10 | 83% | 0 | 0 | — | — |
| Video 1 · voz H02 | 2,21 | 17 | 6 | **35%** | 0 | 0 | — | — |
| Imagen 4 · H07 «paso a paso» | 0,48 | 5 | 3 | 60% | 1 | 0 | — | — |
| **Campaña** | **29** | **142** | **95** | 67% | **11** | **5** | **5,80** | **~1,8** |

**Lectura:**
1. **Los clics llegan.** UTMify registra 91–96% de los clics como visita. La diferencia con Meta es el pixel que no llega a cargar o que se bloquea. La excepción es el Video 1 (35%): clics de baja calidad, probablemente por ubicación.
2. **La caída del día 2 es del Video 2.** Concentró 73% del gasto. Pasó de 4 inicios de pago en 17 LPV (24%) a 1 en 42 (2,4%), mientras su CPC bajaba de 0,30 a 0,21. La landing y el precio no cambiaron, así que lo más probable es que Meta, con más presupuesto, salió a buscar clics más baratos y menos calificados. Se suma la varianza: a una tasa de 10%, la chance de ≤1 inicio de pago en 42 visitas es de ~8%.
3. **La landing no explica la caída**, porque es la misma que convirtió 18–24% el día 1. Igual el total (8,4% de visita a inicio de pago, sobre UTMify) queda bajo el 10% de referencia. Es el siguiente punto a mejorar cuando haya más datos.
4. **Los inicios de pago sin datos cargados** son gente que vio el checkout y se fue. Según `WIKI/diagnostico-de-checkout.md`, la causa más común es el valor percibido frente al precio, o curiosos.
5. **El CBO le quita presupuesto a la Imagen 3**, que es la mejor (CPA 1,83 y 22% de visita a inicio de pago).

**Veredictos (historial ad-builder):** Imagen 3 y Video 2 🟢 vende. Imagen 1, Imagen 4 y Video 1 ⏳ en testeo: ninguno llegó al CPA medio. No se apaga nada.

**Próximos pasos:**
1. Separar la Imagen 3 en su propio conjunto ABO (~4–5 USD/día) o pasar el test a ABO, un conjunto por anuncio (`WIKI/testeo-de-creativos.md`), para que Meta no la ahogue por el video.
2. Pedir el desglose por edad, ubicación y hora (Meta) y por anuncio en UTMify (visitas e inicios de pago por UTM).
3. Video 1: el gancho es solo de voz, sin texto en pantalla. Sumar subtítulos y una frase grande en los primeros 2 segundos. Confirmar el origen de las tomas: si son de otra creadora, hay riesgo de denuncia.
4. Dejar correr el día 3 sin tocar la landing ni el precio, para no mezclar variables.

### Video 2 e Imagen 2 (01/12)

- **Video 2 = `TRA-N2_VOZ_H01_v1`:** 55 s, voz «De un dibujo en una hoja a una pieza que podés llevar puesta…». **Usa las mismas tomas que el Video 1** (broche de caracola en proceso, estrella con perlas, broche de piano). La única variable entre los dos videos es la voz, así que la diferencia (3 ventas contra 0, y 69% contra 35% de clic → LPV) apunta al gancho TRA. La muestra es chica.
- **Lo que les falta a los dos:** texto en pantalla y subtítulos, el dibujo en la hoja que nombra la voz, y aros o collares (las tomas son broches). En una toma se ve el cursor del mouse: es una grabación de pantalla.
- **Imagen 2 = `DIR-N4_MOS_H05_v1`:** sin gasto. Dice «10 tipos» y la oferta actual tiene 9. Corregir antes de darle presupuesto propio.
- **Dólar:** el usuario paga Meta con dólar tarjeta. CPA break-even = 15.360 ARS ÷ dólar tarjeta. Valor exacto pendiente.

### Día 0 con otra landing (01/12)

El usuario aclara que la campaña corrió un día antes (día 0) con los mismos anuncios hacia **otra landing (A)**: la v7 modelo Colombia, con el hero «joyería bordada · método de bordado hindú». Los días 1 y 2 corrieron con la **landing B** (hero «artesanías con mostacillas», sección «Así se ve por dentro», ARS 16.900). Objetivo de la campaña: Compra. El usuario puso «ventas: 50» en el día 0; por la suma de los anuncios son 0.

| Día | Landing | Gasto | LPV Meta | Inicios de pago | Visita → pago | Ventas |
|---|---|---|---|---|---|---|
| 0 | A | 9,20 | 36 | 3 | 8,3% | 0 |
| 1 | B | 11 | 34 | 8 | 23,5% | 5 |
| 2 | B | 18 | 61 | 3 | 4,9% | 0 |
| **3 días** | | **38,2** | **131** | **14** | **10,7%** | **5 (3,8%)** |

- **No se puede decir qué landing es mejor.** La B tuvo el mejor día y el peor. Con 30–60 visitas por día, 3 a 5 compradoras de más o de menos mueven todo. Corrijo la lectura anterior: la diferencia entre el anuncio («joyería bordada») y el hero de la B («artesanías») no explica la caída, porque la A coincidía con el anuncio y tampoco vendió.
- **El promedio de 3 días está en la referencia:** 10,7 de cada 100 visitas inician el pago (referencia 10) y 3,8% compra (referencia ≥2,5%). CPA 7,64 USD. Con dólar tarjeta entre 1.600 y 2.000, el break-even queda entre 9,6 y 7,7 USD: la campaña está cerca del punto de equilibrio, no en pérdida clara.
- **Volatilidad esperable:** pixel nuevo con 5 compras, en fase de aprendizaje (Meta pide ~50 eventos por semana para estabilizar; contexto general). Meta además registra cada venta en el día del clic o de la impresión, no en el día de la compra, así que parte de las ventas del día 1 pueden venir de visitas del día 0.

Por anuncio, 3 días: Imagen 3 (H06) 3,85 USD · 2 ventas · CPA 1,93. Video 2 (H01) 22,05 · 3 ventas · CPA 7,35. Imagen 1 (H04) 6,60 · 0 ventas · 2 inicios de pago: cerca del corte. Imagen 4 (H07) 2,97 · 0 ventas · 2 inicios de pago. Video 1 (H02) 2,47 · 0 ventas.

**Decisión:** dejar fija la landing B por 3–4 días más, sin cambiar de landing a mitad de test. Comparar landings solo con test A/B simultáneo (mismo día, 50/50). Apagar la Imagen 1 si llega a ~9 USD sin venta.

### Dólar tarjeta 2.100 (01/12)

- **CPA break-even = 15.360 ÷ 2.100 = 7,31 USD** · CPA medio (ticket ÷ 2) = 8.450 ÷ 2.100 = 4,02 USD.
- **3 días:** gasto 38,2 USD = 80.220 ARS contra 76.800 netos → **−3.420 ARS, ROAS neto 0,96**. Es break-even, no pérdida.
- **Por anuncio (ARS netos − gasto):** Imagen 3 +22.635 (ROAS 3,8) · Video 2 −225 (1,0) · Imagen 1 −13.860 · Imagen 4 −6.237 · Video 1 −5.187.
- **Cortes:** Imagen 1 a 7,3 USD sin venta (está en 6,60). Imagen 4 y Video 1 a ~4 USD (CPA medio). La Imagen 3 necesita presupuesto propio: es el único anuncio que hoy deja ganancia.

### Clics que no llegan, con landing C (01/12)

Landing C: hero con carrusel de 6 fotos de carga inmediata, ~3,1 MB. Datos de UTMify del día:
- Video 2: 56 clics → 26 visitas (46%). Meta: 51 → 22 (43%).
- Imagen 3: 27 clics → 17 visitas (63%). Meta: 22 → 14 (64%).

**Lectura:** UTMify y Meta coinciden. No es un error de medición del pixel de Meta: la mitad de los clics se va antes de que se ejecute cualquier script de la página. Con las landings A y B, UTMify registraba el 91–96% de los clics. La caída coincide con el cambio a la landing C, y es más fuerte en el video, que tiene además el problema de las ubicaciones con toques accidentales.

**Acciones:** subir el carrusel de 500 px (~390 KB) y medir de nuevo; desglose por ubicación del Video 2; sacar Audience Network. **Criterio:** si con el carrusel liviano la Imagen 3 vuelve a ~85–90% de clics → visitas en UTMify, la causa era el peso del hero.
- **Audience Network confirmado:** el Video 2 gastó 4,69 USD hoy, 1,92 (41%) en Audience Network. Decisión: excluir Audience Network en el conjunto, o en Controles de cuenta → Ubicaciones excluidas si la campaña usa ubicaciones Advantage+.
