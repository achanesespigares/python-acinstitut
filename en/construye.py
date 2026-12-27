"""construye.py · monta el libro en inglés en en/_obra y, con --web, lo construye con MyST en /en.

    python3 en/construye.py            capítulos, visualizadores, trazas y preguntas (sin web)
    python3 en/construye.py --web      además, la web en en/_obra/_build/html, lista para copiar a /en
"""
import os, shutil, subprocess, sys
from pathlib import Path

EN = Path(__file__).resolve().parent
RAIZ, OBRA = EN.parent, EN / "_obra"
CODIGO = ["widgets/traza.mjs", "widgets/diagrama.js", "herramientas/trazar.py", "herramientas/laboratorio.py",
          "herramientas/diagrama.py", "herramientas/preguntas.py", "herramientas/cobertura.py",
          "mirar-y-ver/fuente/plantilla.html", "mirar-y-ver/fuente/tracer.py"]


def corre(*a, **k):
    subprocess.run(a, check=True, **k)


shutil.rmtree(OBRA, ignore_errors=True)
OBRA.mkdir()
for d in ("chapters", "preguntas"):
    shutil.copytree(EN / d, OBRA / d)
for f in ("index.md", "myst.yml"):
    shutil.copy(EN / f, OBRA / f)
shutil.copytree(RAIZ / "estilo", OBRA / "estilo")
corre(sys.executable, EN / "traduce.py", *[x for f in CODIGO for x in (RAIZ / f, EN / "textos" / (Path(f).name + ".txt"), OBRA / f)])
for f in ("mirar-y-ver/fuente/construir.py",):       # el constructor de «Mirar y ver» no tiene textos para el lector
    shutil.copy(RAIZ / f, OBRA / f)
shutil.copy(EN / "mirar-y-ver" / "presets.py", OBRA / "mirar-y-ver" / "fuente")
corre(sys.executable, OBRA / "herramientas" / "trazar.py", *sorted((OBRA / "chapters").glob("*.md")))
corre(sys.executable, OBRA / "herramientas" / "preguntas.py")
corre(sys.executable, OBRA / "herramientas" / "cobertura.py")            # la página del temario se genera, no se traduce a mano
shutil.copy(OBRA / "chapters" / "coverage.md", EN / "chapters")
corre(sys.executable, OBRA / "mirar-y-ver" / "fuente" / "construir.py", OBRA / "mirar-y-ver" / "index.html")
if "--web" in sys.argv:
    corre(RAIZ / "node_modules" / ".bin" / "myst", "build", "--html", cwd=OBRA, env={**os.environ, "BASE_URL": "/en"})
    html = OBRA / "_build" / "html"
    shutil.copytree(OBRA / "datos", html / "datos")
    for f in ("herramientas/trazar.py", "herramientas/laboratorio.py", "herramientas/diagrama.py", "widgets/diagrama.js"):
        shutil.copy(OBRA / f, html / "datos")
    (html / "mirar-y-ver").mkdir()
    shutil.copy(OBRA / "mirar-y-ver" / "index.html", html / "mirar-y-ver")
