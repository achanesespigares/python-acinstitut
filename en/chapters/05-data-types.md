---
title: Data types
subtitle: Not everything that looks like a number is a number
kernelspec:
  name: python3
  display_name: Python 3
description: "Data types: not everything that looks like a number is a number. Python step by step, with viewers and flowcharts."
---

## Starting point

On a calculator, 5 + 3 gives 8. But if you type “5” in a form on a website, then “3”, and the program puts them together, you may well get “53”. The same symbols, two different results.

## The question

How does Python know whether `5` is a quantity you can do arithmetic with or a piece of text? And why does it matter?

## The idea

Every value has a **type**, and the type decides what each operation means. These are the four basic types:

| Type | What it holds | Examples |
|---|---|---|
| `int` | whole numbers | `17`, `-3`, `0` |
| `float` | numbers with decimals | `1.75`, `4.0`, `-0.5` |
| `str` | text (strings) | `"Lucía"`, `"5"`, `""` |
| `bool` | true or false | `True`, `False` |

:::{important} The type decides the operation
`+` adds if both values are numbers, and **joins** them if they are text: `"5" + "3"` gives `"53"`. The quotes are what turn something into text.
:::

## Building it

### 1 · Each value with its type

:::{tip} Predict
What type will `is_adult` be? Look at what is on the right of the `=`.
:::

```{code-cell} python
age = 17
height = 1.75
name = "Lucía"
is_adult = age >= 18
print(name, is_adult)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Each value with its type","etiqueta":"int · float · str · bool","idea":"Every variable has a type, shown on its tag. A comparison like age >= 18 is not a number: it is an answer, True or False.","columnas":["age","height","name","is_adult"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

### 2 · Text that looks like a number

:::{tip} Predict
What will `joined`, `total` and `average` be? Careful with the last one: will it be `4` or `4.0`?
:::

```{code-cell} python
a = "5"
b = "3"
joined = a + b
total = int(a) + int(b)
average = total / 2
print(joined, total, average)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Text that looks like a number","etiqueta":"str → int · conversion","idea":"a and b are text: + joins them. int() turns them into numbers, and then + adds. And the division / always gives a float, even when the result is exact.","columnas":["a","b","joined","total","average"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

:::{warning} Trap · `input()` always returns text
What the user types at an `input()` arrives as a `str`, even if it is a number. If you are going to do arithmetic with it, convert it first: `age = int(input("How old are you? "))`.

The four basic conversions are named after the type they convert to: `int("42")` gives `42`, `float("3.5")` gives `3.5`, `str(7)` gives `"7"` and `bool(0)` gives `False`. With `bool()`, zero and the empty string `""` are `False`, and almost everything else, like `bool("hello")`, is `True`. If the text doesn't look like a number, the conversion fails: `int("hello")` raises a `ValueError`.
:::

### 3 · Hours and minutes: integer division and remainder

:::{tip} Predict
How many hours and minutes are 135 minutes? Work it out in your head before you run it.
:::

```{code-cell} python
minutes = 135
hours = minutes // 60
remainder = minutes % 60
print(hours, "h", remainder, "min")
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Hours and minutes","etiqueta":"// and % · integer division","idea":"// gives the whole quotient of the division and % gives the remainder. Together they split a quantity into large units and what is left over.","columnas":["minutes","hours","remainder"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

| Operator | What it does | Example |
|---|---|---|
| `/` | division, always a `float` | `7 / 2` → `3.5` |
| `//` | whole quotient | `7 // 2` → `3` |
| `%` | remainder | `7 % 2` → `1` |
| `**` | power | `2 ** 3` → `8` |

## Connections

- The remainder `%` is good for much more than hours: a number is even if `n % 2 == 0`. You will use it in the chapter on conditionals to find out whether a year is a leap year.
- `bool` values are the raw material of decisions: every condition in an `if` or a `while` ends up being `True` or `False`.

## What is still missing

`0.1 + 0.2` is not exactly `0.3` in Python: it gives `0.30000000000000004`. Try it in a cell. Why does a computer get such a simple decimal sum wrong? The answer lies in how it stores a `float` in binary.

## Exam-style questions

Questions like the ones on the PCEP exam, about what you have seen in this chapter. They are graded on the spot, and you can watch the ones with code run step by step. There is a full mock exam at the end of the book.

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcep","capitulo":"05","titulo":"Exam-style questions","etiqueta":"PCEP"}}
```

## Exercises

1. **Predict the type and the value** of each expression: `7 / 7`, `7 // 2`, `"7" * 3`, `3 > 2`.
2. **Find the error.** This program fails. Why? How do you fix it?

   ```python
   age = "17"
   age_next_year = age + 1
   ```

3. **Seconds to h:m:s.** Write a program that converts `seconds = 4000` into hours, minutes and seconds using `//` and `%`.

The answers are at the end of the chapter.

## Answers

1. `7 / 7` → `1.0` (`float`: the division `/` always gives a `float`). `7 // 2` → `3` (`int`). `"7" * 3` → `"777"` (`str`: the string is repeated). `3 > 2` → `True` (`bool`).
2. `age` is a string (`"17"`), and Python doesn't know how to add a string and a number: it raises a `TypeError`. Fix it by converting: `age_next_year = int(age) + 1`, which gives `18`.
3. One solution:

   ```python
   seconds = 4000
   hours = seconds // 3600
   minutes = (seconds % 3600) // 60
   secs = seconds % 60
   print(hours, minutes, secs)
   ```

   It prints `1 6 40`: 4000 s is 1 h, 6 min and 40 s.
