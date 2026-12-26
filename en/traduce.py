"""traduce.py · genera la versión en inglés de los visualizadores y las herramientas.

Hay un solo código, el español. Los textos en inglés viven en en/textos/<archivo>.txt, una frase
por línea, «español⟹inglés», con el trozo del código fuente tal cual. Este programa los cambia y
escribe el archivo inglés. Se para si:
  · una línea de la tabla ya no está en el original (alguien ha cambiado la frase en español);
  · queda en el resultado algún texto que parece español (los avisos para quien mantiene el libro,
    que no ve el lector, se dejan en español con una línea «=trozo» en la tabla).
Así, si se retoca un visualizador, el inglés no se queda atrás sin que nadie lo note.

    python3 en/traduce.py ORIGEN TABLA DESTINO [ORIGEN TABLA DESTINO …]
"""
import io
import re
import sys
import tokenize
from pathlib import Path

SEP = "⟹"
RAROS = re.compile(r"[áéíóúñÁÉÍÓÚÑ¿¡«»]|\bnº")
PALABRAS = re.compile(r"\b(el|la|los|las|del|una|unos|que|para|con|por|está|esta|este|sin|más|como|"
                      r"cuando|pulsa|línea|fila|paso|pasos|siguiente|anterior|todavía)\b", re.I)


def tabla(ruta):
    pares, dejados = [], []
    for n, l in enumerate(Path(ruta).read_text(encoding="utf-8").split("\n"), 1):
        if not l or l.startswith("# "):
            continue
        if l.startswith("="):
            dejados.append(l[1:])
            continue
        if l.count(SEP) != 1:
            raise SystemExit(f"{ruta}:{n}: hace falta un «{SEP}» y solo uno")
        pares.append(tuple(l.split(SEP)) + (n,))
    return pares, dejados


def textos_js(s):
    """Los literales de un .js/.mjs, sin los comentarios ni las expresiones regulares."""
    i, n, previo = 0, len(s), ""
    while i < n:
        c = s[i]
        if s.startswith("//", i):
            i = s.find("\n", i) if "\n" in s[i:] else n
        elif s.startswith("/*", i):
            i = s.find("*/", i) + 2
        elif c == "/" and (previo in "=(,:[!&|?{};\n" or not previo):
            j, clase = i + 1, False
            while s[j] != "/" or clase:
                if s[j] == "\\": j += 1
                elif s[j] == "[": clase = True
                elif s[j] == "]": clase = False
                j += 1
            i, previo = j + 1, "/"
        elif c in "\"'`":
            j = i + 1
            while s[j] != c:
                j += 2 if s[j] == "\\" else 1
            yield s.count("\n", 0, i) + 1, s[i + 1:j]
            i, previo = j + 1, c
        else:
            if not c.isspace(): previo = c
            i += 1


def textos_py(s):
    """Los literales de un .py, sin los comentarios ni las cadenas de documentación."""
    anterior = tokenize.NEWLINE
    for t in tokenize.generate_tokens(io.StringIO(s).readline):
        nombre = tokenize.tok_name[t.type]
        if t.type == tokenize.STRING and anterior in (tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT, tokenize.NL, tokenize.ENCODING):
            pass                                                     # docstring
        elif t.type == tokenize.STRING or nombre in ("FSTRING_MIDDLE",):
            yield t.start[0], t.string
        if t.type not in (tokenize.COMMENT, tokenize.NL):
            anterior = t.type


def parece_español(t):
    limpio = re.sub(r"/\*.*?\*/", "", t, flags=re.S)                 # comentarios dentro del CSS
    limpio = re.sub(r"\$\{[^}]*\}|<[^>]*>", " ", limpio)
    if RAROS.search(limpio):
        return True
    return " " in limpio.strip() and "{" not in limpio and len(PALABRAS.findall(limpio)) >= 1 and \
        not re.fullmatch(r"[\w .#>:,()=\"'\[\]-]*", limpio) or len(PALABRAS.findall(limpio)) >= 2 and "{" not in limpio


def traduce(origen, tab, destino):
    s = Path(origen).read_text(encoding="utf-8")
    (pares, dejados), fallos = tabla(tab), []
    marcas = {}
    for es, en, n in sorted(pares, key=lambda p: -len(p[0])):        # de la más larga a la más corta
        if es not in s:
            fallos.append(f"{tab}:{n}: ya no está en {origen}: {es[:90]}")
            continue
        k = f"\x00{len(marcas)}\x01"
        marcas[k] = en
        s = s.replace(es, k)
    s = re.sub(r"\x00\d+\x01", lambda m: marcas[m.group()], s)
    lee = textos_py if str(origen).endswith(".py") else textos_js
    for n, t in lee(s):
        if parece_español(t) and not any(d in t for d in dejados):
            fallos.append(f"{origen} (línea {n} del resultado): sin traducir: {' '.join(t.split())[:140]}")
    if fallos:
        print("\n".join(fallos))
        raise SystemExit(f"{len(fallos)} problema(s) en {origen}")
    Path(destino).parent.mkdir(parents=True, exist_ok=True)
    Path(destino).write_text(s, encoding="utf-8")
    print(f"{destino}: {len(pares)} frases")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or len(a) % 3:
        raise SystemExit(__doc__)
    for i in range(0, len(a), 3):
        traduce(*a[i:i + 3])
