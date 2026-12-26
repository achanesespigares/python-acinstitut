---
title: How Python works
subtitle: From the text you write to what the computer does
kernelspec:
  name: python3
  display_name: Python 3
description: "How Python works: from the text you write to what the computer does. Python step by step, with viewers and flowcharts."
---

## Starting point

A recipe written in English is no use to someone who only speaks Japanese. Someone has to translate it: either they translate the whole thing at once and hand it over in print, or they read it out and translate it sentence by sentence while the other person cooks. It is the same with programs.

## The question

A computer's processor only understands very simple instructions, in binary. How does something like `print("hello")` ever get to run? And which rules does what we write have to follow for Python to accept it?

## The idea

There are two ways to translate a program:

| | Compiling | Interpreting |
|---|---|---|
| How | the **whole** program is translated before it runs | it is translated and run **instruction by instruction** |
| Who does it | a **compiler** | an **interpreter** |
| Result | an executable that works without the compiler | you need the interpreter every time |
| Advantage | faster when it runs | more convenient for trying things out and fixing them |
| Examples | C, C++, Rust | Python, JavaScript |

Python is an **interpreted** language, although with a step in between: the official interpreter, CPython, first turns your code into **bytecode** (some simple instructions of Python's own) and then runs it. That is why you can try out a single line and see the result right away.

Like any language, a programming language has three levels:

| Level | What it sets | An error at that level | Example |
|---|---|---|---|
| **Lexical** | which “words” exist: names, numbers, symbols | a character that doesn't belong to the language | `price€ = 3` |
| **Syntax** | how those words are combined | a badly built sentence | `if x > 3 print(x)` (the `:` is missing) |
| **Semantics** | what a well-built sentence means | something well written that makes no sense | `"5" + 3`, or a wrong formula |

Python detects lexical and syntax errors **before it starts**: the program never gets to run. Semantic errors show up while it is running (a `TypeError`) or, worse, never give any warning and can only be noticed in the result.

## Building it

### 1 · Asking for data, converting them and showing them

`input()` shows a message, waits for the user to type and press Enter, and returns what they typed. Always as **text**, even if it is a number.

:::{tip} Predict
The user types `7` and then `3`. What does `a * b` print? Why isn't it 21?
:::

```{code-cell} python
a = input("First number: ")
b = int(input("Second number: "))
print(a * b)
print(int(a) * b)
print(a, b, sep=" and ", end="!\n")
```

:::{note} `input()` in the browser
When you run the cells here, in the browser, `input()` doesn't work: the cell keeps waiting without showing you where to type. The viewer below simulates what is typed. To try it for real, copy the code into Google Colab, Thonny or your own Jupyter.
:::

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Text that looks like a number","etiqueta":"input · int · sep and end","idea":"a stays as text, '7', and b is turned into the number 3. That is why a * b repeats the string three times: '777'. To multiply you have to convert first with int(a).","entradas":["7","3"],"columnas":["a","b"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

`print` has two very useful named parameters:

- `sep` is what goes **between** the values (by default, a space);
- `end` is what goes **at the end** (by default, a line break `"\n"`).

```{code-cell} python
print(1, 2, 3)
print(1, 2, 3, sep="-")
print("no line", end=" ")
print("break")
```

### 2 · Keywords, statements and expressions

**Keywords** are the words of the language itself, and you can't use them as variable names:

```{code-cell} python
import keyword
print(len(keyword.kwlist))
print(keyword.kwlist)
```

- An **expression** is something that is worked out and gives a value: `3 + 4`, `len(name)`, `x > 0`.
- A **statement** is a complete order: `x = 3 + 4`, `if x > 0:`, `import math`.

Python marks blocks with **indentation**: all the lines in a block must start in exactly the same column. The usual choice is 4 spaces. If a line is out of place, you get an `IndentationError`.

Everything after a `#` is a **comment**: Python ignores it. Comments are for explaining the code, and also for “switching off” a line without deleting it.

```{code-cell} python
# This is a comment: it doesn't run
price = 20      # a comment can go at the end of a line
# print("this line is switched off")
print(price)
```

### 3 · Literals: writing values directly

A **literal** is a value written as it is in the code:

| Type | Literals | Notes |
|---|---|---|
| `int` | `17`, `-3`, `1_000_000` | the `_` are only there to help you read |
| `float` | `2.5`, `.5`, `4.`, `1e3`, `1.5e-3` | `1e3` is 1000.0 and `1.5e-3` is 0.0015 |
| `str` | `'hello'`, `"hello"`, `"""several lines"""` | single or double quotes, it's the same |
| `bool` | `True`, `False` | with a capital first letter |

Integers can also be written in binary (`0b1010`), octal (`0o12`) or hexadecimal (`0xA`): all three are 10.

:::{warning} Decimals are not exact
A `float` is stored in binary, and many decimals have no exact representation, just as 1/3 has none in decimal. That is why `0.1 + 0.2` gives `0.30000000000000004` and `0.1 + 0.2 == 0.3` is `False`. To compare decimals, use a tolerance or `round`.
:::

```{code-cell} python
print(0.1 + 0.2, 0.1 + 0.2 == 0.3)
print(round(0.1 + 0.2, 2) == 0.3, abs((0.1 + 0.2) - 0.3) < 1e-9)
```

### 4 · Operators: who goes first

When an expression has several operators, Python follows an order of **precedence**, from highest to lowest:

| Precedence | Operators | Associativity |
|---|---|---|
| 1 | `**` | right to left |
| 2 | `+x`, `-x` (unary: a single operand) | |
| 3 | `*`, `/`, `//`, `%` | left to right |
| 4 | `+`, `-` (binary: two operands) | left to right |
| 5 | `==`, `!=`, `<`, `<=`, `>`, `>=` | |
| 6 | `not` | |
| 7 | `and` | |
| 8 | `or` | |

Parentheses overrule everything. Three cases that come up in exams:

```{code-cell} python
print(2 ** 3 ** 2)      # 2 ** 9 = 512: powers are grouped from the right
print(-2 ** 2)          # -(2 ** 2) = -4: the power goes before the sign
print(10 - 4 - 3)       # (10 - 4) - 3 = 3: subtraction, from the left
print(True or False and False)   # and before or: True
```

In `-2 ** 2`, the `-` is a **unary** operator (it acts on a single value), and it has lower precedence than `**`. In `10 - 4`, the `-` is **binary**.

The **augmented assignment operators** combine an operation and an assignment:

:::{tip} Predict
What is `x` at the end?
:::

```{code-cell} python
x = 5
x += 3
x *= 2
x //= 3
x **= 2
print(x)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Augmented assignment","etiqueta":"+= · *= · //= · **=","idea":"Each augmented operator is an abbreviation: x += 3 is x = x + 3. The old value of x is used to work out the new one: 5, 8, 16, 5 and 25.","columnas":["x"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

### 5 · Valid names and good names

A name (identifier) can have letters, digits and `_`, but it **can't start with a digit** or be a keyword. Python tells capitals apart: `grade` and `Grade` are different variables.

| Name | Valid? | Why |
|---|---|---|
| `final_grade` | yes | |
| `_private` | yes | |
| `grade2` | yes | |
| `2grade` | no | it starts with a digit |
| `final-grade` | no | `-` is subtraction |
| `class` | no | keyword |

As well as valid, names should be **clear**. Python's style guide, **PEP 8**, recommends:

- variables and functions in lowercase with `_`: `average_grade`, `compute_total`;
- constants in capitals: `VAT = 0.21`;
- classes with a capital on each word: `SavingsAccount`;
- a space on each side of the `=` and of the operators: `x = a + b`.

## Connections

- The three types of error will be back at the end of the book, in [Testing and debugging](20-testing-and-debugging.md): Python catches lexical and syntax errors before it starts; semantic ones are caught by your tests.
- `input()` returns text: it is the same trap as in the chapter [Data types](05-data-types.md), now with data coming from the keyboard.

## What is still missing

We now know how each piece is written. Lists are the structure we will use most: how do you copy them, how do you insert and remove items, and how do you store a whole table?

## Exam-style questions

Questions like those in the PCEP exam on what you have seen in this chapter. They are marked on the spot, and the ones with code can be watched running step by step. There is a full mock exam at the end of the book.

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcep","capitulo":"21","titulo":"Exam-style questions","etiqueta":"PCEP"}}
```

## Exercises

1. **Compiled or interpreted?** Explain in your own words why in Python you can run a single line and see the result right away.
2. **Classify the error** (lexical, syntax or semantic): a) `print("hello"`; b) `grade = "8" + 1`; c) `total$ = 5`.
3. **What does it print?** a) `print(3 + 2 * 2 ** 2)`; b) `print(-3 ** 2)`; c) `print(7 // 2 * 2 + 7 % 2)`.
4. **Your age in ten years.** Write a program that asks for the age with `input`, converts it and writes “In 10 years you will be 26” if 16 is typed.
5. **Separators.** With a single `print`, write `2026-11-18` from the variables `y = 2026`, `m = 11`, `d = 18`.

The answers are at the end of the chapter.

## Answers

1. Because Python is interpreted: the interpreter translates and runs each instruction on the spot, without having to translate a complete program first.
2. a) **Syntax**: the closing parenthesis is missing. b) **Semantic**: it is well written, but you can't add text and a number (`TypeError`). c) **Lexical**: `$` can't be part of a name.
3. a) **11**: first `2 ** 2 = 4`, then `2 * 4 = 8` and `3 + 8 = 11`. b) **-9**: it is `-(3 ** 2)`. c) **7**: `7 // 2 = 3`, `3 * 2 = 6`, `7 % 2 = 1` and `6 + 1 = 7`.
4. One solution:

   ```python
   age = int(input("How old are you? "))
   print("In 10 years you will be", age + 10)
   ```

5. `print(y, m, d, sep="-")`.
