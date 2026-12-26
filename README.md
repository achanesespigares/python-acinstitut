# Mirar y ver · Python · cómo piensa tu código. Volumen 1: El lenguaje

[![DOI](https://zenodo.org/badge/github/1462125748.svg)](https://doi.org/10.5281/zenodo.25642499)

Primer volumen del libro de Python: el lenguaje, de cero al PCEP y al PCAP. El [volumen 2, las librerías](https://librerias.antonychanes.com), trata pandas, NumPy y otras.

Libro de Python de Antonio Chanes Espigares, hecho con **Jupyter Book 2** (motor MyST). Su seña de identidad: los programas se ven ejecutarse paso a paso, con la lista dibujada como casillas, el puntero que avanza, las variables, las condiciones evaluadas y la tabla de traza.

## Estructura

```
myst.yml                    configuración del libro (índice, tema, JupyterLite)
index.md                    portada y hoja de ruta
capitulos/
  00-como-leer.md           cómo usar el libro y los visualizadores
  01-especificacion.md · 02-algoritmo.md · 03-trazas.md                    bloque 0
  04-variables-asignacion.md · 05-tipos-de-datos.md · 06-condicionales.md   bloque 1
  07-bucles.md · 08-recorrer-listas.md                                     bloque 2
  09-funciones.md · 10-cadenas.md · 11-diccionarios.md                     bloque 3
  21-como-funciona-python.md · 22-listas-a-fondo.md · 23-tuplas-y-conjuntos.md
  24-funciones-a-fondo.md · 25-bucles-a-fondo.md · 26-cadenas-y-formato.md
  27-csv-math-random.md                                                    bloque 3+ (todo el PCEP)
  12-modulos.md · 13-excepciones.md · 14-clases.md                         bloque 4
  15-comprensiones.md · 16-funciones-valores.md · 17-ficheros.md
  18-clases-a-fondo.md · 19-cadenas-a-fondo.md · 20-probar-y-depurar.md    bloque 5
  laboratorio.md                                                           el laboratorio: tu código, paso a paso
  cobertura.md                                                             el temario oficial objetivo a objetivo (lo escribe herramientas/cobertura.py)
  simulacro-pcep.md · simulacro-pcap.md                                    simulacros de examen
  curso-mapa.md · curso-modulo-1.md · curso-modulo-2.md
  curso-proyecto-1.md · curso-proyecto-2.md                                el curso en 30 sesiones
widgets/traza.mjs           el visualizador (anywidget), con sus estilos dentro
herramientas/trazar.py      genera las trazas ejecutando el código con sys.settrace
herramientas/laboratorio.py  el puente del laboratorio: el navegador (Pyodide) lo ejecuta junto a trazar.py
herramientas/cobertura.py    escribe capitulos/cobertura.md y avisa si algún objetivo del temario queda sin cubrir
herramientas/preguntas.py   comprueba el banco de preguntas ejecutándolo y lo coloca en el libro
herramientas/sesiones.py    los cuadernos de Colab y las diapositivas de las 30 sesiones, a partir de la guía y los capítulos
cuadernos/                  sesion-NN.ipynb (uno por sesión) y proyecto-1/2.ipynb, que se abren en Colab desde GitHub
diapositivas/               fuentes/sesion-NN.typ y comun-diapos.typ; pdf/ac-institut/ se publica en la web
preguntas/pcep.py           banco de preguntas tipo examen PCEP (original), con su sección y su capítulo
preguntas/pcap.py           banco de preguntas tipo examen PCAP (original)
pdf/                        la guía del curso en PDF: md2typ.py convierte las páginas curso-*.md a Typst (paquete ac-institut)
descargas/                  los PDF ya generados, enlazados desde la portada
estilo/ac-institut.css      piel AC Institut (vino, Montserrat, Arimo, IBM Plex Mono)
mirar-y-ver/                el laboratorio «Mirar y ver · cómo piensa tu código»: 8 áreas y 22 puestos, en /mirar-y-ver/
.github/workflows/          publicación automática en GitHub Pages
```

## Trabajar con el libro

Requisitos: Node 18 o superior y Python 3.11 o superior.

```bash
npm ci                 # instala MyST en la versión fijada (1.12.0)
npm run trazas         # regenera las trazas de todos los capítulos
npm start              # vista previa en http://localhost:3000
npm run build          # versión estática en _build/html
```

## Cuadernos y diapositivas de las sesiones

```bash
python3 herramientas/sesiones.py         # cuadernos/ y diapositivas/fuentes/, y la línea «Material.» de la guía
python3 herramientas/sesiones.py --pdf   # además, los PDF con las dos pieles (ac-institut y rocafort)
```

Todo sale de `capitulos/curso-modulo-*.md`, `curso-proyecto-*.md` y de los capítulos: si cambian, se vuelve a ejecutar. El script ejecuta cada cuaderno para comprobarlo y marca las celdas que acaban en error a propósito. Los PDF necesitan `pdf/paquetes` y `pdf/fuentes` (el paquete ac-institut, desde Dropbox). Las diapositivas con la piel de Rocafort no se suben al repositorio. Los cuadernos se abren en Colab con `https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/cuadernos/sesion-NN.ipynb`.

Con la distribución oficial de Jupyter Book 2 funciona igual: `jupyter book start` y `jupyter book build --html`.

## Añadir un programa visualizado

En el capítulo, escribe la celda de código y, justo debajo, el visualizador con su configuración:

````markdown
```{code-cell} python
notas = [7, 4, 9, 6, 8]
total = 0
for nota in notas:
    total = total + nota
print("Suma:", total)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Recorrer una lista y sumar","etiqueta":"for · elemento a elemento",
 "idea":"…","lista":"notas","cabecera":3,"puntero":"nota","foco":"vuelta",
 "columnas":["nota","total"],"fila_en":"fin_iteracion"}}
```
````

Después ejecuta `npm run trazas`: el script ejecuta el código de la celda y escribe la traza dentro del bloque. Las claves de `config` están explicadas al principio de `herramientas/trazar.py`.

## Notas técnicas

- El visualizador usa la directiva `{anywidget}` de MyST (disponible desde mystmd 1.8.2; la documentación la marca como experimental). Por eso la versión de MyST está fijada en `package.json`.
- Los estilos del widget van dentro de `traza.mjs`, no en un `.css` aparte: con mystmd 1.12.0 la opción `:css:` descargaba la hoja pero no la aplicaba.
- Las celdas `{code-cell}` se pueden ejecutar en el navegador (JupyterLite, `jupyter: lite: true` en `myst.yml`).

## Cómo citarlo

Chanes Espigares, A. (2026). *Mirar y ver · Python · cómo piensa tu código. Volumen 1: El lenguaje* (versión 0.1.0). AC Institut. <https://doi.org/10.5281/zenodo.25642500>

Ese DOI lleva siempre a la 0.1.0. Para recomendar el libro en general, usa <https://doi.org/10.5281/zenodo.25642499>, que lleva a la última versión.

## Licencia

[CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es). Además, los programas de ejemplo del libro y del laboratorio pueden copiarse, modificarse y compartirse libremente para aprender o enseñar.
