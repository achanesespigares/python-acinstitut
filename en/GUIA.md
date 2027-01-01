# Guía para traducir un libro de «Mirar y ver» al inglés

La fuente única de cómo se traduce la colección. Si Tony cambia algo del estilo, se cambia aquí y vale para todos los libros.
El modelo ya hecho es el volumen 1 de Python, completo, en esta misma carpeta: `chapters/`, `preguntas/`, `mirar-y-ver/` y `textos/`.

## La regla que manda

**Un solo código, dos idiomas.** No se copia ni se retoca el código de un visualizador para hacerlo en inglés: sus frases van en
`en/textos/<archivo>.txt` («español⟹inglés», con el trozo del código tal cual) y `traduce.py` genera el archivo. Se para si queda
algo en español o si una frase de la tabla ya no está en el original.
Ojo con el apóstrofo: dentro de una cadena entre comillas simples, `you're` la corta (`you are`). El texto en español no se toca nunca.

## Qué hay en la carpeta `en/` de cada libro

- `chapters/NN-name.md`: los capítulos, con el mismo número y el nombre en inglés (así la dirección también está en inglés).
- `index.md`, `myst.yml` (idioma, títulos y menú en inglés; en `nav`, un enlace «Español» al libro original).
- `textos/`: las tablas de frases. `traduce.py` y `compara.py`: copia exacta de los de `python-acinstitut`, rama `en`. `traduce.py` lee JavaScript, Python, HTML, Typst, R y Julia; para otro lenguaje, se le añade un lector.
- `construye.py`: monta el libro en `en/_obra` (que va en `.gitignore`), vuelve a grabar los programas y, con `--web`, construye con `BASE_URL=/en`.
  Se adapta a cada libro: mira su README, su `herramientas/` y su `.github/workflows/publicar.yml`.
- `parejas.txt` y `diferencias.txt` (ver `compara.py`). `estilo-en.css`: el retoque del menú para el enlace «Español»; vale tal cual para todos los libros.
  La versión buena es la de `git-acinstitut`: es la de `typescript-acinstitut` más tres reglas para los títulos largos. Se copia de allí y se mira la cabecera
  de 320 a 1440 px, de 5 en 5.
- Lo que un programa del libro genera (la página del temario, los cuadernos de Colab, las diapositivas) no se traduce a mano: se traduce el
  generador con una tabla y `construye.py` lo escribe. Lo que tiene que verse desde GitHub o no se puede compilar al publicar se copia a `en/`
  (`notebooks/`, `slides/`, `downloads/`).
- `traduce.py` sabe leer `.js`, `.mjs`, `.py`, `.html`, `.svg`, `.typ`, `.R` y `.jl`. En las tablas, una línea que empieza por `# ` es un comentario y una que empieza
  por `=` es un trozo que se deja como está: si la frase empieza así, se coge un poco más de código por delante.
- Los programas de `programas/`, los datos y los archivos para descargar, también en inglés, dentro de `en/`.
- En `.github/workflows/publicar.yml`, el paso «Edición en inglés, en /en», como en `python-acinstitut`.
- Si el libro guarda grabado lo que contestó su lenguaje (`datos/`), el inglés guarda lo suyo en `en/datos/`: `construye.py --graba` lo vuelve a
  grabar y `--web` solo lo lee. Así, publicar no depende de la versión que haya instalada ese día. Modelo: `typescript-acinstitut/en/construye.py`.
- `comprobaciones/`: las de `typescript-acinstitut/en/comprobaciones/` se adaptan a cada libro (`datos.py`, lo grabado en los dos idiomas;
  `visualizadores.py`, los datos de cada visualizador; `bloques.py`, los bloques de código; `afirmaciones.py`, lo que dicen los ejercicios).
  En `git-acinstitut/en/comprobaciones/`, `visualizadores.py` compara también los bloques de código signo a signo, y `web.cjs` pulsa todos los botones de cada visualizador.
  En `r-acinstitut/en/comprobaciones/` hay además dos que sirven casi tal cual para cualquier libro: `web.cjs`, que recorre la web entera a dos anchos, y `laboratorio.cjs`.
  En `julia-acinstitut/en/comprobaciones/`, para los libros con intérprete propio y programas grabados: `conformidad.py` (el intérprete en inglés contra el lenguaje de
  verdad, con los programas de los capítulos, los del laboratorio y el banco de pruebas), `trazas.py` (cada programa, paso a paso, en los dos idiomas),
  `consola.py` (la consola del visualizador contra el lenguaje sin grabador), `bloques.py` (los bloques de código, ejecutados en los dos idiomas) y `proyectos.py` (los proyectos para descargar).
- Dentro de una tabla de Markdown, un `|` en `código` se escribe `\|`: a secas, parte la columna en la web, aunque el archivo parezca bien.

## Cómo suena

- Inglés de Estados Unidos en la ortografía, como la documentación de Python. Directo y claro, para quien empieza: frases cortas, «you», contracciones con naturalidad (`don't`, `it's`).
- Usos de Estados Unidos, no británicos: `graded`, no `marked`; `toward`, no `towards`; `the other way around`, no `round`; `take an exam`, no `sit`; `second to last`, no `last but one`; `passing score`, no `pass mark`; `ATM`.
- `data` va en singular (`the data comes`, `a piece of data`). «Un texto» de Python es `a string`; en general, `text`, sin artículo.
- Una variable «vale» algo: `is`, `has the value`; no `is worth`.
- «Al ejecutar» es `when the program runs` o `at runtime`; no `while running`. «Se aprende la función» es `the function is defined`; no `is learned`.
- El sitio de una lista es su `position`, no su `place`. Apuntar es `write down`, no `note down`. Un impreso se `fills out`. Fiarse es `take it on faith`, no `on trust`. Un horario es un `schedule`, no un `timetable`.
- Una nota se saca `on an exam`, no `in`. Seguir adelante es `keep going`, no `carry on`. Una cuenta es `the calculation` o `the math`; `sum` es solo una suma. Contar un resultado es `present`, no `tell`.
- «Por dentro», con un verbo, es `internally`; `on the inside` solo vale para una cosa que se abre. «Sacar» un elemento es `get`, no `take out` (parece quitarlo). Una recta `fits` los puntos o pasa `through` ellos, no `between`.
- La coma que en español hace de verbo («`sub()` cambia el primero, y `gsub()`, todos») no existe en inglés: se repite el verbo (`and gsub() replaces all of them`).
- Calcos que se repitieron en el libro de Git: «Que X no quiere decir que Y» es `Just because X doesn't mean Y`, no `That X…`; una respuesta no empieza por `That…`;
  «se da cuenta» sin más es `notices`, no `realizes`; «nace» es `starts`; «sale» es `you get` o `it prints`, no `it comes out`; «repetir un fallo» es `reproduce`;
  «la cruz roja» es `the red X`; el desarrollo de un problema son `the steps`, no `the working`; `afterward`, no `afterwards`. Un `it` tiene que tener cerca su nombre.
- Calcos que se repitieron en el libro de Julia: «repartir» el trabajo es `split up` o `divide`, no `share out`; un fallo del programa es un `bug`, no un `fault`;
  «una sola solución» es `exactly one solution` o `a unique solution`; «el ritmo» al que cambia algo es `rate`, no `speed`; «cambia k por 5» es `set k = 5`;
  `println` `prints`, no `writes`; «elegir al azar» es `choose at random`; se dice `it has`, no `it has got`; la compra son `groceries`.
  «16 decimales», si son dieciséis números, son `16 decimal numbers`: `16 decimals` son cifras.
- Calcos que se repitieron en el libro de C: «detrás de», en la memoria, es `after`, no `behind`; «entre dos enteros» es `with two integers`; «sin signo» es `unsigned`,
  no `without a sign`; un bit «a 1» está `set to 1`, no `at 1`; «al compilar» es `at compile time`, y un error, `a compile error`; un programa que se rompe `crashes`
  (`breaks` es pararse en un breakpoint); «sin nada» (sin herramientas) es `with no tools`; «como siempre» es `as usual`; «valiendo 3» es `equal to 3`; `anymore`, junto.
  Un texto del programa es `a string`, también en la frase de un visualizador. «El de b», «la de main» son `b's` o se repite el nombre, no `the one of b`.
- Calcos que se repitieron en el libro de Rust: «mide 8 bytes» es `takes up 8 bytes` o `is 8 bytes`, no `measures`; «un trozo de programa» es `a piece of code`; «lo que sale» es
  `what you get`, y «sale verde» es `it's green`, no `comes out`; «viene de serie» es `built in` o `comes standard`, no `as standard`; «¿Y un…?» es `What about a…?`; «se queda sin nadie que mire»
  y otras frases sin verbo se escriben con él; «son las tres…», para presentar algo, es `these are`, no `they are`; «el inspector», «el cocinero», «el conserje» son `they`, siempre.
  Británicos que se colaron: `carry on`, `hatch`, `signposted`, `can't be bothered`, `made to measure`, `the odd…`, `no use`, `onwards`, `sums` por cuentas, `booked`.
- Calcos que se repitieron en el libro de Go: «era de 3» (un array) es `only had room for 3`, no `was of 3`; «sale» es `you get` o `it prints`; «al compilar» es `at compile time`; «por dentro» es `internally`,
  y en un título, `Inside a map`; «sin fin» es `endless` o `never stops`, no `without end`; «hecho a medida» es `custom`; «de fuera» (un paquete) es `third-party`; «¿Y el vino?» es `What about the wine?`;
  «un cierre lo ven todos» es `when it's closed, everybody sees it`; una variable que «vale» algo raro no es `odd` (es impar); `a ticket counter` es una taquilla; `is no mistake` es «es a propósito».
  Británicos que se colaron: `washing up`, `in one go`, `gets on with`, `has a look`, `notice board`, `where it's up to`, `mind you`, `share out`, `on offer`, `the whole of`, `fault` por fallo del programa.
  Los nombres de persona de las goroutines (Ana, Luis) no admiten `it`: se repite el nombre o se da la vuelta a la frase.
- Calcos que se repitieron en el libro de SageMath: «¿Y X?», en una pregunta, es `What about X?`, no `And X?`; «¿Qué dan `A = …` y `f(A)`?» es `With A = …, what does f(A) give?`;
  «operar con» es `use it with` o `calculate with`; «se convierte solo» es `is converted automatically`, no `on its own`; `^` `is the power operator`, no `is the power`;
  «frente a» es `versus`, no `against`; «crece sin límite» es `without bound`; una integral que vuelve «sin hacer» está `unevaluated`, no `undone`; «calcular *f* en un punto» es `evaluate`;
  «de verdad» es `actual`, no `real`, si se habla de números o de vectores (`a real integer` se entiende como «un número real»); un resultado es `wrong`, no `false`;
  «los de en medio», cerca de unos, no es `the ones in the middle`, sino `the numbers in the middle`; «cuadrado», de un entero, es `perfect square`; «hacia atrás» es `by working backward`.
- Calcos que se repitieron en el libro de MATLAB: la coma que hace de verbo, sobre todo en listas y en «Conexiones» («`b = a`, de *Vectores*») y también detrás de «y»: se escribe el verbo (`and Y gives 0`);
  «el error más típico» es `the most common mistake`; «del orden de» es `on the order of`; «avanzar de 1 en 1» es `in steps of 1`; «pasar a la final» es `move on to`; «poner» en una casilla es `store`, y en la
  pantalla, `print`; «servir para» es `you can use it to`; «con la función sin argumentos» es `if you call the function with no argument`; «son las…», para presentar algo, `these are`; «datos de verdad» es
  `real-world data`; «desde R2025a», delante de la frase, es `starting in R2025a`; «y si…», en una pregunta, `what if…`. Británicos que se colaron: `go through to`, `in one go`, `the whole of`, `afterwards`, `carry on`.
- Calcos que se repitieron en el libro de Lean: «ver que», si es demostrar, es `show that` o `prove that`, no `see that`; una afirmación `is true` o `isn't true`, no `happens`; «absurdo» es `a contradiction` o `impossible`,
  no `absurd`; «delante de la flecha» es `before the arrow`, no `in front of`; «cerrar» lleva siempre su objeto (`closes the goal`); «una meta queda» es `is still open`, no `is left` (con `left` y `right` en el panel, confunde);
  «el de *q*», «la de *x*²» repiten el nombre, no `the one of`; «lo que queda escrito» es `what ends up in the proof`; «se escribe como aplicar una función» es `you write it the way you apply a function`;
  «el siguiente», de un natural, es `successor`; una escalera con pisos es `a staircase`, no `a ladder`; «tantas veces esta más tantas veces la otra» es `a multiple of this one plus a multiple of that one`.
- Calcos que se repitieron en el libro de Haskell: «¡Qué rapidez!» es `That was fast!`, no `How fast!`; «es lo que hemos visto» es `that's what we saw`; «eran justo esto» es `that's exactly what… were`; «lo de detrás» es `what comes after it`,
  no `behind`; «vuelve como fue» es `comes back just as it was`; «sale sola» es `you get it for free`; «se queda con la primera» es `uses the first one`; «trae» es `brings back` o `provides`; «nació para» es `was created to`; «pasaron a» (ideas, de un
  lenguaje a otro) es `made their way into`; «de más a menos veces» es `from most to least frequent`; «el `Ord` de C», «la casilla de la cola» son `C's Ord`, `the tail's box`; «lo de la suma de antes» repite qué era; `a sign` es un cartel: un signo es `a symbol`.
  Británicos que se colaron: `washing up`, `as at school`, `the whole of`, `there's the mystery solved`, `time goes on…` por gastar el tiempo, `goes on looking`.
- Calcos que se repitieron en el libro de Mojo: una frase sin verbo, con la coma haciendo de «es» («La segunda, cuando…», «Y el contador, a cero»), lleva su verbo en inglés (`The second one is for when…`); `it` y `they` al empezar una nota de un
  visualizador dicen quién (`the list`, `vectorize`); «quédate con una frase» es `just remember one thing`, no `keep one sentence`; «se reparte» es `divide up the work`; «no se atreve» no es `doesn't dare`; «escribir en» una casilla es `write to`;
  «¿se nota?» es `can you tell the difference?`; «otro resultado» es `a different result`; «¿Y uno de…?» es `What about one of…?`; «lo de dueños» es `all that talk about owners`; «de serie» es `by default`; «sale gratis» es `it's free`.
  Ojo con las frases que dicen lo contrario a la primera: «Las tildes no» detrás de «mayúsculas y minúsculas cuentan igual» no es `Accents don't`, sino `Accents do make a difference`; `The last one isn't included`, detrás de una lista, parece hablar del último de la lista.
- Calcos que se repitieron en el libro de Rattle: una respuesta empieza por su verbo (`You have to prove that…`), no por `That…`; «¿Y en X?» es `What about in X?`; «uno a uno», de un cambio, es `one-to-one` (`one by one` es de uno en uno);
  «por su cuenta» es `of its own` si es de quién es, y `on its own` si es sin ayuda; «la mitad que toca» no es `the right half` (se entiende la de la derecha); «deshacer las llamadas», en un pánico, es `unwind the stack`, no `undo`; «recorta» un número es `truncates`;
  «1,5 veces más rápido» se mira en la fuente (`1.5 times as fast as` no es `1.5 times faster than`); «no sirve para nada» es `completely useless`, no `no use at all`; «Si es mayor», sin nombre, repite de quién habla (`If the middle element is greater`).
- El plural de una palabra del código lleva la s fuera: two `int`s, two `struct`s; si es una llamada o una sentencia, se dice: two `printf` calls, two `return` statements.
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
| campeón provisional · retador | reigning champion · challenger |
| en su sitio (modificar una lista) · copia superficial / profunda | in place · shallow / deep copy |
| clase madre / hija · sobrescribir | parent / child class · override |
| se corrigen al momento · aprobado (de un examen) | graded on the spot · passing score |
| casos límite, fronteras | edge cases, boundaries |
| curso · sesión · tarea · hito · entrega | course · session · assignment · milestone · what you hand in |
| Objetivo · En el libro · En clase · Comprobación · Material | Goal · In the book · In class · Check · Materials |
| encargo · rúbrica · ampliaciones · exposición | brief · rubric · extensions · presentation |
| Suspenso · Aprobado · Suficiente · Bien · Notable · Sobresaliente | Fail · Pass · Sufficient · Fair · Good · Excellent |
| Lectura operativa · Qué revela la memoria · Lectura dinámica · Chequeo de bolsillo | How to use it · What the memory shows · How it scales · Quick check |
| puesto · variante · cajas y flechas (Mirar y ver) | station · version · boxes and arrows |
| Volumen · Bloque · Hacia el PCAP · a fondo | Volume · Block · Toward the PCAP · in depth |
| Ejecutar y ver · Pista · Memoria · Pantalla | Run and watch · Hint · Memory · Screen |
| ficha (de tipos, que se tacha) · ficha (de un alumno) | tile · card |
| unión · unión etiquetada · etiqueta (de una unión) | union · tagged union · tag |
| estrechar un tipo · deducir un tipo · borrar los tipos | narrow · infer · erase |
| hueco (de un genérico) · tipos que se calculan | blank · types that are computed |
| frontera (por donde entran datos) · control en la frontera | boundary · check |
| tarea y microtarea · bucle de eventos · promesa cumplida / rechazada | task and microtask · event loop · fulfilled / rejected promise |
| estado · acción · evento (en una página) | state · action · event |
| guardarropa (de un teatro) | coat check |
| programa estrella (de un capítulo) | key program |
| tubería · etapa · capa (de un gráfico) | pipeline · stage · layer |
| factor · nivel · reciclado · casilla (de una tabla de datos) | factor · level · recycling · cell |
| entorno · entorno padre · promesa (argumento sin evaluar) · función anónima | environment · parent environment · promise · anonymous function |
| condición (error, aviso o mensaje) · manejador · deshacer una llamada | condition · handler · unwind a call |
| función genérica · método · despacho | generic function · method · dispatch |
| recta ajustada · residuo · error típico · valor p · prueba t | fitted line · residual · standard error · p-value · t-test |
| informe · cabecera · código en línea · bloque de código | report · header · inline code · code block |
| paquete · viñeta · novedades (`NEWS`) · cobertura | package · vignette · changelog · coverage |
| deslizador · expresión reactiva · caducado | slider · reactive expression · out of date |
| datos crudos · limpiar los datos | raw data · clean the data |
| guardar (en Git) · preparar · escaparate · la foto | commit (`save` solo si no confunde con el editor) · stage · display case · the photo |
| el nombre que tienes en la mano (`HEAD`) · unir · choque, conflicto | the name you're holding · merge · clash, conflict |
| la rama principal (en GitHub) · flujo · comprobación | default branch · workflow · check |
| encargo · entrega · quitarle la pila (a una alarma) | brief · submission · take out the battery |
| cartel · cierre · clave · se ha escapado una clave | sign · lock · key · a key gets out |
| consulta · instrucción · etapa · ventana de psql (SQL) | query · statement · stage · psql window |
| fila · columna · dato que falta · alumno · grupo (2A) · clase (la que se da) | row · column · missing value · student · class · course, lesson |
| nota · nota media · la media de todos | grade · average · the overall average |
| restricción · clave primaria / foránea · señalar, apuntar a | constraint · primary / foreign key · point to |
| subconsulta · función de ventana · partición · puesto | subquery · window function · partition · place |
| índice · bloqueo · interbloqueo · foto (de los datos) | index · lock · deadlock · snapshot |
| vista · columna calculada · regla con nombre · prueba de datos | view · generated column · named rule · data test |
| el tutor (de un grupo) · junta de evaluación · jefatura de estudios · secretaría | homeroom teacher · grading meeting · academic director · office |
| datos sucios · bien / mal escrito (un correo) · sacar (una fila) | messy data · correctly / badly written · get, give (de una persona, no `comes out`) |
| el punto (`f.(x)`) · trozo · máscara · vista | the dot · slice · mask · view |
| pareja (`a => b`) · copia de un solo piso | pair · a copy only one level deep |
| despacho múltiple · tipo abstracto / concreto · campo · molde | multiple dispatch · abstract / concrete type · field · mold |
| macro · higiene · interpolación | macro · hygiene · interpolation |
| hilo · carrera · cerrojo · núcleo | thread · race condition · lock · core |
| estado escondido · celda (de un cuaderno) | hidden state · cell |
| rejilla · semilla · campana de Gauss · ajustar | grid · seed · bell curve · fit |
| derivar · recorrido en profundidad · brote | differentiate · depth-first search · outbreak |
| Saltar la llamada | Skip the call |
| la pila · el montón · marco · restos (en la memoria) | the stack · the heap · frame · leftovers |
| compilador · enlazador · ensamblador (el código) · cabecera | compiler · linker · assembly · header |
| aviso (del compilador) · código de salida · comportamiento indefinido | warning · exit code · undefined behavior |
| puntero · puntero nulo / colgante · puntero a función · dirección de vuelta | pointer · null / dangling pointer · function pointer · return address |
| reservar (memoria) · liberar · fuga · perdido (un bloque) | allocate · free · memory leak · lost |
| trozo (de `malloc`) · lista de libres · canario · relleno | chunk · free list · canary · padding |
| cubeta · lápida (tabla hash) · desplazamiento (en bytes / de bits) | bucket · tombstone · offset / shift |
| parada · vigilancia (en gdb) · caso borde | breakpoint · watchpoint · edge case |
| acierto, fallo de caché · última caché | cache hit, cache miss · last-level cache |
| máscara · bandera (de bits) · ficha (un `struct`) | mask · flag · card |
| ensayo (al compilar) · función (al ejecutar) · telón · reparto · cartel (C++) | rehearsal · performance · curtain · cast · poster |
| mudanza (de un `vector`) · mover (`std::move`) · quedarse con lo de otro | relocation · move · take (`keep` es conservar lo que ya se tiene) |
| hacerse cargo y devolver (RAII) · dueño · puntero con dueño · prestar | clean up after itself · owner · smart pointer · lend |
| desbobinar la pila · caja (`optional`) · hueco (`{}`) · plantilla de clase | unwind the stack · box · placeholder · class template |
| vigilante (AddressSanitizer…) · carrera de datos · nombre cambiado por el compilador | sanitizer, watchman · data race · mangled name |
| lista de inicialización (de un constructor) · argumento por defecto · sobrecargar | member initializer list · default argument · overload |
| propiedad · dueña (de un dato) · prestar, préstamo · visitas y obreros (Rust) | ownership · owner · lend, borrow · visitors and builders (`building work`, la obra) |
| trastero · tarjeta (la `String` de la pila) · mudanza | storage unit · card · relocation |
| cambiar de dueña · quedarse con (`self`) · dejar de valer | change owners · take · can no longer be used (no `is no use`) |
| inspector, sello, planos (el verificador de préstamos) · fachada (la firma) | inspector, stamp, plans · front |
| licencia, carné (un trait) · norma (de una closure) · hoja (el ensamblador) · en el suelo / en el aire | license · rule · sheet · on the ground / in the air |
| conserje (`RefCell`) · bote · cucharón (`Mutex`) · ventanilla (un canal) | doorkeeper · kitty · ladle · serving window (`hatch` es británico) |
| receta, marcapáginas, timbre, horno (`async`) | recipe, bookmark, bell, oven |
| tiempo de vida · interruptor (`unsafe`) · papel con una dirección (puntero crudo) | lifetime · light switch · slip of paper |
| mostrador / obrador (`pub`) · hucha · albarán (`Cargo.lock`) · frontera, aduana (FFI, PyO3) | counter / back room · piggy bank · packing slip · border, customs |
| encimera (la pila) · cámara (el montón) · táper · comanda · pedido · cuenta (Go) | counter · walk-in fridge · lunch box · ticket · order · bill |
| pasaplatos (un canal) · repisa, hueco (el búfer) · de mano en mano · entregar, recoger | the pass · shelf, slot · hand to hand · hand over, pick up (en los mensajes de Go, *send* y *receive*) |
| fogón (P) · cola · colarse (`runnext`) · expropiación · le toca a… · atasco | burner · queue · cut in line · preemption · next up: … · deadlock |
| candado, cerrar, abrir · carrera de datos · de un solo golpe (`atomic`) · anular (un contexto) · plazo | lock, lock, unlock · data race · in a single step · cancel · timeout |
| lo que se lleva (una closure) · la variable misma · dejar apuntado (`defer`) · pendiente · tapar | takes along · the variable itself · write down · pending · shadow (en el visualizador, `hidden`) |
| vuelta (de un bucle) · pasada (de una medida) · meta · cronómetro · ficha (de una prueba) · cata | pass · run · target · stopwatch · spec card · tasting |
| basura, recolector · se llega a · forma (de un genérico) · oficial, pliego (los que cuentan palabras) | garbage, collector · leads to, reach · shape · typesetter, sheet |
| padre · elemento · coerción · conversión · preparador · número crudo (Sage) | parent · element · coercion · conversion · preparser · raw number |
| Quién hace el cálculo · El preparador de Sage lo reescribe así · Sage real | Who does the calculation · The Sage preparser rewrites it like this · Real Sage |
| ruta base · libro completo · retos (de un proyecto) | core route · whole book · challenges |
| autovalor · autovector · casilla (de una matriz) · la diagonal (como matriz) | eigenvalue · eigenvector · entry (no `box`) · a diagonal matrix |
| método de Gauss · forma escalonada reducida · regla de Ruffini · Rouché–Frobenius | Gaussian elimination · reduced row echelon form · synthetic division · Rouché–Capelli |
| regla de Barrow · primitiva · curvatura (∪, ∩) · parte entera · con radicales | the fundamental theorem of calculus · antiderivative · concavity (concave up, concave down) · greatest integer function · with radicals |
| primos entre sí · anillo euclídeo · casos favorables · árbol generador · camino de k pasos | coprime · Euclidean domain · favorable outcomes · spanning tree · walk of k steps |
| llave pública, privada · cifrar, descifrar · solucionario (de una hoja) · redondas (soluciones) | public, private key · encrypt, decrypt · answer key · clean |
| consola · espacio de trabajo · figura (MATLAB) | Command Window · workspace · figure |
| celda (`{}`) · estructura · casilla lógica, máscara | cell array · structure · logical index, mask |
| clase de valor · clase handle · copia al escribir · la ruta | value class · handle class · copy-on-write · search path |
| barra invertida · expansión implícita · función local / anidada | backslash · implicit expansion · local / nested function |
| filtro de ranura · pasa bajos · frecuencia de muestreo · zumbido | notch filter · low-pass filter · sampling rate · hum |
| ecuación logística (`x = r*x*(1-x)`) · ganancia | logistic map · gain |
| demostrar · demostración, prueba · demostrador · afirmación, enunciado (Lean) | prove · proof · proof assistant · statement |
| meta · panel de metas · táctica · encima de la raya · lo que te falta | goal · goals panel · tactic · above the line · what you're missing |
| testigo · eslabón (de `calc`) · núcleo · tercero excluido · reducción al absurdo | witness · link · kernel · excluded middle · proof by contradiction |
| objetivo (de un paso, si «goal» ya es otra cosa) · escalera de universos · criterio de de Bruijn | aim · staircase of universes · de Bruijn criterion |
| inyectiva · sobreyectiva · acotado · término independiente (de un sistema) · restos chinos | injective · surjective · bounded · right-hand side · the Chinese remainder theorem |
| pizarra · renglón · pendiente · casilla (de la memoria) · abrir una casilla (Haskell) | board · line · pending · box · open a box |
| tren, vagón, enganchar (una lista) · bolsa (`Maybe`, un functor) · plegar · la cuenta (la función de plegar) | train, car, hook on · bag · fold · joining function |
| los platos sin fregar · la cazuela en la encimera (fugas de memoria) · hilo que no se suelta | the unwashed dishes · the pot on the counter · hold on to |
| recado (una acción de `IO`) · resguardo (`return`) · gincana, prueba (`>>=`) | errand, instruction (no `order`: aquí el orden importa) · claim ticket · scavenger hunt, stop |
| a medias (una función) · guarda · ecuación · firma · forma, molde (de un `data`) | partial application · guard · equation · signature · shape, pattern |
| hipótesis · caso pequeño · muñecas rusas · la nota (del saldo) · dejar limpio (un analizador) | hypothesis · small case · nesting dolls · the note · parser |
| `()` se lee «nada» · «por fuera» (forma normal débil) · llegar a ocupar (memoria) | “unit” · from the outside · end up taking (no `got to take up`) |
| dato · dueño/a · dar (`a^`) · devolver (la memoria) · el último uso (Mojo) | value, piece of data · owner · give away · give back · the last use |
| prestado solo para mirar · prestado, y se puede cambiar · el cartel de la puerta | borrowed, just to look at · borrowed, and it can be changed · the sign on the door |
| carril · tanda · resto · máscara · la tostadora y su palanca (SIMD) | lane · batch · remainder · mask · the toaster and its lever |
| trozo · portero · pizarra, libreta · carrera de datos · de brazos cruzados | chunk · bouncer · whiteboard, notebook · data race · twiddling its thumbs |
| encimera, nevera, súper (las cachés) · línea · ficha · tropiezo (al medir) | counter, fridge, supermarket · line · card · hiccup |
| frontera, aduana · resguardo · la rueda y sus tuercas · núcleo (de la GPU) | border, customs · claim ticket · the wheel and its lug nuts · kernel |
| lo que corre · lo que se demuestra · demostrador (AnTT) · cláusula (Rattle) | what runs · what is proved · proof assistant al presentarlo, después the prover · clause |
| préstamo · apellido (`.old`, `.new`) · quien llama · meta abierta | borrow · last name · the caller · open goal |
| medida (de un bucle) · lo que queda (de la lista) · tramo · pasar del límite | measure · what remains · range · be above the limit |
| candado con nivel · interbloqueo · quedarse sin turno (un hilo) · justificante | lock with a level · deadlock · be starved · receipt |
| frontal · base de confianza · modelo de amenazas · programa de desarrollo / optimizado | front end · trusted base · threat model · development / optimized build |
| escalera, peldaño (las garantías) · sin red · chuleta | ladder, rung · with no safety net · cheat sheet |

Los términos propios de cada lenguaje, como los llama su documentación oficial en inglés. Los que hagan falta se añaden a esta tabla.

## Los programas

- Se traducen los nombres, los textos y los comentarios (`notas` → `grades`, `suma` → `total`), con las convenciones de cada lenguaje. Nunca un nombre que tape una función del lenguaje (`sum`, `list`, `max`).
  Ni uno que ya exista donde se ejecuta: en JavaScript y TypeScript, `name`, `print`, `status`, `length`, `event`, `screen` son del navegador y un archivo suelto no compila (`nombre` → `firstName`).
  Se ve compilando cada bloque tal cual, sin añadirle nada.
  En Julia, lo que exporta `Base` (`step`, `read`, `run`, `pairs`, `names`, `Pair`). Y ninguno que choque con una palabra del libro: con `pass` = vuelta, los aprobados son `num_passed`, no `passes`.
- **Ningún resultado se escribe a mano.** Con los programas en inglés se vuelve a ejecutar el grabador del libro, y las cifras del texto se comprueban contra lo que sale.
- Si aquí no se puede ejecutar un lenguaje (GPU, MATLAB…), se traduce solo lo que no cambia la salida y se apunta en `PLAN.md` qué ha quedado sin volver a ejecutar.
- Si las versiones de aquí son más nuevas que las del original y los mensajes cambian, manda lo que sale: se ajusta el texto y se apunta en `diferencias.txt` con qué versión se ha grabado.
- Los nombres de persona de los ejemplos se quedan. Los archivos de ejemplo se traducen con sus columnas.
  Si los datos nacieron en inglés (los pingüinos de R), se usan sus nombres originales, y se comprueba contra la fuente que los valores son los mismos.
- Si el libro enseña identificadores que salen del contenido (los commits de Git, un hash), en inglés son otros. No se copian: se vuelve a grabar y se
  toman de `en/datos/` y de las salidas de `en/comprobaciones/`. `compara.py` no los cuenta como cifras. Los archivos grabados se llaman igual en los dos idiomas.
- En YAML, `Yes` y `No` sin comillas son verdadero y falso: se escriben `"Yes"` y `"No"`.
- Si todos los programas comparten nombres (las tablas de SQL), no se traducen a mano: una tabla, `en/nombres.txt`, con un nombre y una sola traducción, y `en/codigo.py`,
  que la aplica a los programas, los datos, los proyectos y las comprobaciones y vuelve a alinear las columnas. `en/comprobaciones/bloques.py` mira que cada bloque del capítulo
  sea el que da esa tabla, también los sangrados dentro de una lista. Modelo: `sql-acinstitut`.
- La tabla de nombres puede llevar ámbitos (`[23] borra⟹clear`): si un capítulo dice «el programa del capítulo 22», los dos tienen que usar el mismo nombre. Modelo: `c-acinstitut`.
- Un apóstrofo en un texto traducido (`can't`) cierra las comillas de un `printf '…'` en las órdenes de una comprobación: `codigo.py` de `cpp-acinstitut` lo escribe
  `'\''`. Después de grabar se comparan las salidas de `en/checks/` con las del original: un error de la terminal también se graba. Ese mismo `codigo.py` vuelve a alinear los
  parámetros que siguen en otra línea y los comentarios en columna.
- Las direcciones de la pila dependen de la longitud de la ruta y del nombre del programa: se graba en una carpeta cuya ruta mida lo mismo (`/tmp/mirar-y-ver-en/program.c`), y salen las mismas.
- Una regla con ámbito de capítulo (`[10] c⟹q`) también entra en las órdenes de la terminal y en las listas del capítulo: en Rust cambió `c.c` por `q.q` y un «(c)» por «(q)».
  `salidas.py` de `rust-acinstitut` compara las salidas de las comprobaciones en los dos idiomas, y `rebloques.py` vuelve a poner en los capítulos los bloques que da la tabla cuando se cambia un nombre.
  El `grep` de una comprobación busca un texto del programa: si el texto se traduce, el `grep` también, o la comprobación sale vacía sin quejarse.
- Los nombres de un `use a::{b, c};` van en orden alfabético: `codigo.py` de `rust-acinstitut` los vuelve a ordenar.
- En Go, las columnas las pone `gofmt`: `codigo.py` de `go-acinstitut` pasa por él cada programa traducido, y también los trozos sueltos (`fragmento()`). El ejecutable lleva dentro la ruta del programa:
  se graba en `/tmp/look-and-see-go`, y Go tiene que estar en la carpeta en la que lo instala GitHub. Así las trazas inglesas solo cambian en los textos.
- El grabador puede llevar dentro nombres del libro (en Rust, `ha_pasado`): se cambian en `CAMBIOS`, en `construye.py`, o el visualizador enseña de más.
- Hay restos de memoria y canarios que cambian en cada ejecución, también en español: se comprueba que solo cambia eso. Lo que este contenedor no puede repetir se toma de lo
  grabado en español, con una función que dice qué y por qué (`del_original()` en el `construye.py` de C).
- Los nombres de los botones de un visualizador pueden estar en el capítulo **y** en `en/datos/`: si se corrige uno, el otro también.
- Lo que depende de la longitud de un texto (páginas, tamaños, costes) no cambia si el nombre inglés mide lo mismo: 'Alumno 2468' → 'Pupil #2468'.
- El orden alfabético cambia al traducir (Física, Matemáticas → Math, Physics): el texto cuenta el orden que sale. `comprobaciones/datos.py` dice dónde pasa.
- «Cada vez que el libro cambia, GitHub lo ejecuta todo» solo es verdad del español: en inglés se dice así.
- En Sage, los nombres en inglés chocan con los de Sage (`cube`, `sign`, `text`, `seed`): `comprobaciones/nombres.py` de `sage-acinstitut` busca los que taparían algo. El alfabeto inglés no tiene Ñ:
  si un programa pone números a las letras (el RSA), cambian todos los códigos desde la N y hay que volver a cifrar los mensajes y buscar palabras que sirvan.
  `comprobaciones/afirmaciones.py` ejecuta las frases «`X` prints `Y`» y el código de los ejercicios; se ejecuta en una carpeta temporal, porque un ejercicio guarda un archivo.
  Después de las comprobaciones, mirar con `git status` que no hayan dejado nada fuera de `en/`.
- **Si el lenguaje no se puede ejecutar aquí, pero sus programas están grabados (MATLAB)**, no se escribe ningún resultado: se deduce de la grabación. Modelo: `matlab-acinstitut`.
  1. El programa inglés tiene que ser el mismo que el español pieza a pieza: solo cambian nombres, textos y comentarios. Lo comprueba `matlab.py` en cada construcción.
  2. `graba.py` cambia esos nombres y textos en la grabación española y vuelve a alinear las columnas como lo hace el lenguaje. Antes, con las mismas reglas, tiene que redibujar la grabación
     española entera sin una diferencia; si no, se para. Los pocos textos que el programa calcula (al juntar o dar la vuelta) van en `en/textos/programas.txt`.
  3. `comprobaciones/octave.py` ejecuta los programas en los dos idiomas con un pariente libre (GNU Octave) y los compara paso a paso. Dice también cuántos valores del libro confirma y cuáles no puede.
  4. Las figuras con palabras: `figuras.py` cambia solo el rótulo, sin tocar curvas ni ejes, y guarda la huella de la figura española: si esa cambia, avisa. Un rótulo inglés tiene que caber en el hueco.
  5. Si los textos de ejemplo miden lo mismo en los dos idiomas (sol y luna → sun & moon), los tamaños que enseña el libro no cambian.
  6. Al lector se le dice en «Cómo leer este libro», y a Tony, en `PLAN.md` y al terminar: el inglés no se ha ejecutado en el lenguaje de verdad.
- **Lean sin Mathlib.** Mathlib vive en otro repositorio y aquí no se puede bajar, así que `graba.py` de `lean-acinstitut` hace lo mismo que el de MATLAB: el programa inglés es el español pieza a pieza, con un cambio de nombres uno a uno,
  y al deshacer el cambio tiene que salir la grabación española entera. `comprobaciones/lean.py` pasa los programas por Lean de verdad (el de releases.lean-lang.org) con el trazador del libro y un `Mini.lean` que solo define ℕ, ℤ y `Even`:
  los que no usan Mathlib salen idénticos a la traza, y los demás se paran en el mismo sitio en los dos idiomas. Los bloques de Coq, con `coqc` (se instala con apt). Los nombres nuevos se buscan antes en la lista de nombres de Mathlib.
- **Rattle y AnTT.** AnTT se compila desde el repositorio oficial, que no es de los de esta tarea: aquí no se baja. Las definiciones inglesas (`en/antt/src`) son las españolas con los nombres de `en/nombres.txt`: `codigo.py` de `rattle-acinstitut` comprueba, definición a definición,
  que el cambio es uno a uno y que al deshacerlo sale el español. Los dos paneles con la salida de AnTT los monta el `trazar.py` del libro con esa grabación. En un ordenador con AnTT: `sh en/check.sh` y `python3 en/construye.py --antt`.
- Una expresión regular que lee comentarios hasta el final de la línea no puede llevar `re.S` con `--.*`: se traga el programa entero y la comprobación pasa sin mirar nada. Se escribe `--[^\n]*`.
- MyST quita los apóstrofos al hacer el identificador de un título (`can't` → `cant`). Si el laboratorio calcula las direcciones de los apartados, su función tiene que hacer lo mismo: `construye.py` de `lean-acinstitut` comprueba que cada una existe.
- En MATLAB hay más de dos mil nombres que no conviene tapar, y algunos son de una toolbox: `who`, `box`, `gap`, `square`, `area`, `lowpass`.
- En Haskell, `nombres.txt` admite un tercer ámbito, la ecuación donde sale un constructor (`[24]{saldo} s⟹b`), porque una misma letra significa cosas distintas en dos funciones. `codigo.py` de `haskell-acinstitut` vuelve a alinear
  los `=`, las guardas, los comentarios y las flechas de las firmas, y las columnas de los mensajes de GHC. Las trazas inglesas solo cambian en los textos y en las líneas que miden una palabra.
- Se graba con el `ghc` de verdad y, si hay demostraciones, con Lean: `LEAN=/opt/lean/bin/lean`. Mientras `construye.py` graba o comprueba no se puede lanzar otra vez: las dos ejecuciones comparten `en/_obra`, y la segunda borra la carpeta de la primera.
  Las frases de las demostraciones (`en/textos/demostraciones.txt`) están copiadas en `en/demos/` y `en/datos/demos/`: si se corrige una, hay que volver a grabar.
- En cuanto los capítulos están revisados, las correcciones se hacen en `en/chapters/`: los borradores de los que salieron ya no se vuelven a volcar.
- **Mojo** se instala con pip en un entorno aparte (`pip install mojo==1.3.0`; para `parallelize`, Python y la GPU, también `max`), y trae el depurador con el que se graban las trazas. Los mensajes de error guardan la ruta del `mojo` que se usó:
  se graba con la misma (`/tmp/mj/v/bin/mojo`, un enlace al de verdad) o `--comprobar` dirá que todo es distinto. Con NumPy y Pillow al lado, `comprobaciones/programas.py` ejecuta los 93 programas en los dos idiomas (siete minutos).
- **Los tiempos no se vuelven a medir** si el libro dice en qué ordenador se tomaron: se copian de `datos/medidas` tal cual, y se dice. Lo que sí se comprueba es que el texto, la tabla y el visualizador digan lo mismo.
- Lo que un libro explica sobre velocidad («el compilador ya lo hacía solo») se mira en el ensamblador (`mojo build --emit asm`) antes de traducirlo: en Mojo era falso. Y lo de la GPU, sin tarjeta, en el código que genera el compilador.
- Si el error está en un programa y el texto dice otra cosa (el dibujo de Mandelbrot salía en blanco y el capítulo dice negro), se corrige con una regla `$…` en `nombres.txt`, con un comentario, para que el programa inglés siga saliendo del español.
- Los guiones que leen los grabadores (en R, `herramientas/guiones/`) son programas del libro: se escriben en inglés en `en/scripts/` y no con una tabla.

## Lo que se adapta en vez de traducir

- Lo que solo funciona en español: el orden con tildes y eñes, la coma decimal, el punto y coma de los CSV. Se busca un ejemplo que enseñe lo mismo a un lector de inglés (que vea la coma decimal como «lo que te llega de Europa»).
- Normas y trámites de España: se dejan, diciendo que son de España. No se inventa la norma de otro país.
- Textos literarios y datos reales (el *Quijote*, estadísticas oficiales): se dejan en su idioma y se explican en una línea.
- Los enlaces entre libros van a `/en/` solo si ese libro ya está publicado en inglés; si no, al español, con «(in Spanish)».
  Al publicar un libro se cambian también, en todos los que ya están en inglés, los enlaces que van a él, y se vuelven a publicar: el 1·I·2027 había 244 que seguían yendo al español. Hay dos formas de escribirlos:
  en Git, TypeScript y Mojo, la ruta de la tarjeta empieza por `/en/chapters/…`; en C++, Rust, Go y Haskell empieza por `/chapters/…` y quien dice si el libro está en inglés es `en/datos/coleccion.json` (`web` acabada en `/en` y el nombre sin «(in Spanish)»).
  Se buscan con `grep -rn 'capitulos/' en/chapters en/datos`, sin fiarse del orden de las claves, y se mira también el texto: «(in Spanish)» y el título del capítulo enlazado. El apartado (`#…`) cambia de nombre en inglés.
- Los signos de España que se quedan (el euro, el IVA) se explican la primera vez en unas palabras.
- Un error del original se corrige en inglés solo si, traducido tal cual, engañaría al lector; se apunta y se le dice a Tony. El español no se toca.
- Cada adaptación se apunta en `en/diferencias.txt`: «archivo | texto | por qué». Con `cifras` en vez de `texto`, `compara.py` deja de mirar las cifras de ese archivo: solo si hace falta.

## Antes de dar un libro por traducido

1. `python3 en/compara.py --completo` sin errores: mismos títulos, párrafos, código, visualizadores, tablas, listas y cifras. (Los párrafos se cuentan desde el libro de
   Git, donde faltaban dos que nada más había visto.)
   Los millares cuentan igual con espacio (10 000) que con coma (10,000).
2. `traduce.py` sin avisos en todos los visualizadores y herramientas que ve el lector.
   No ve las palabras que el código enseña desde una variable (en C, la etiqueta «aviso» del laboratorio) ni un apóstrofo dentro de una cadena entre comillas simples,
   que rompe el visualizador: por eso el recorrido del laboratorio prueba también programas con errores y avisos.
   Tampoco mira las expresiones regulares: si el código busca una palabra en su propia frase (`/padre/`, `/^Aparece/`, `/ escribe /`) o el nombre del programa (`/programa\.go:/`), hay que cambiarla a mano en la tabla.
   Para leer la narración sin repetir, se saca de `narra.cjs` cada frase una sola vez, con los nombres y los números tapados: en Go, 2500 pasos son 465 frases.
3. Las comprobaciones propias del libro (`comprobaciones/`), pasadas a la edición en inglés, sin fallos.
   Si el laboratorio ejecuta en un servicio de fuera (Compiler Explorer, en C++), se comprueba entero contra un sustituto local que da la misma respuesta
   (`ce.mjs`; en Rust, `playground.mjs`; en Haskell, `ghc.mjs`) y solo unos pocos programas contra el de verdad. `narra.cjs` recorre todos los visualizadores paso a paso sin navegador y avisa si queda español. Modelo: `cpp-acinstitut`.
   La de `matlab-acinstitut` compara además con el visualizador español: los mismos pasos, las mismas casillas pintadas y los mismos números.
4. Todos los bloques de código de los capítulos, ejecutados en los dos idiomas: los mismos números, líneas y errores, salvo en lo adaptado.
   Y relectura completa de cada capítulo junto a su original, frase a frase, por alguien que no lo haya traducido (otro agente, solo de lectura):
   sentido, tono y que nada suene traducido (lo que más sale: la coma que hace de verbo, «y si…?» sin «what if», «es» + infinitivo sin «means», `it` sin nombre cerca, `that of`, `brings` por «trae»). Las correcciones buenas se aplican y las que valen para todos los libros se apuntan aquí.
   Unos cinco capítulos por revisor, y que ejecute lo que el texto afirma: en R, así salieron unos cuarenta errores que ya estaban en el original.
   Los revisores escriben sus correcciones en un archivo que un guion pueda aplicar («capítulo ¦ texto de ahora ⟹ texto nuevo», cada uno una sola vez en el archivo), y un séptimo lector, que no haya
   escrito ninguna, lee las frases nuevas en su sitio: en Go encontró 27 cosas más, varias metidas por las propias correcciones. En Haskell, 34. En Mojo, 33. En Rattle, 20, leyendo el libro entero y no solo las frases nuevas.
   En el encargo se les dice que trabajen solo con los repositorios de la tarea: en Rattle, dos clonaron por su cuenta el oficial, y no hay que apoyarse en eso. La documentación se consulta en la web.
   Un término de la guía se decide antes de traducir el primer capítulo: en Haskell los seis revisores pidieron lo mismo («a string» y no «a text», «viewer» y no «visualizer», «What about X?» y no «And X?», «pass» y no «turn»). Lo que está mal en el original va a `en/erratas-original.md`.
5. La web construida, servida en `/en` y recorrida en Chromium (y en WebKit y Firefox, si están instalados en la sesión), a 1280 y a 390 píxeles: todas las páginas abren, todos los visualizadores llegan al final, el laboratorio o taller ejecuta un programa, no hay errores ni desborde y no queda español en pantalla.
6. El libro en español se sigue construyendo igual que antes.
   Se construyen `main` y `en` en la misma carpeta y se comparan. Hay dos cosas que cambian siempre y no importan: las huellas de los nombres de `_public/`, que dependen de la fecha
   del archivo, y las claves internas de los `.json`. Todo lo demás tiene que ser idéntico.

## Guardar y publicar

- Todo va a la rama `en` de cada repositorio, con un commit por capítulo o dos, para poder retomarlo si se corta. **Nunca a `main`**: cada push a `main` publica la web.
- La rama se ve en GitHub, porque los repositorios son públicos, pero no cambia la web.
- Solo se publica un libro si Tony lo dice para ese libro. Entonces: traer lo último de `main` a `en`, volver a pasar las comprobaciones, unir `en` en `main`, esperar a la publicación y recorrer la web.
- El workflow no llama a `compara.py` ni a `construye.py`, sino a `en/publica.py` (se copia tal cual a cada libro). También corrige el lápiz «editar esta página», que MyST apunta a `en/_obra/`, una carpeta que no está en el repositorio. Un inglés atrasado nunca para el español: si un capítulo no cuadra, deja un aviso en la ejecución de GitHub; si el inglés no se construye, deja otro y publica el de la última versión que sí. Antes de publicar un libro no puede haber ningún aviso.
- Antes de publicar, mirar también la web en español de ese libro: que la cabecera no desborde entre 320 y 1440 px (los nombres largos no caben) y que
  `sitemap.xml` y `robots.txt` no lleven `http://pre.render` (paso «Mapa del sitio» del workflow). Se corrige solo si Tony lo dice. Modelo: `typescript-acinstitut`.
  Y dos cosas más, que salieron en Julia. El tema de MyST escribe `<html lang="en">` en todas las páginas: en las del español va `lang="es"` (paso «Decir que las
  páginas están en español» del workflow, antes de la edición en inglés). Desde el 31·XII·2026 ese paso y el del mapa están en `main` de los 16 libros: al montar
  el inglés se conservan, y a la comprobación del mapa se le añaden `en/sitemap.xml` y `en/robots.txt`. Y si un `subtitle` lleva dos
  puntos sin comillas, MyST avisa («Invalid YAML frontmatter»), no se para, y el capítulo pierde el título: mirar los avisos de la construcción del español.
- Cuando Tony pide corregir el original antes de publicar: se corrige en la rama `en`, se cambia el lado español de `en/textos` si la frase es de un
  visualizador, y se borran de `en/diferencias.txt` las notas de erratas que ya no son diferencias. Un agente que no lo haya escrito comprueba cada frase nueva.
  Si cambia el grabador, se vuelve a grabar en una copia y solo se guardan las trazas que cambian por eso.
- Probar también cada enlace a la propia web (descargas, CSV, zip) en la web publicada. `construye.py --web` de R se para si un capítulo enlaza una
  descarga que no está; copiar esa comprobación a los libros con descargas.
- La consola de cada visualizador tiene que decir lo mismo que el lenguaje al ejecutar el programa sin grabador. En R lo comprueba
  `en/comprobaciones/consola.R` (encontró una salida de más en el original) y en Julia `consola.py`; hacer lo mismo en cada libro antes de publicar, también con
  programas de laboratorio que no salen en los capítulos: funciones que acaban imprimiendo, argumentos que faltan, errores atrapados.
  También un bucle sin fin y una recursión sin fin: en C, el laboratorio decía que el programa había terminado, y con la recursión fallaba.
- Si el laboratorio imita el lenguaje en Pyodide, comparar los dos también **dentro de Pyodide** (con node y el paquete de npm), no solo con el Python de
  aquí: es de 32 bits. En SageMath, el orden de los conjuntos y los enteros de más de 4300 cifras solo fallaban en el navegador. Y probar miles de
  expresiones cortas al azar, no solo los programas del libro: así salieron las cuentas en que el mini-Sage daba otro resultado sin avisar.
- Lo que dice la documentación de «quién hace el cálculo» no basta: mirar el código. En Sage, `factor` dice «PARI por defecto» y, hasta 2⁶³, es FLINT.
- Al corregir una frase del original, buscar en el resto del libro quién dice lo mismo: el «Predice», las notas de los visualizadores, las tablas de otros
  capítulos. En C, tres sitios seguían diciendo lo que se acababa de corregir.
- Para ver qué cambia en los visualizadores al tocar su código: recoger todo lo que dicen, paso a paso, en la web publicada y en la nueva, y comparar. En Julia cambiaron
  12 frases en 6.624 pasos, las que se querían.
- En la web real, un visualizador puede tardar más en cargar que en la local: si el recorrido cuenta uno menos en una página, se repite esa página esperando a que estén todos
  antes de dar nada por roto (pasó en Sage, en los dos idiomas).
- No se crean versiones, etiquetas ni DOI.
