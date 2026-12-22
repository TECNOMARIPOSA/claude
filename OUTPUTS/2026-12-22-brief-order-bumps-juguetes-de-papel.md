---
fecha: 2026-12-22
pregunta: "Usa el dólar a 1900. Además arma un brief de order bumps"
fuentes: [WIKI/aumento-de-aov.md, WIKI/embudo-vsl-post-pago.md, WIKI/shopify-y-checkout.md, WIKI/metricas-y-kpis.md, WIKI/testeo-de-creativos.md, claude/skills/ad-builder/references/historial-resultados.md]
---

# Brief de order bumps · Mundo Papel (juguetes de papel)

## 1. Por qué hace falta (los números)

Dólar venta **1.900**, precio **$11.990**, comisión **$1.500** por venta (supuesto: fija).

| | Valor |
|---|---|
| Venta neta | $10.490 = **5,52 USD** |
| **CPA de equilibrio** | **5,52 USD** |
| ROAS de equilibrio (venta bruta ÷ gasto) | 1,14 |

Resultado de la campaña del 19 al 22/12 con ese equilibrio:

| Conjunto | Gasto | Ventas | CPA | Resultado neto |
|---|---|---|---|---|
| T-1 20/12 | 7,71 | 2 | 3,86 | +3,33 USD |
| T2 21/12 | 15,63 | 2 | 7,82 | −4,59 USD |
| **Total** | **23,34** | **4** | **5,83** | **−1,26 USD** (ROAS neto 0,95) |

Con el ticket actual cada punto de CPC importa demasiado: para ganar con una conversión realista (2,5–4 % de visita a compra) hace falta un CTR de 1,7–2,7 %. Subir lo que deja cada pedido es más seguro que esperar un CTR así (`WIKI/aumento-de-aov.md`: el backend es lo que permite pagar el tráfico más caro).

## 2. Cuánto sube el equilibrio

Cada $1.000 netos extra por pedido suben el CPA de equilibrio **0,53 USD** (1.000 ÷ 1.900). Supuesto: la comisión de $1.500 es fija; si se cobra también sobre el bump, restar ese porcentaje.

| Bump (precio) | Si lo compra el 10 % | 20 % | 30 % |
|---|---|---|---|
| $3.990 | 5,73 | 5,94 | 6,15 |
| $4.990 | 5,78 | 6,05 | 6,31 |
| $6.990 | 5,89 | 6,26 | 6,62 |

Ejemplo combinado: bump de $3.990 (20 %) + OTO post-pago de $9.990 (15 %) = +$2.296 por pedido → CPA de equilibrio **6,73 USD** (+1,21). Con tomas del 30 % y 25 % llega a ~7,47.

Referencias de la wiki: un bump debe superar el **20 %** de toma (es el piso) y uno bien montado rinde 30–40 % (`WIKI/aumento-de-aov.md`). El primer OTO post-pago apunta a 20–35 %, algo menos en Argentina, con 15 % como piso (`WIKI/embudo-vsl-post-pago.md`).

## 3. Estructura propuesta

Empezar con **1 bump en el checkout + 1 OTO post-pago**, no con cinco. La wiki dice que el post-pago vende más que el mismo producto como bump, y que Impultienda lo permite desde Argentina (`WIKI/aumento-de-aov.md`, `WIKI/shopify-y-checkout.md`).

| # | Dónde | Producto | Precio de prueba | Toma a buscar |
|---|---|---|---|---|
| 1 | Bump en el checkout | **Calendario de 30 días sin pantallas** (PDF): una actividad por día, con modelos del pack | $3.990 (tachado $7.990) | ≥ 20 % |
| 2 | OTO post-pago | **Pack «Personajes de cuentos»**: moldes extra (rey, pirata, hada, niño, niña, caballero) | $9.990 | ≥ 15 % |
| 3 (después) | Segundo bump o downsell | **Escenarios para jugar** (granja, ciudad, castillo): bases en 3D para sus figuras | $5.990 | a medir |

Por qué estos:
- El **calendario sin pantallas** se conecta con el problema que ya usan los anuncios, no promete nada médico y es rápido de producir.
- Los **personajes** ya existen como moldes propios en `OUTPUTS/juguetes-de-papel/moldes-navidad/personajes/`. **Todavía no se probaron impresos en papel.** Antes de venderlos hay que armar al menos uno y corregir lo que falle.
- Los **escenarios** son un complemento natural (se arman y se usan con las figuras).

## 4. Cómo escribir cada bump

Anatomía que convierte, según la wiki: **precio tachado y porcentaje**, **descripción persuasiva** (no solo título e imagen), y una descripción breve de qué se lleva. La descripción es lo que convierte.

Plantilla:
> **Sumá el «Calendario de 30 días sin pantallas» por solo $3.990** ~~$7.990~~ (50 % off)
> Una actividad por día, lista para imprimir: elegí el modelo, armá y a jugar. Para que nadie tenga que pensar «¿qué hacemos hoy?».

Reglas:
- **Sin promesas de salud ni de desarrollo** («mejora el enfoque»). Describir la actividad, no el resultado médico.
- **No inventar cifras de prueba social** («el 90 % de los compradores lo agrega»). Usar solo números reales cuando existan.
- **Sin marcas ni personajes registrados** en los productos ni en el texto.
- Mismo estilo visual y tono rioplatense que la landing (voseo).

## 5. Cómo medir

- **Semana de prueba** y no un solo día (`WIKI/aumento-de-aov.md`).
- Métrica principal: **ingreso extra por visitante** y no solo la toma. Ejemplo: si 100 visitantes dejan $1.000 de bump, son $10 por visitante, y eso es margen para pagar más por el tráfico.
- Registrar en el historial de la skill: ventas con y sin bump, toma, AOV real, CPA de equilibrio nuevo.
- Rotar un bump si la toma cae del piso (20 % en checkout, 15 % en OTO). Si anda bien, **no se toca**.
- Verificar que el **Pixel registre el valor total de la compra**, para que Meta vea el AOV real y no solo $11.990.

## 6. Pendientes antes de lanzar

1. **Confirmar en Impultienda** si el checkout permite un bump (la wiki menciona personalización del checkout con HTML y OTOs post-pago ilimitados, pero no confirma bumps). Si no se puede, usar el OTO post-pago como primera oferta, o un add-on dentro de la landing.
2. **Producir el calendario** (PDF) y el pack de personajes, y probar la impresión.
3. **Definir si la comisión de $1.500 es fija o porcentual**, para ajustar los números.
4. **Comparar el dólar con el que Meta realmente debita la tarjeta** (impuestos y percepciones), porque cambia el equilibrio.
5. Crear imágenes de portada de cada producto en el mismo estilo de la landing.

## 7. Riesgos
- Más ofertas pueden **bajar la conversión del pago principal** si distraen. Por eso se empieza con uno.
- Un bump que parece «extra» de baja calidad daña la confianza. Tiene que ser útil de verdad.
- Con solo 4 ventas por semana de datos, la toma del bump va a ser ruido durante un tiempo: no decidir antes de ~20 pedidos.
