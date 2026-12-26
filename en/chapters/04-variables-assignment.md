---
title: Variables and assignment
subtitle: Storing a piece of data and changing it
kernelspec:
  name: python3
  display_name: Python 3
description: "Variables and assignment: storing a piece of data and changing it. Python step by step, with viewers and flowcharts."
---

## Starting point

You are keeping score of a match in a notebook. At the top you write “Home” and “Away”, and below them a 0 on each side. When the home team scores, you cross out their number and write the next one. At the end of the match, whatever is not crossed out is the result.

## The question

The notebook does two things: it **remembers** a piece of data with a name next to it, and it **changes** it when something happens. How does a program do those two things?

## The idea

A **variable** is a name that holds a value. The line that gives it a value is called an **assignment**:

```python
home = 0
```

:::{important} The `=` sign is not an equality
In Python, `=` means **“store”**, and you read it from right to left. First, everything on the right is worked out. Then the result is stored in the name on the left. That is why `home = home + 1` makes perfect sense: take the value `home` had, add 1 to it and store it in `home` again.
:::

## Building it

### 1 · The scoreboard

:::{tip} Predict
Before you press “Step”: what will the final score be? Which number do you cross out on each line?
:::

```{code-cell} python
home = 0
away = 0
home = home + 1
away = away + 1
home = home + 1
print(home, "-", away)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"The scoreboard","etiqueta":"assignment","idea":"Each assignment first works out the right-hand side and then stores the result in the name on the left. The previous value is lost: it gets crossed out.","columnas":["home","away"],"fila_en":"cada_linea"}}
```

Look at the trace table: each row is a snapshot of the variables right after running a line. It is exactly what you were doing in the notebook.

### 2 · Swapping two values

We want `a` and `b` to swap their values. The first attempt almost everyone comes up with is this one:

:::{tip} Predict
What will it print? Think about it before you look.
:::

```{code-cell} python
a = 5
b = 8
a = b
b = a
print(a, b)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"The swap that fails","etiqueta":"assignment · typical error","idea":"As soon as a = b runs, the 5 is lost forever. When we then do b = a, there is no 5 left to copy.","columnas":["a","b"],"fila_en":"cada_linea"}}
```

The solution is the same one you would use to swap the contents of two glasses: a third glass to hold one of them in the meantime.

```{code-cell} python
a = 5
b = 8
temp = a
a = b
b = temp
print(a, b)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"The swap with a helper variable","etiqueta":"assignment · pattern","idea":"temp keeps a copy of the 5 before a loses it. Three assignments, and each value ends up in its place.","columnas":["a","b","temp"],"fila_en":"cada_linea"}}
```

Python also has a shortcut for this, **multiple assignment**: `a, b = b, a`. It first works out the two values on the right and then stores them both at once, so neither gets lost.

```{code-cell} python
a = 5
b = 8
a, b = b, a
print(a, b)
```

## Connections

- Assignment is the first of the three pieces every algorithm is built from. The other two are the **conditional** and the **iteration**, in the next chapters.
- The running total `total = total + grade` in the chapter [Going through lists](08-going-through-lists.md) is this chapter's scoreboard inside a loop.

## What is still missing

We have pictured variables as boxes with a number inside. With numbers that works, but it is not exactly what Python does: a variable is a **label** stuck on a value. You can't tell the difference with numbers, but you can with lists. You will see it when two names share the same list and changing one “changes both”.

## Exam-style questions

Questions like those in the PCEP exam on what you have seen in this chapter. They are marked on the spot, and the ones with code can be watched running step by step. There is a full mock exam at the end of the book.

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcep","capitulo":"04","titulo":"Exam-style questions","etiqueta":"PCEP"}}
```

## Exercises

1. **Trace by hand.** Make the trace table for this program. What does it print?

   ```python
   x = 3
   y = x * 2
   x = y - 1
   y = x + y
   print(x, y)
   ```

2. **What is the value of `n` at the end?**

   ```python
   n = 10
   n = n + 5
   n = n * 2
   n = n - n
   ```

3. **Rotating three values.** With `a = 1`, `b = 2` and `c = 3`, write a program that leaves `a = 2`, `b = 3` and `c = 1` using just one helper variable.

The answers are at the end of the chapter.

## Answers

1. The table goes like this: `x = 3`; `y = 6`; `x = 5`; `y = 11`. It prints **5 11**. Watch out for the last line: it uses the new `x` (5), not the original one (3).
2. **0**. The steps are 10 → 15 → 30 → 0: any number minus itself is 0.
3. One solution:

   ```python
   temp = a
   a = b
   b = c
   c = temp
   ```

   Multiple assignment works too: `a, b, c = b, c, a`.
