# Canon de personajes — Chile, desde cero

Estado: aprobado (D14 y D15, 8 de diciembre de 2026).

**Todos los personajes de la serie se crean desde cero en ChatGPT.** Las hojas de
`canon/referencias/` son solo referencias de estilo de Otro.Dato: no son personajes de la
serie y no se reutilizan en ningún episodio.

## Flujo para crear un personaje

1. Claude investiga el personaje (época, lugar, vestuario documentado) y escribe su ficha.
2. Claude entrega a Gustavo **un prompt completo por personaje**: bloque de estilo fijo +
   bloque del personaje + bloque técnico.
3. Gustavo genera la hoja en ChatGPT y la envía por el chat a Claude.
4. Claude revisa la hoja contra este canon y contra la ficha (estilo, vestuario, anacronismos).
   Si algo falla, entrega un prompt de corrección.
5. Aprobada la hoja, Claude la guarda en `01_personajes` de Drive, el motor separa cada pose
   (`motor/extraer_poses.py`) y el personaje entra al catálogo con su código PER.
6. Para nuevas poses del mismo personaje en episodios posteriores, se adjunta en ChatGPT
   **su propia hoja aprobada** para mantenerlo idéntico.

## Rasgos del estilo

| Rasgo | Cómo es |
| --- | --- |
| Material | Fieltro y cartulina recortados, en capas superpuestas, con fibras visibles y una sombra leve entre capas |
| Contorno | **Sin línea negra** (D15): los bordes los definen el corte y la sombra del fieltro |
| Proporción | Cabeza grande y redonda, cerca de un 40 % de la altura total; cuerpo pequeño y extremidades cortas |
| Ojos | Grandes, blancos, redondos u ovalados, muy juntos, con pupila negra pequeña |
| Cejas | Gruesas y oscuras; cargan buena parte de la expresión |
| Nariz y boca | Nariz pequeña (botón o curva); boca simple; abierta, con interior rosado o rojo |
| Manos y pies | Manos redondeadas con dedos simples; calzado de punta redonda |
| Pelo | Masas de fieltro con textura, cortadas en mechones grandes |
| Marcas gráficas | Tres trazos amarillos recortados para sorpresa o énfasis; nubecitas de cartulina al correr |
| Paleta | Tierras y apagados para el pasado; colores saturados para el presente |

## Representación

- La diversidad de origen se expresa con **tono de piel, peinado y vestimenta**, nunca
  exagerando rasgos faciales.
- Cada ficha fija el tono de piel con una palabra de la gama: claro, trigueño claro,
  trigueño, moreno, moreno oscuro. Las referencias usan casi siempre un solo tono claro;
  la serie no.
- El vestuario sale de la investigación del episodio, no de la imaginación del modelo.
  Anacronismos a vigilar: joyas de plata mapuche antes del siglo XVIII, vestimenta
  «del oeste» en mineros chilenos, ropa colonial genérica de otros países.

## Prompt de personaje (plantilla)

Los prompts van en inglés porque ChatGPT sigue mejor las instrucciones de estilo; la ficha
del personaje queda en español en el repositorio.

```
STYLE (fixed, do not change):
Original character design, handmade felt and cardstock cutout look. Layered flat pieces
with visible felt fibers and soft drop shadows between layers. No black outlines: edges
are defined only by the cut and the shadow of each piece. Oversized round head (about 40%
of total height), small body, short limbs. Large white round-to-oval eyes set close
together with small black pupils, thick dark felt eyebrows, small simple nose, simple
mouth. Rounded mitten-like hands with simple fingers. Hair as big textured felt locks.
Warm, soft studio lighting. Do not imitate any existing cartoon or TV character.

CHARACTER:
[Quién es, edad aproximada, época y lugar]
Skin tone: [tono de la gama]. Hair: [peinado y color].
Clothing (historically documented): [prenda por prenda, con color y material].
Props: [objetos en mano].
Personality in the face: [rasgo de expresión].

SHEET (fixed):
One character sheet showing the SAME character, identical in every pose.
[N] poses in a regular grid with generous empty space between them; no pose touches another.
Poses: [lista numerada].
Flat pure chroma green background #00FF00, evenly lit, no shadows on the background,
no floor, no text, no labels, no frames. Full body visible in every pose.
```

## Ficha de cada personaje

```yaml
id: PER-001
nombre_de_trabajo:
episodio_origen:
epoca:
lugar:
tono_de_piel:
vestuario: VES-001        # con sus fuentes en la ficha VES
fuentes_visuales: []      # grabados, fotos o descripciones usadas
prompt: personajes/PER-001_prompt.txt
hoja_aprobada:            # ruta en Drive
poses: []
episodios: []
```
