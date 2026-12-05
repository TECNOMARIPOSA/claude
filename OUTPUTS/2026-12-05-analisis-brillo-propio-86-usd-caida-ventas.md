---
fecha: 2026-12-05
pregunta: La oferta Brillo Propio ($18.900) está en equilibrio con 86 USD gastados y $165.000 netos. ¿Por qué tuvo un día de 5 ventas y después cayó a una por día?
fuentes: [WIKI/lectura-de-resultados.md, WIKI/metricas-y-kpis.md, WIKI/validacion-de-oferta.md, WIKI/pagina-de-ventas.md, OUTPUTS/2026-12-01-analisis-campana-brillo-propio-dias-1-2.md, claude/skills/ad-builder/references/historial-resultados.md]
---

# Brillo Propio · 86 USD · por qué se cayó de 5 ventas a 1 por día

## Estado (dólar tarjeta $2.100, neto ≈ 91 %)

| | Valor |
|---|---|
| Gasto | 86 USD = $180.600 |
| Neto | $165.000 |
| ROAS neto | **0,91** (−$15.600, ≈ −7 USD) |
| Ventas (estimado) | ~10: 5 del día 1 ($76.800) + ~5 a $18.900 ($88.200 ÷ $17.180) |
| CPA total | ~8,6 USD |
| CPA de equilibrio a $18.900 | 8,18 USD |
| Desde el día 3 (estimado) | 47,8 USD para ~5 ventas = ~9,3 USD, ROAS ~0,88 |

El «empate» lo sostiene el día 1. Sin él, la campaña pierde un poco.

## Por qué cayó, de más a menos probable

1. **El día 1 fue la excepción.** Ese día 14,7 % de las visitas compraron y 62,5 % de los pagos se cerraron; en 3 días fue 3,8 %. Con costo por visita de 0,31 USD y 3,8 % de conversión, una venta cuesta ~8,2 USD: a 10–12 USD por día salen 1–1,5 ventas. **Una por día es lo que predice la economía del embudo.** Los 5 fueron suerte más los primeros compradores fáciles que encuentra Meta (esto último es contexto general, no está en la wiki).
2. **Clics que no llegaban a la página.** El 01/12, con la landing de carrusel pesado, el Video 2 pasó de ~91–96 % de clics a visita a 46 %. Si esa landing siguió activa, el costo por visita real se duplicó.
3. **Gasto mal dirigido.** El Video 2 se llevaba ~72 % del gasto, 41 % de su gasto iba a Audience Network y sus inicios de pago cayeron de 4 en 17 visitas a 1 en 42. La Imagen 3 (CPA 1,83) casi no recibía presupuesto del CBO.
4. **Variables cambiadas durante el test.** Landing A → B → C, precio $16.900 → $18.900 (+11,8 %), anuncios nuevos (01/12, 04/12 «+150 proyectos» y 05/12). La wiki pide mínimo 3 días por cambio. Además «+150 proyectos» promete más de lo que dice la landing (+60 diseños, +100 proyectos).
5. **Ventas que no se ven.** Revisar pendientes de Mercado Pago en Impultienda (WIKI/lectura-de-resultados.md §1).
6. **Poca señal para Meta:** ~10 compras en ~8 días no estabilizan la optimización (contexto general).

## Qué no puedo concluir
No tengo la tabla diaria desde el día 3. No sé qué día subió el precio ni qué landing corre hoy.

## Datos para cerrar el diagnóstico
1. Tabla diaria: gasto, clics, visitas (UTMify), inicios de pago, ventas, y fechas de cambios de precio, landing y anuncios.
2. Clic → visita actual en UTMify, por anuncio.
3. Desglose por ubicación y frecuencia (Meta).
4. Ventas pendientes y rechazos en Impultienda.

## Lectura
Oferta casi validada, no validada: CPA 8,6 contra 8,18 de equilibrio (WIKI/validacion-de-oferta.md: validada = costo por compra menor a lo que entra). Con 86 USD gastados, el corte sano es ~2 tickets (≈ 17 USD por venta): no se apaga. Hay que mejorar el embudo (visita → inicio de pago: 8,4–10,7 % contra ~15 % de los ganadores en WIKI/lectura-de-resultados.md) y decidir la oferta nueva con el test de la landing.
