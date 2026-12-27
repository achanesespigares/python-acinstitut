---
title: Modules and packages
subtitle: You don't have to make every tool yourself
kernelspec:
  name: python3
  display_name: Python 3
description: "Modules and packages: you don't have to make every tool yourself. Python step by step, with viewers and flowcharts."
---

## Starting point

When you have to hang a picture, you don't make yourself a hammer: you open the toolbox and take one out. Someone made it well a long time ago, and all you need to know is where it is and how to use it.

## The question

Working out a square root, picking a random number, finding out today's date… Do we have to program everything from scratch? And how do we reuse our own functions in other programs?

## The idea

A **module** is a `.py` file with functions, variables and classes ready to use. Python comes with many of them, the **standard library**: `math`, `random`, `datetime`, `statistics`… To use one, you **import** it:

| Form | Example | How you use it afterwards |
|---|---|---|
| `import module` | `import math` | `math.sqrt(16)` |
| `import module as alias` | `import math as m` | `m.sqrt(16)` |
| `from module import name` | `from math import sqrt, pi` | `sqrt(16)` |
| `from module import *` | `from math import *` | `sqrt(16)`, but not recommended |

:::{important} Why you write `math.sqrt` and not just `sqrt`
The prefix `math.` says which toolbox each tool comes from. That way, a `sqrt` function of your own and the one in `math` can live side by side without stepping on each other: each module is its own **namespace**. With `from math import *` you bring all the names into your program at once, and they can clash with yours without you noticing.
:::

## Building it

### 1 · Using `math`

:::{tip} Predict
What type will `area` be? And `rounded`?
:::

```{code-cell} python
import math
radius = 3
area = math.pi * radius ** 2
rounded = round(area, 2)
side = math.sqrt(area)
print(rounded, round(side, 2))
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Using math","etiqueta":"import · namespace","idea":"math.pi and math.sqrt are a constant and a function from the math module. The viewer doesn't go inside math.sqrt: it is a sealed tool that you use without looking inside.","columnas":["radius","area","rounded","side"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

`side` is the side of the square with the same area as the circle: approximately 5.32. It is the old problem of squaring the circle, solved with a calculator.

### 2 · Random numbers you can repeat

:::{tip} Predict
If you run the cell twice, will you get the same rolls? Why do you think the line `random.seed(7)` is there?
:::

```{code-cell} python
import random
random.seed(7)
rolls = []
for i in range(5):
    rolls.append(random.randint(1, 6))
print(rolls)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Rolling a die five times","etiqueta":"random · seed","idea":"random.randint(1, 6) gives a random whole number between 1 and 6, both included. The seed sets the starting point: with the same seed you always get the same rolls.","lista":"rolls","foco":"ninguno","cabecera":4,"puntero":"i","columnas":["i","rolls"],"fila_en":"fin_iteracion"}}
```

The numbers from `random` are not truly random: they come out of a formula, starting from a **seed**. Setting it with `random.seed(...)` makes the program reproducible, which is very useful for checking it. If you take that line out, each run will give different rolls.

### 3 · Your own module

Any `.py` file is a module. If you save your functions in `geometry.py`:

```python
# geometry.py
import math

def circle_area(r):
    return math.pi * r ** 2

def circle_perimeter(r):
    return 2 * math.pi * r

if __name__ == "__main__":
    print("Testing:", circle_area(1))
```

you can use them from another file in the same folder:

```python
# program.py
import geometry

print(geometry.circle_area(3))
```

:::{important} `if __name__ == "__main__":`
Every module has a variable `__name__`. If you run the file directly, it is `"__main__"`; if another program imports it, it is the name of the module (`"geometry"`). That is why the test code inside that `if` runs when you launch `geometry.py`, but not when you import it.
:::

The first time a module is imported, Python compiles it and saves the result in a `__pycache__` folder, so that it loads faster next time.

### 4 · Packages, and where Python looks

A **package** is a folder of modules. You recognize it by a file called `__init__.py`, which runs when the package is imported:

```text
my_tools/
├── __init__.py
├── geometry.py
└── texts.py
```

You import it with dots: `import my_tools.geometry` or `from my_tools import texts`.

To find a module, Python looks in the folders in the list `sys.path`, in order: first the program's folder, then those of the standard library and of the installed packages. And `dir(module)` lists everything it contains:

```{code-cell} python
import math
import sys
print([name for name in dir(math) if not name.startswith("_")][:10])
print(sys.path[0])
```

Modules that don't come with Python, like `numpy` or `matplotlib`, are installed with **pip**: `pip install numpy`.

When a project uses external packages, it is a good idea to **document its dependencies** so that anyone can reproduce it. The usual way is a `requirements.txt` file with one package per line, sometimes with its version:

```text
numpy==2.1.3
matplotlib>=3.9
```

`pip freeze > requirements.txt` generates it from what you have installed, and `pip install -r requirements.txt` installs everything on the list. `pip list` shows what is installed and `pip show numpy`, the details of one package.

### 5 · When an import goes wrong

**If the module doesn't exist**, or is not in any folder in `sys.path`, Python raises `ModuleNotFoundError`, which is a kind of `ImportError`:

```{code-cell} python
try:
    import numpi
except ModuleNotFoundError as e:
    print(type(e).__name__, "·", e)
print(issubclass(ModuleNotFoundError, ImportError))
```

It prints `ModuleNotFoundError · No module named 'numpi'` and `True`. If the module exists but doesn't contain the name you ask for, as in `from math import root`, the error is a plain `ImportError`.

**If two modules contain the same names**, the last `from … import` wins and **hides** the previous one:

```python
from math import sqrt
from cmath import sqrt      # the sqrt for complex numbers
print(sqrt(-4))             # 2j: it is no longer the one from math
```

With `import math` and `import cmath`, each name has its module in front of it (`math.sqrt`, `cmath.sqrt`) and they don't clash. Aliases help with this too: `from cmath import sqrt as complex_sqrt`.

**Packages can be nested**: a package inside another is a **subpackage**, and each folder has its own `__init__.py`. You import it by chaining names with dots:

```text
shop/
├── __init__.py
└── payments/
    ├── __init__.py
    └── checkout.py      ← defines total(prices)
```

```python
import shop.payments.checkout
from shop.payments.checkout import total
from shop.payments import checkout as c
print(shop.payments.checkout.total([2, 3]), total([1]), c.total([4, 4]))    # 5 1 8
```

With `import shop.payments.checkout` you have to write the whole path every time; with `from … import` the last name is enough. If part of the path doesn't exist, as in `import shop.invoices`, the error is the same `ModuleNotFoundError`.

**A circular import** happens when two modules import each other:

```python
# names.py                           # greetings.py
from greetings import greet          from names import name

def name():                          def greet():
    return "Ana"                         return "Hello, " + name()
```

When you run `names.py`, its first line asks `greetings` for `greet`, so Python starts loading `greetings.py`. But the first line of `greetings.py` asks `names` for `name`, and loading `names` asks `greetings` for `greet` again… but `greetings` is only half loaded and hasn't gotten as far as defining `greet`. The result is an `ImportError` along the lines of `cannot import name 'greet'`. The usual solution is to move what they share into a third module that both depend on.

Finally, the external packages that `pip` installs come from **PyPI** (the *Python Package Index*, pypi.org), Python's public package repository.

## Connections

- A module is the big version of a function: a box with a name that you use without looking inside.
- Names that start with `_` are considered **private** by convention: they are for the module's internal use, although Python doesn't stop you from using them.

## What is still missing

So far, if something went wrong (an `int("hello")`, a division by 0), the program stopped dead with a message in red. Can we foresee those failures and tell the program what to do when they happen? That is what exceptions are for.

## Exam-style questions

Questions like the ones on the PCEP exam, about what you have seen in this chapter. They are graded on the spot, and you can watch the ones with code run step by step. There is a full mock exam at the end of the book.

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcep","capitulo":"12","titulo":"Exam-style questions","etiqueta":"PCEP"}}
```

And these are like the ones on the PCAP exam, which goes deeper:

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcap","capitulo":"12","titulo":"Exam-style questions","etiqueta":"PCAP"}}
```

## Exercises

1. **Three ways.** Write, in three different ways, a program that prints the square root of 2 using `math`.
2. **What happens?** This program gives an error. Why?

   ```python
   import math
   print(sqrt(25))
   ```

3. **Average with `statistics`.** The `statistics` module has a function called `mean`. Use it to work out the average of `[7, 4, 9, 6, 8]`.

The answers are at the end of the chapter.

## Answers

1. `import math` and `math.sqrt(2)`; `import math as m` and `m.sqrt(2)`; `from math import sqrt` and `sqrt(2)`. All three print `1.4142135623730951`.
2. With `import math`, the function is called `math.sqrt`. The bare name `sqrt` doesn't exist in the program: it gives a `NameError`. Fix it with `math.sqrt(25)` or with `from math import sqrt`.
3. One solution:

   ```python
   from statistics import mean
   print(mean([7, 4, 9, 6, 8]))
   ```

   It prints `6.8`.
