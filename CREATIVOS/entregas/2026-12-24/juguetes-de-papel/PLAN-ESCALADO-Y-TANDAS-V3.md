# Plan de escalado y tandas · Método V3 · Mundo Papel (juguetes de papel)
Fecha: 24/12/2026 · Base: reporte de Meta 23–24/12 · Reglas: `WIKI/metodo-v3.md`, `WIKI/nomenclatura-del-metodo.md`, `WIKI/testeo-de-creativos.md`

## 1. Dónde estamos
| | 23/12 | 24/12 | Total |
|---|---|---|---|
| Gasto (USD) | 8,01 | 7,71 | 15,72 |
| Ventas | 3 | 5 | 8 |
| CPA (USD) | 2,67 | 1,54 | **1,97** |

- CPA de equilibrio: **5,52 USD** (dólar 1.900, comisión $1.500). Cada venta deja 5,52 neto antes de pagar el anuncio.
- ROAS **real** del período: ~3,2 (el de Meta sale ~16 % más alto porque valora la compra a ~1.636 ARS/USD).
- Conversión visita → compra: 13,6 % (8 de 59); CTR 1,19 %; CPM 2,75.
- Ganadores por gasto real: **2Panda** (62 % del gasto, 5 compras a 1,95), 6-Gato (3,50), 8-Panda (1,46). El resto (12 anuncios) con <70 impresiones: sin lectura.

## 2. Reglas de decisión (con el equilibrio de ESTA cuenta)
La wiki habla de ROAS > 2–2,5 para subir. Con tu margen, el equilibrio es ROAS 1,14 (CPA 5,52), así que usamos un semáforo propio:

| Estado de la campaña (a nivel campaña, no por conjunto) | Acción |
|---|---|
| CPA ≤ 3,5 USD (ROAS real ≥ 1,8) y **3 a 5 ventas nuevas** desde el último escalón | **Subir +50 %** y esperar 2 horas |
| CPA entre 3,5 y 5,5 | **Quedarse** en el escalón actual; no subir ni bajar |
| CPA > 5,5 con 2 a 3 veces el CPA gastado (11–16 USD) | **Bajar un escalón** |
| Gasto del día ≥ 11 USD sin ninguna venta | **Bajar un escalón** |
| Con 1 venta | Nunca decidir: esperar 3 a 5 ventas (regla V3) |

- Un escalón = el presupuesto base de la campaña × 1,5 (base ≈ 10 USD/día → 15 → 22 → 33).
- **Al cierre del día**: volver al presupuesto base, o dejar **un escalón arriba** si el día cerró muy bien. Hoy cerró con CPA 1,54: se puede dejar **un escalón arriba** (≈ 15 USD) para mañana.
- Los ROAS de Meta sirven para ordenar, no como valor real (`WIKI/metodo-v3.md`).

### Hoy 24/12 (Nochebuena)
1. Subir un escalón ahora (+50 %): hay 5 ventas hoy y ROAS real ~3,2.
2. A las 2 horas: si hubo 3 ventas nuevas con CPA ≤ 3,5, un segundo escalón; si no, quedarse.
3. De noche la demanda baja: **no subir después de las 21 h** y dejar el cierre en un escalón.

### 25 y 26/12 (feriado y después)
- La conversión actual puede ser efecto Navidad (hipótesis). No juzgar antes de gastar **11 a 16 USD** (2 o 3 veces el CPA objetivo).
- Si el CPA vuelve a >5,5 con esa muestra: bajar al escalón anterior, no apagar.
- Anuncios de Navidad (**9-Navidad nene, 10-Navidad nena**): pausarlos el 26/12, ya sin sentido. No cambian el gasto (casi no se entregan).

## 3. Próxima tanda: VACACIONES (una por vez)
**Una tanda = un conjunto nuevo dentro de la campaña que ya corre.** No se abre campaña nueva. Los anuncios van de 3 en 3 porque el presupuesto es chico.

**Conjunto:** `24-12` (nombre = fecha de la tanda del archivo, no del día de lanzamiento).
- Clonar la configuración del conjunto que ya entrega: país, 18–65, Advantage+ Audience, ubicaciones automáticas, atribución 7 días clic + 1 de visualización, pixel y evento Compra.
- **Gasto mínimo del conjunto: 30 % del presupuesto de la campaña** (≈ 4,5 USD/día con 15 de escalón) para que Meta no lo deje sin impresiones, como pasó con los otros 12 anuncios.
- Dejar el conjunto y los anuncios en **ACTIVO**; la campaña ya está activa, así que verificá en el administrador que el conjunto nuevo quedó realmente activo.

**Anuncios (botón «Más información», descripción «+2000 juguetes de papel para imprimir»):**
| N.º | Nombre del anuncio | Archivo (carpeta `PACK-ANUNCIOS/3-VAC-vacaciones/`) | Titular | Apertura |
|---|---|---|---|---|
| 1 | `24/12 - 1 \| VAC-N2_IMG_01_v1` | `VAC_01_patio-60-dias_4x5.jpg` (+ `_9x16` para Stories y Reels) | Vacaciones sin aburrimiento | «60 días de vacaciones. ¿Ya sabés qué hacer? ☀️ Una hoja, una tijera y unos 10 minutos: tu hijo arma su propio juguete en 3D…» |
| 2 | `24/12 - 2 \| VAC-N2_IMG_02_v1` | `VAC_02_auto-playa-hotel_4x5.jpg` (+ `_9x16`) | Un plan para todo el viaje | «Para el auto, la playa y el hotel. 🚗🏖️ Imprimís en casa, llevás las hojas en la mochila…» |
| 3 | `24/12 - 3 \| VAC-N2_VID_03_v1` | `VAC_03_video-vacaciones_9x16_sin-voz.mp4` | Las vacaciones, resueltas | «Tarde de calor, tablet sin batería y “¿qué hago?”. 😅…» |

- Textos completos y cuerpo común en `PACK-ANUNCIOS/3-VAC-vacaciones/TEXTOS_VAC.md`.
- **Sin estrellas ni puntajes inventados** en el título: la prueba social del método (⭐ 4.9/5) solo se usa cuando haya reseñas reales.
- Imágenes: subir el 4:5 y, en «personalizar por ubicación», el 9:16 para Stories y Reels.
- El video sale sin voz; si le agregás la voz, usar el guion de `TEXTOS_VAC.md`.
- Link con los UTMs de siempre (plantilla de `WIKI/nomenclatura-del-metodo.md`, la misma que en los anuncios actuales).

**Cuándo lanzarla:** mañana 25/12 a las 00:00, después del pico de Nochebuena, para que no compita con lo que está vendiendo hoy.

## 4. Cola de tandas (una por vez)
Pasar a la siguiente cuando la anterior haya gastado **11 a 16 USD** (2 o 3 veces el CPA objetivo) y haya al menos 48 h:

| Orden | Conjunto | Anuncios | Qué prueba |
|---|---|---|---|
| 1 | `24-12` | VAC_01, VAC_02, VAC_03 (video) | Vacaciones |
| 2 | `24-12 #2` | CUL_01, CUL_02, CUL_03 (video) | Anti-culpa («plan B») |
| 3 | `24-12 #3` | VAL_01, VAL_03, CAT_02 | Valor y catálogo |
| 4 | `24-12 #4` | REC_01, REC_03, REC_05 | Personajes (catálogo) |
| 5 | `24-12 #5` | REC_02, REC_04 + 1 a definir | Personajes con princesas |

Cortes dentro de una tanda (regla de `WIKI/testeo-de-creativos.md`): apagar un anuncio que llegue al CPA de equilibrio (5,52) sin ventas; **no matar** un anuncio con CPC bajo que todavía no vendió solo porque gastó poco.

## 5. Qué no hacer
- No duplicar anuncios ni campañas, no abrir una campaña paralela para la tanda nueva.
- No tocar 2Panda, 6-Gato ni 8-Panda mientras venden.
- No juzgar un anuncio nuevo antes de 11–16 USD.
- No cargar dos tandas a la vez.
- No dar por ganador a 5Zorro: 1 clic y 1 compra es ruido.

## 6. Registro
Después de cada tanda anotar en `claude/skills/ad-builder/references/historial-resultados.md`: gasto, CTR, CPC, carga, pagos iniciados, compras y CPA por anuncio.

## 7. Actualización 26/12: tanda T3 (repetición de T2) programada
El usuario programó un conjunto **T3** con tigre, zorro y nene de la tanda 2, que no recibieron gasto (1Tigre 0,35 USD, 3Nene 0,13, 5Zorro 1,79 con una sola compra anómala).
- Son anuncios **sin testear** (menos de 200 impresiones salvo el zorro), así que repetirlos en un conjunto propio es válido (`WIKI/testeo-de-creativos.md`: no matar anuncios con potencial solo porque gastaron poco).
- **Gasto mínimo del conjunto: 30 %** de la campaña; es la razón por la que no entregaron en T2.
- Nombre del anuncio con la fecha original y `#2` (ej. `21/12 - 3 #2`); un conjunto no puede llevar dos fechas.
- **Solo una tanda nueva por vez:** la tanda de vacaciones espera a que T3 gaste 11–16 USD.
- Verificar el estado real al activarla (V3). Versiones listas para todas las ubicaciones en `PACK-UBICACIONES-PANTALLAS/`.
- Zorro: vigilar la tasa de carga (36 % en la primera pasada); si sigue bajo 50 %, es tráfico de baja calidad.
