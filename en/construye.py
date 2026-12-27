"""construye.py · monta el libro en inglés en en/_obra y, con --web, lo construye con MyST en /en.

    python3 en/construye.py            capítulos, visualizadores, trazas y preguntas (sin web)
    python3 en/construye.py --web      además, la web en en/_obra/_build/html, lista para copiar a /en
    python3 en/construye.py --pdf      además, compila las diapositivas (en/slides) y la guía (en/downloads). Hacen falta
                                       «pip install typst», el paquete ac-institut 0.5.0 en pdf/paquetes y las letras en
                                       pdf/fuentes (o en otra carpeta: TIPO=/ruta, con paquetes/ y todas las letras en
                                       fuentes/: Montserrat, Neo Euler, Liberation Sans e IBM Plex Mono)
"""
import os, shutil, subprocess, sys
from pathlib import Path

EN = Path(__file__).resolve().parent
RAIZ, OBRA = EN.parent, EN / "_obra"
CODIGO = ["widgets/traza.mjs", "widgets/diagrama.js", "herramientas/trazar.py", "herramientas/laboratorio.py",
          "herramientas/diagrama.py", "herramientas/preguntas.py", "herramientas/cobertura.py",
          "mirar-y-ver/fuente/plantilla.html", "mirar-y-ver/fuente/tracer.py", "herramientas/sesiones.py", "pdf/md2typ.py",
          "pdf/comun.typ", "pdf/guia-es.typ", "diapositivas/comun-diapos.typ"]
SITIO = {"pdf/guia-es.typ": "pdf/guia-en.typ", "diapositivas/comun-diapos.typ": "slides/comun-diapos.typ"}    # cambian de nombre


def corre(*a, **k):
    subprocess.run(a, check=True, **k)


shutil.rmtree(OBRA, ignore_errors=True)
OBRA.mkdir()
for d in ("chapters", "preguntas"):
    shutil.copytree(EN / d, OBRA / d)
for f in ("index.md", "myst.yml"):
    shutil.copy(EN / f, OBRA / f)
shutil.copytree(RAIZ / "estilo", OBRA / "estilo")
with open(OBRA / "estilo" / "ac-institut.css", "a", encoding="utf-8") as css:
    css.write((EN / "estilo-en.css").read_text(encoding="utf-8"))
corre(sys.executable, EN / "traduce.py", *[x for f in CODIGO for x in (RAIZ / f, EN / "textos" / (Path(f).name + ".txt"), OBRA / SITIO.get(f, f))])
for f in ("mirar-y-ver/fuente/construir.py",):       # el constructor de «Mirar y ver» no tiene textos para el lector
    shutil.copy(RAIZ / f, OBRA / f)
shutil.copy(EN / "mirar-y-ver" / "presets.py", OBRA / "mirar-y-ver" / "fuente")
corre(sys.executable, OBRA / "herramientas" / "trazar.py", *sorted((OBRA / "chapters").glob("*.md")))
corre(sys.executable, OBRA / "herramientas" / "preguntas.py")
corre(sys.executable, OBRA / "herramientas" / "sesiones.py")             # cuadernos de Colab, diapositivas y la línea «Materials.»
for f in ("course-module-1.md", "course-module-2.md"):
    shutil.copy(OBRA / "chapters" / f, EN / "chapters")
shutil.copytree(OBRA / "notebooks", EN / "notebooks", dirs_exist_ok=True)                 # Colab los abre desde el repositorio
corre(sys.executable, OBRA / "herramientas" / "cobertura.py")            # la página del temario se genera, no se traduce a mano
shutil.copy(OBRA / "chapters" / "coverage.md", EN / "chapters")
corre(sys.executable, OBRA / "mirar-y-ver" / "fuente" / "construir.py", OBRA / "mirar-y-ver" / "index.html")
if "--pdf" in sys.argv:
    import typst
    TIPO = Path(os.environ.get("TIPO", RAIZ / "pdf"))
    opciones = dict(root=str(OBRA), package_path=str(TIPO / "paquetes"), font_paths=[str(TIPO / "fuentes")],
                    ignore_system_fonts="TIPO" in os.environ)
    for d in ("slides", "downloads"):
        (EN / d).mkdir(exist_ok=True)
    for f in sorted((OBRA / "slides" / "sources").glob("*.typ")):
        typst.compile(str(f), output=str(EN / "slides" / f"{f.stem}.pdf"), sys_inputs={"piel": "ac-institut"}, **opciones)
    corre(sys.executable, OBRA / "pdf" / "md2typ.py")
    shutil.copytree(RAIZ / "pdf" / "marcas", OBRA / "pdf" / "marcas", dirs_exist_ok=True)
    typst.compile(str(OBRA / "pdf" / "guia-en.typ"), output=str(EN / "downloads" / "the-course-in-30-sessions.pdf"), **opciones)
shutil.copytree(EN / "downloads", OBRA / "downloads", dirs_exist_ok=True)
if "--web" in sys.argv:
    corre(RAIZ / "node_modules" / ".bin" / "myst", "build", "--html", cwd=OBRA, env={**os.environ, "BASE_URL": "/en"})
    html = OBRA / "_build" / "html"
    shutil.copytree(OBRA / "datos", html / "datos")
    for f in ("herramientas/trazar.py", "herramientas/laboratorio.py", "herramientas/diagrama.py", "widgets/diagrama.js"):
        shutil.copy(OBRA / f, html / "datos")
    shutil.copytree(EN / "slides", html / "slides")
    (html / "mirar-y-ver").mkdir()
    shutil.copy(OBRA / "mirar-y-ver" / "index.html", html / "mirar-y-ver")
