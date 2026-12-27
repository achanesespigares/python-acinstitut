---
title: Functions
subtitle: Giving a name to a piece of a program
kernelspec:
  name: python3
  display_name: Python 3
description: "Functions: giving a name to a piece of a program. Python step by step, with viewers and flowcharts."
---

## Starting point

Your calculator has a √ key. You press it, give it a number, and it gives you back the square root. You don't know what calculations it does inside, and you don't need to: you know **what you give it** and **what it gives back**. And you can use it as many times as you like.

## The question

When the same calculation comes up several times in a program, do we have to write it out again every time? Can we build our own keys?

## The idea

A **function** is a piece of a program with a name. You define it once and **call** it as many times as you need:

```python
def rectangle_area(base, height):    # parameters: what you give it
    area = base * height
    return area                      # what it gives back
```

:::{important} What happens when you call a function
1. Python creates a new **frame**: a workspace that belongs to that call alone.
2. The **parameters** receive the values used in the call.
3. The body runs. The variables created inside are **local**: they only exist in that frame.
4. With `return`, the function **gives back** a value and its frame disappears.
:::

Notice that a function is a specification with a name: the parameters are the input and the `return` is the output.

## Building it

### 1 · The area of the rectangle

:::{tip} Predict
When line 5 runs, what are `base` and `height`? And on line 6?
:::

```{code-cell} python
def rectangle_area(base, height):
    area = base * height
    return area

a = rectangle_area(3, 4)
b = rectangle_area(2, 5)
print(a + b)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"The area of the rectangle","etiqueta":"def · return · frames","idea":"Each call creates its own frame, with base and height receiving the values of that call. On reaching the return, the frame disappears and the returned value is stored in a (or in b).","columnas":["base","height","area","a","b"],"fila_en":"cada_linea"}}
```

Watch the viewer during the second call: the frame appears again, but now with `base = 2` and `height = 5`. The variable `area` from the first call no longer exists; each call starts from scratch.

### 2 · `print` is not `return`

This is the most common mistake when you start out with functions:

:::{tip} Predict
Which two things will you see on the screen?
:::

```{code-cell} python
def bad_add(a, b):
    print(a + b)

r = bad_add(2, 3)
print(r)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"print is not return","etiqueta":"return · typical error","idea":"bad_add shows the 5 on the screen, but doesn't give it back. A function without return returns None, so r is left with None.","columnas":["a","b","r"],"fila_en":"cada_linea"}}
```

:::{warning} Trap · `print` shows, `return` hands over
`print` shows a value on the screen, but the program doesn't keep it. `return` hands the value over to whoever called the function, who can store it, add it or pass it on to another function. If a function has to work something out, it almost always needs a `return`.
:::

### 3 · Functions that use functions

:::{tip} Predict
How many frames will there be at the same time at the busiest moment?
:::

```{code-cell} python
def square(x):
    return x * x

def hypotenuse(a, b):
    total = square(a) + square(b)
    return total ** 0.5

h = hypotenuse(3, 4)
print(h)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Functions that use functions","etiqueta":"nested calls","idea":"hypotenuse calls square twice. While square is working, the frame of hypotenuse stays there waiting for its result: the frames stack up.","columnas":["x","total","h"],"fila_en":"cada_linea"}}
```

At some moments there are **two frames at once**: the one for `hypotenuse`, which is waiting, and the one for `square`, which is working. That stack of frames is what Python calls the *call stack*.

## Connections

- A function is a **specification** turned into code: the parameters are the input, the `return` is the output.
- `len`, `print`, `range` and `int` are functions Python already came with. Now you know how to build your own.
- Breaking a problem down into small functions is the **decomposition** of computational thinking turned into code.

## What is still missing

What if a function called itself? It sounds like a vicious circle, but if each call works on a smaller case, the stack of frames grows and then unwinds by itself. That is **recursion**, and it is one way to compute, for example, the factorial.

## Exam-style questions

Questions like the ones on the PCEP exam, about what you have seen in this chapter. They are graded on the spot, and you can watch the ones with code run step by step. There is a full mock exam at the end of the book.

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcep","capitulo":"09","titulo":"Exam-style questions","etiqueta":"PCEP"}}
```

## Exercises

1. **Write** a function `celsius_to_fahrenheit(c)` that returns `c * 9 / 5 + 32`. Use it to convert 100 °C.
2. **What does it print?**

   ```python
   def mystery(n):
       n = n + 1
       return n * 2

   x = 5
   y = mystery(x)
   print(x, y)
   ```

3. **Fix** `bad_add` so that `r` is 5.

The answers are at the end of the chapter.

## Answers

1. One solution:

   ```python
   def celsius_to_fahrenheit(c):
       return c * 9 / 5 + 32

   print(celsius_to_fahrenheit(100))
   ```

   It prints `212.0`.
2. It prints **5 12**. Inside the function, `n` is a local variable: changing it doesn't touch the `x` outside, which is still 5. The function returns (5 + 1) · 2 = 12.
3. Just change `print` to `return`:

   ```python
   def add(a, b):
       return a + b
   ```
