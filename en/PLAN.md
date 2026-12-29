# Mirar y ver en inglés · plan y estado

Dos libros al día, del 27 de diciembre de 2026 al 3 de enero de 2027. Uno por ejecución (0:34 y 11:34, hora de Madrid).
Si la ejecución no puede adjuntar repositorios (`add_repo`), se hace el primer libro pendiente cuyo repositorio sí esté adjunto, y se le dice a Tony cuáles faltan.
Una ejecución programada no puede añadir repositorios: solo ve los que tenía el chat donde se creó la tarea. Para los que falten, Tony crea la tarea de nuevo en un chat con los 16 añadidos.
Estados: `pendiente` · `en marcha` (di por qué capítulo va) · `traducido` (completo y comprobado, en la rama `en`) · `publicado`.

| Orden | Libro | Repositorio | Subtítulo en inglés | Estado | Notas |
|---|---|---|---|---|---|
| 1 | Python, volumen 1 | python-acinstitut | how your code thinks · Volume 1: The language | publicado | 27·XII·2026, en https://python.antonychanes.com/en/. Recorrido en la web real con Chromium (1280 y 390 px); el español, idéntico. Falta verlo en Safari y Firefox, que no se pueden instalar en la nube |
| 2 | R | r-acinstitut | how your code thinks | publicado | 27·XII·2026, en https://r.antonychanes.com/en/. Recorrido en la web real con Chromium (1280 y 390 px): 31 capítulos, portada, los visualizadores hasta el final, el laboratorio y las descargas. A la vez, con el sí de Tony, corregidos en el original los capítulos 1 a 4, 6, 7, 9 a 18, 20, 22 a 25 y 27 a 29, el grabador de trazas (avisos), la cabecera en tabletas, el mapa del sitio y el README del proyecto descargable. Sin volver a ejecutar aquí: Quarto, los tiempos del capítulo 23 y los ejemplos en Python y Julia. Falta verlo en Safari y Firefox |
| 3 | SQL | sql-acinstitut | how your code thinks | publicado | 28·XII·2026, en https://sql.antonychanes.com/en/. Recorrido en la web real con Chromium (1280 y 390 px): 29 páginas y la portada, los 163 visualizadores hasta el final, el laboratorio y las descargas; el español, igual que antes. Los programas, vueltos a ejecutar con PostgreSQL 19 (y Python, R y pgTAP); releído por seis revisores. Sin volver a ejecutar aquí: los tiempos del capítulo 25, data.table y RSQLite. El mismo día, con el sí de Tony, corregidos en el original 25 capítulos, los textos de los visualizadores, la cabecera en tabletas y móviles estrechos y el mapa del sitio (60 puntos). Falta verlo en Safari y Firefox |
| 4 | Git y GitHub (Git and GitHub) | git-acinstitut | how your history thinks | publicado | 28·XII·2026, en https://git.antonychanes.com/en/. Recorrido en la web real con Chromium (1280 y 390 px): 21 capítulos, portada, los 107 visualizadores hasta el final y todos los enlaces propios; el español, igual que antes. Todo lo de Git, vuelto a ejecutar con Git 2.98.0, y el libro del capítulo 18, con MyST 1.15.0. Sin volver a ejecutar aquí: el registro real de GitHub del capítulo 12 (se traducen sus comentarios) y lo que pide una cuenta de GitHub o Zenodo. Después, con el sí de Tony, corregidos en el original los capítulos 1, 2, 6 a 14 y 16 a 19, la cabecera en tabletas y móviles, y las direcciones del mapa del sitio. Falta verlo en Safari y Firefox |
| 5 | Julia | julia-acinstitut | how your code thinks | publicado | 28·XII·2026, en https://julia.antonychanes.com/en/. Los 27 capítulos, el laboratorio, la portada y los dos proyectos. Los programas, vueltos a ejecutar con Julia 1.13.4: el intérprete del laboratorio da lo mismo que Julia en los 414 programas, y 193 bloques de código, lo mismo en los dos idiomas. Releído por seis revisores. La web, construida y recorrida en Chromium (1280 y 390 px): 29 páginas y la portada, los 132 visualizadores hasta el final y el laboratorio; la cabecera, de 320 a 1440 px; el español, igual que antes. Sin volver a ejecutar aquí: las columnas de R y los tiempos exactos. Recorrido también en la web real: las páginas, los visualizadores hasta el final y el laboratorio; la web en español, igual que antes. Sin corregir en el original, a la espera de Tony: las erratas («Original:» y «Errata del original» en `en/diferencias.txt`), unas frases del visualizador, el laboratorio, que con `maximum()` a secas da un error de JavaScript en vez del de Julia (en las dos lenguas), y el mapa del sitio, que lleva `http://pre.render`. Falta verlo en Safari y Firefox. |
| 6 | C | c-acinstitut | how your code thinks | publicado | 28·XII·2026, en https://c.antonychanes.com/en/. Recorrido en la web real con Chromium (1280 y 390 px): 28 capítulos, la portada, los 188 visualizadores hasta el final, los 122 programas del laboratorio y todos los enlaces propios. Los programas, grabados con GCC 15.2, gdb 15.1 y Valgrind 3.22; releído por seis revisores. En la misma publicación, con el sí de Tony, corregidos en el original 21 capítulos, la página del laboratorio, el laboratorio (bucles y recursiones sin fin), la cabecera en tabletas y el mapa del sitio. Sin volver a ejecutar aquí: dos informes de AddressSanitizer (cap. 23) y unos restos de memoria (cap. 26), tomados de la grabación en español. Falta verlo en Safari y Firefox |
| 7 | C++ | cpp-acinstitut | how your code thinks | publicado | 28·XII·2026, en https://cpp.antonychanes.com/en/. Recorrido en la web real con Chromium (1280 y 390 px), en los dos idiomas: 28 capítulos, la portada, los visualizadores hasta el final y el laboratorio, con tres programas en Compiler Explorer. Los programas, grabados con GCC 15.2 y gdb; releído por seis revisores. En los 155 programas, el laboratorio dice lo mismo que el libro (con el GCC de aquí en lugar de Compiler Explorer). En la misma publicación, con el sí de Tony, corregidos en el original 25 capítulos, la página del laboratorio, cuatro comprobaciones, la cabecera en tabletas y el mapa del sitio. Sin volver a medir: los tiempos de los capítulos 20, 24, 25 y 27, que son del ordenador del original. Falta verlo en Safari y Firefox |
| 8 | Rust | rust-acinstitut | how your code thinks | en marcha | Primera versión de todo el libro, con los programas grabados (29·XII·2026). Falta: montar la web, probar los visualizadores y el laboratorio en el navegador, y la relectura |
| 9 | Go | go-acinstitut | how your code thinks | pendiente | |
| 10 | TypeScript | typescript-acinstitut | how your code thinks | publicado | 27·XII·2026, en https://typescript.antonychanes.com/en/. Recorrido en la web real con Chromium (1280 y 390 px). A la vez, con el sí de Tony, corregidos en el original los capítulos 3, 14, 16, 21 y 23, la cabecera en tabletas y móviles, y las direcciones del mapa del sitio. Falta verlo en Safari y Firefox |
| 11 | SageMath | sage-acinstitut | how your code thinks | pendiente | |
| 12 | MATLAB | matlab-acinstitut | how your code thinks | pendiente | |
| 13 | Lean 4 | lean-acinstitut | how your code thinks | pendiente | |
| 14 | Haskell | haskell-acinstitut | how your code thinks | pendiente | |
| 15 | Mojo | mojo-acinstitut | how your code thinks | pendiente | |
| 16 | Rattle | rattle-acinstitut | how your code thinks | pendiente | |

Después del 3 de enero: Python volumen 2 (Las librerías), Ciberseguridad, FrontEnd e IA. Los tres últimos tienen partes que
caducan y se revisan cada mes.

## Fallos conocidos, para más adelante

Apuntados por decisión de Tony. No se corrigen de paso al traducir otro libro: se hace cuando él lo diga.

- **`widgets/rutas.mjs` de R (y quizá de otros libros)** (28·XII·2026): con un solo apartado «A fondo» dice «los 1 apartados «A fondo» llevan». En SQL ya está
  corregido, en español y en su tabla de inglés: se copia de `sql-acinstitut/widgets/rutas.mjs` y `en/textos/rutas.mjs.txt`.
- **SQL, visualizador** (28·XII·2026; en las dos lenguas): el aviso de que los `NULL` van juntos en un grupo no sale si la clave del `GROUP BY` es una expresión
  (14-4, la segunda consulta de 15-2 y la primera de 26-2). No dice nada falso: solo falta.
- **R, laboratorio: el código de una función enseña el del grabador** (28·XII·2026; en las dos lenguas).
  - *Qué se ve:* con `f <- function(x) x + 1`, `body(f)`, `deparse(f)` y `as.list(f)` enseñan `.entra("f", 1L)`, `on.exit(.sale())`, `.va(1L)`…
    También `substitute(arg)`, si en el argumento hay una función anónima o un `tryCatch()`. Escribir `f` a secas sale bien. Ningún visualizador
    del libro lo enseña; donde más cerca queda es el capítulo 22, que habla de `substitute()` y `deparse()`.
  - *Causa (conocida):* `herramientas/trazar.R` reescribe el cuerpo de cada función para fotografiarla paso a paso (`instrumenta()`, `anonimas()`,
    `vigila()`), y esas funciones de R devuelven el cuerpo reescrito.
  - *Arreglo probado en una copia, a medias:* poner en el entorno `ayudas` un `body()` y un `deparse()` propios que pasen el resultado por `limpia()`,
    que ya quita las marcas. Con eso salen bien `body(f)`, `deparse(f)` y `deparse(substitute(arg))`.
  - *Lo que falta:* `as.list(f)` y `substitute()` a secas (no se puede envolver sin más, porque mira el entorno de quien la llama), y las llaves de
    más: `function(x) x + 1` vuelve como `{ x + 1 }`, porque `instrumenta()` no apunta que el original no las tenía.
  - *Al corregirlo:* volver a grabar en una copia (no debe cambiar ninguna traza) y pasar `en/comprobaciones/consola.R` y `laboratorio.cjs`.
