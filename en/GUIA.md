# Guía para traducir un libro de «Mirar y ver» al inglés

La fuente única de cómo se traduce la colección. Si Tony cambia algo del estilo, se cambia aquí y vale para todos los libros.
El modelo ya hecho está en esta misma carpeta: `chapters/07-loops.md`, `chapters/lab.md` y `textos/`.

## La regla que manda

**Un solo código, dos idiomas.** No se copia ni se retoca el código de un visualizador para hacerlo en inglés: sus frases van en
`en/textos/<archivo>.txt` («español⟹inglés», con el trozo del código tal cual) y `traduce.py` genera el archivo. Se para si queda
algo en español o si una frase de la tabla ya no está en el original. El texto en español no se toca nunca.

## Qué hay en la carpeta `en/` de cada libro

- `chapters/NN-name.md`: los capítulos, con el mismo número y el nombre en inglés (así la dirección también está en inglés).
- `index.md`, `myst.yml` (idioma, títulos y menú en inglés; en `nav`, un enlace «Español» al libro original).
- `textos/`: las tablas de frases. `traduce.py` y `compara.py`: copia exacta de los de `python-acinstitut`, rama `en`.
- `construye.py`: monta el libro en `en/_obra` (que va en `.gitignore`), vuelve a grabar los programas y, con `--web`, construye con `BASE_URL=/en`.
  Se adapta a cada libro: mira su README, su `herramientas/` y su `.github/workflows/publicar.yml`.
- `parejas.txt` y `diferencias.txt` (ver `compara.py`).
- Los programas de `programas/`, los datos y los archivos para descargar, también en inglés, dentro de `en/`.
- En `.github/workflows/publicar.yml`, el paso «Edición en inglés, en /en», como en `python-acinstitut`.

## Cómo suena

- Inglés de Estados Unidos en la ortografía, como la documentación de Python. Directo y claro, para quien empieza: frases cortas, «you», contracciones con naturalidad (`don't`, `it's`).
- Se traduce el sentido, no palabra por palabra. Si una frase suena a español, se reescribe. Nada se resume, se recorta ni se añade.
- Comillas “ ”, punto decimal (`3.14`), coma de millares (`1,000`), `%` pegado a la cifra (`70%`), fechas `December 26, 2026`. En los títulos, solo la primera palabra en mayúscula.
- «Mirar y ver» no se traduce: es la marca. En la portada se explica una vez: *“to look and to see”*. «AC Institut» tampoco.

## Glosario

| Español | Inglés |
|---|---|
| Punto de partida · La pregunta · La idea · Construcción | Starting point · The question · The idea · Building it |
| Conexiones · La grieta | Connections · What is still missing |
| Ejercicios · El solucionario · Solucionario | Exercises · The answers · Answers |
| Predice · Trampa · A fondo · ruta base | Predict · Trap · In depth · core route |
| Preguntas tipo examen · Simulacro | Exam-style questions · Mock exam |
| visualizador · laboratorio · taller · puesto | viewer · lab · workshop · station |
| traza · tabla de traza · traza a mano | trace · trace table · trace by hand |
| vuelta (de un bucle) · avance · acumulador | pass · progress · running total |
| casilla · etiqueta (de una variable) · marco | box · label · frame |
| cadena · lista · diccionario · tupla · conjunto | string · list · dictionary · tuple · set |
| clave → valor · cierre · desempaquetar | key → value · closure · unpack |
| lanzar / atender una excepción | raise / handle an exception |
| fichero, archivo · búfer · carpeta | file · buffer · folder |
| Paso · Reproducir · Reiniciar · Revelar · Proyectar | Step · Play · Restart · Reveal · Present |
| Modo predicción · Diagrama de flujo · Comprobar | Prediction mode · Flowchart · Check |
| Ejecutar y ver · Pista · Memoria · Pantalla | Run and watch · Hint · Memory · Screen |

Los términos propios de cada lenguaje, como los llama su documentación oficial en inglés. Los que hagan falta se añaden a esta tabla.

## Los programas

- Se traducen los nombres, los textos y los comentarios (`notas` → `grades`, `suma` → `total`), con las convenciones de cada lenguaje. Nunca un nombre que tape una función del lenguaje (`sum`, `list`, `max`).
- **Ningún resultado se escribe a mano.** Con los programas en inglés se vuelve a ejecutar el grabador del libro, y las cifras del texto se comprueban contra lo que sale.
- Si aquí no se puede ejecutar un lenguaje (GPU, MATLAB…), se traduce solo lo que no cambia la salida y se apunta en `PLAN.md` qué ha quedado sin volver a ejecutar.
- Los nombres de persona de los ejemplos se quedan. Los archivos de ejemplo se traducen con sus columnas.

## Lo que se adapta en vez de traducir

- Lo que solo funciona en español: el orden con tildes y eñes, la coma decimal, el punto y coma de los CSV. Se busca un ejemplo que enseñe lo mismo a un lector de inglés (que vea la coma decimal como «lo que te llega de Europa»).
- Normas y trámites de España: se dejan, diciendo que son de España. No se inventa la norma de otro país.
- Textos literarios y datos reales (el *Quijote*, estadísticas oficiales): se dejan en su idioma y se explican en una línea.
- Los enlaces entre libros van a `/en/` solo si ese libro ya está publicado en inglés; si no, al español, con «(in Spanish)».
- Cada adaptación se apunta en `en/diferencias.txt`.

## Antes de dar un libro por traducido

1. `python3 en/compara.py --completo` sin errores: mismos títulos, código, visualizadores, tablas, listas y cifras.
2. `traduce.py` sin avisos en todos los visualizadores y herramientas que ve el lector.
3. Las comprobaciones propias del libro (`comprobaciones/`), pasadas a la edición en inglés, sin fallos.
4. Relectura completa de cada capítulo junto a su original, frase a frase: sentido, tono y que nada suene traducido.
5. La web construida, servida en `/en` y recorrida en Chromium, WebKit y Firefox, a 1280 y a 390 píxeles: todas las páginas abren, todos los visualizadores llegan al final, el laboratorio o taller ejecuta un programa, no hay errores ni desborde y no queda español en pantalla.
6. El libro en español se sigue construyendo igual que antes.

## Guardar y publicar

- Todo va a la rama `en` de cada repositorio, con un commit por capítulo o dos, para poder retomarlo si se corta. **Nunca a `main`**: cada push a `main` publica la web.
- La rama se ve en GitHub, porque los repositorios son públicos, pero no cambia la web.
- Solo se publica un libro si Tony lo dice para ese libro. Entonces: traer lo último de `main` a `en`, volver a pasar las comprobaciones, unir `en` en `main`, esperar a la publicación y recorrer la web.
- No se crean versiones, etiquetas ni DOI.
