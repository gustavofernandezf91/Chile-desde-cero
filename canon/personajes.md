# Hoja de modelo de personajes — Chile, desde cero

Estado: canon congelado (decisión D14, 8 de diciembre de 2026).
Fuente: ocho hojas de personajes de Otro.Dato entregadas por Gustavo (`canon/referencias/`).

Los personajes de la serie son los de Otro.Dato, sin rediseño. Este documento describe el
canon tal como existe, para que cada personaje nuevo se pida y se revise contra él.

## Método de producción (el actual)

1. ChatGPT genera una **hoja por personaje**: el mismo personaje en 4 a 8 poses o
   expresiones, sobre **fondo verde croma plano**, sin texto.
2. El motor separa cada pose del verde (`motor/extraer_poses.py`) y la guarda como PNG
   con transparencia en el catálogo (`PER-xxx_poseNN.png`).
3. La animación cambia de pose a saltos, sobre una cámara suave.

## Rasgos del canon (presentes en todas las hojas)

| Rasgo | Cómo es |
| --- | --- |
| Material | Fieltro y cartulina recortados, en capas superpuestas, con fibras visibles y una sombra leve entre capas |
| Proporción | Cabeza grande y redonda, cerca de un 40 % de la altura total; cuerpo pequeño y extremidades cortas |
| Ojos | Grandes, blancos, redondos u ovalados, muy juntos, con pupila negra pequeña |
| Cejas | Gruesas y oscuras; cargan buena parte de la expresión |
| Nariz y boca | Nariz pequeña (botón o curva); boca simple; abierta, con interior rosado o rojo |
| Manos y pies | Manos redondeadas con dedos simples; zapatos o sandalias de punta redonda |
| Pelo | Masas de fieltro con textura, cortadas en mechones grandes |
| Marcas gráficas | Tres trazos amarillos recortados para sorpresa o énfasis; nubecitas de cartulina al correr |
| Paleta | Tierras y apagados para el pasado; colores saturados (amarillo, azul) para el presente |

## Dos variantes que conviven hoy

| Variante | Hojas | Rasgo distintivo |
| --- | --- | --- |
| A. Fieltro sin contorno | Vendedores de pescado y papas fritas, procesión colonial con comida, mineros, joven de polerón amarillo, set mapuche y colonial | Bordes definidos solo por el corte y la sombra del fieltro |
| B. Con contorno negro | Joven con cola de caballo y lentes, locutor y manifestante de boina, revolucionario francés | Línea negra alrededor de cada pieza, color más plano |

**Decisión pendiente (D15):** en una misma escena no conviene mezclar A y B. Se recomienda
la variante A para *Chile, desde cero*: es la mayoritaria y la del set chileno.

## Reglas para pedir personajes nuevos

- Un personaje nuevo se pide **con una de las hojas de referencia adjunta** en el chat de
  ChatGPT, para que copie material, proporción y ojos.
- Fondo verde puro `#00FF00`, liso y sin sombras sobre el fondo. Las hojas actuales traen
  verdes distintos entre sí; el script lo tolera, pero un verde fijo ahorra revisiones.
- Poses separadas por espacio suficiente: que ninguna pose toque a otra.
- Marcas de sorpresa y objetos sueltos cerca de su pose, no entre dos poses.
- Prompts y fichas describen los rasgos y **nunca nombran South Park** ni otra serie.

### Bloque de estilo para ChatGPT (pegar al inicio, con una hoja de referencia adjunta)

```
Character sheet in the exact style of the attached reference: handmade felt and
cardstock cutout characters, layered pieces with visible fibers and soft shadows
between layers, no black outlines. Oversized round head (about 40% of total height),
small body, large white round eyes close together with small black pupils, thick dark
eyebrows, small simple nose, simple mouth. Same character identical in every pose.
[N] poses in a regular grid with generous space between them, none touching.
Flat pure chroma green background #00FF00, no shadows on the background, no text.
Character: [quién, época, lugar]. Clothing: [vestuario documentado, ficha VES-xxx].
Poses: [lista].
```

## Representación

- La diversidad de origen se expresa con tono de piel, peinado y vestimenta, **nunca
  exagerando rasgos faciales**.
- Las hojas actuales usan casi siempre el mismo tono de piel claro durazno. Para pueblos
  originarios, afrodescendientes y población mestiza hace falta una **gama documentada
  de tonos de piel** dentro del mismo material de fieltro.

## Revisión histórica del vestuario de las hojas actuales

| Hoja | Observación | Acción |
| --- | --- | --- |
| Mapuche y colonial | Trarilonko, makuñ, joyas de plata (trapelakucha, aros) y faja. La platería mapuche se desarrolla sobre todo desde el siglo XVIII | Verificar antes de usar estas joyas en T02 y T03 (siglo XVI) |
| Mineros | Sombreros vaqueros y overoles de mezclilla: aspecto de fiebre del oro de California | Sirve para E071; no reutilizar como pirquineros, salitreros ni mineros del carbón sin vestuario documentado |
| Procesión colonial | Rebozos, delantales y comida (cazuela, mariscos, pan) | Revisar cada alimento contra fuentes de la época antes de usarla |
| Revolucionario francés | Bicornio con escarapela tricolor y banda | Uso fuera de Chile (E051, contexto de 1808) |
| Jóvenes de hoy | Polerón amarillo, mochila, celular | Candidatos a personajes del presente para el bloque «huella» |

## Ficha de cada personaje en el catálogo

```yaml
id: PER-001
nombre_de_trabajo: joven del presente
variante: A
epoca: presente
vestuario: VES-000
hoja_origen: canon/referencias/otrodato_joven_poleron_amarillo.jpg
poses: [saluda, sorpresa, celebra, duda, explica, señala]
episodios: []
```
