---
title: Conditionals
subtitle: Doing one thing or another depending on what happens
kernelspec:
  name: python3
  display_name: Python 3
description: "Conditionals: doing one thing or another depending on what happens. Python step by step, with viewers and flowcharts."
---

## Starting point

In the morning you look out the window: if it's raining, you take your umbrella; if not, you leave it at home. You don't think twice about it. You have made a decision with a yes-or-no question.

## The question

So far, our programs have run all their lines, one after another. How do we get a program to **decide** which lines to run depending on the data?

## The idea

A **condition** is a question whose answer is `True` or `False`. `if` runs a block only when its condition is true:

```python
if raining:
    take_umbrella()
else:
    leave_umbrella()
```

:::{important} The rules of `if`
- The block that depends on the `if` is **indented** (4 spaces). Indentation is not decoration: it shows which lines are inside.
- With `elif` and `else`, the conditions are checked **in order, from top to bottom**, and **only the first true branch** runs. The others are not even looked at.
:::

## Building it

### 1 · Pass or fail?

:::{tip} Predict
Which branch will run with `grade = 6.5`? Which line does the program skip?
:::

```{code-cell} python
grade = 6.5
if grade >= 5:
    result = "pass"
else:
    result = "fail"
print(result)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Pass or fail?","etiqueta":"if · else","idea":"The condition is evaluated with the values at that moment: 6.5 >= 5 is True. The program goes into the first branch and jumps over the else.","columnas":["grade","result"],"fila_en":"cada_linea"}}
```

Look at the **Line** column in the trace table: line 5 never appears. The program did not run it.

### 2 · The mark: several branches

:::{tip} Predict
With `grade = 8.2`, how many conditions will be checked before it decides?
:::

```{code-cell} python
grade = 8.2
if grade < 5:
    mark = "Fail"
elif grade < 7:
    mark = "Pass"
elif grade < 9:
    mark = "Good"
else:
    mark = "Excellent"
print(mark)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"The mark","etiqueta":"if · elif · else","idea":"The conditions are tried in order. 8.2 < 5 is False, 8.2 < 7 is False, 8.2 < 9 is True: it goes into Good, and the else is never looked at.","columnas":["grade","mark"],"fila_en":"cada_linea"}}
```

Notice that the second condition is just `grade < 7`, without saying `grade >= 5`. There is no need: if the program gets to that `elif`, it already knows that the first condition was false.

### 3 · When the order is wrong

:::{tip} Predict
With `grade = 9.5`, what will this program print? Is it what we would want?
:::

```{code-cell} python
grade = 9.5
mark = "?"
if grade >= 5:
    mark = "Pass"
elif grade >= 9:
    mark = "Excellent"
print(mark)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"When the order is wrong","etiqueta":"elif · typical error","idea":"9.5 >= 5 is True, so it goes into the first branch. The elif for Excellent is never checked: in this order it can't be reached.","columnas":["grade","mark"],"fila_en":"cada_linea"}}
```

:::{warning} Trap · the order of the branches
If a general condition comes before a more specific one, the specific one will never run. Order the branches from the most demanding to the least (or from lowest to highest, as in the previous example).
:::

### 4 · Is it a leap year?

A year is a leap year if it is a multiple of 4, except for multiples of 100, which are not, except in turn for multiples of 400, which are. Put like that, it's hard to follow. Broken down into questions in order, from the most specific to the most general, it becomes an algorithm:

:::{tip} Predict
Was 1900 a leap year? Go through the questions by hand before you run it.
:::

```{code-cell} python
year = 1900
if year % 400 == 0:
    leap = True
elif year % 100 == 0:
    leap = False
elif year % 4 == 0:
    leap = True
else:
    leap = False
print(year, "leap year:", leap)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Is it a leap year?","etiqueta":"elif · breaking it down","idea":"Each question uses the remainder % to find out whether year is a multiple of something. 1900 is not a multiple of 400, but it is a multiple of 100: it is not a leap year, and no more questions are asked.","columnas":["year","leap"],"fila_en":"cada_linea","mostrar_tipos":true}}
```

Change the year in the cell (try 2000, 2024 and 2026) and run it again.

### Compound conditions

You can combine several conditions into one with `and` (both must hold), `or` (one is enough) and `not` (turns it around). The leap-year test fits on one line:

```{code-cell} python
year = 2024
leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
print(leap)
```

### Nested conditions

An `if` can go **inside** another one: the inner question is only asked if the outer one has taken that path.

```{code-cell} python
age = 16
has_permission = True
if age >= 18:
    print("You can come in")
else:
    if has_permission:
        print("You can come in with permission")
    else:
        print("You can't come in")
```

It prints `You can come in with permission`. An `if` inside an `else` is an `elif` in disguise: you could write `elif has_permission:` with one less level of indentation. But sometimes the inner question is a **second** question, not another branch:

```{code-cell} python
grade = 9.5
if grade >= 5:
    print("Pass")
    if grade >= 9:
        print("And with honors")
print("The end")
```

With 9.5 it prints all three lines; with a 7, just `Pass` and `The end`; with a 3, just `The end`. What decides which question is inside which is the **indentation**.

## Connections

- `if` is the second piece of every algorithm. Together with assignment and iteration, it completes the set of three.
- Inside a loop, an `if` becomes a filter or a reigning champion, as you will see in [Going through lists](08-going-through-lists.md).

## What is still missing

What if you had to give a mark to all 30 students in the class? Would you copy the `if` thirty times? That question opens the door to loops.

## Exam-style questions

Questions like the ones on the PCEP exam, about what you have seen in this chapter. They are graded on the spot, and you can watch the ones with code run step by step. There is a full mock exam at the end of the book.

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcep","capitulo":"06","titulo":"Exam-style questions","etiqueta":"PCEP"}}
```

## Exercises

1. **What does it print** with `x = 7`?

   ```python
   if x > 5:
       print("A")
   if x > 6:
       print("B")
   else:
       print("C")
   ```

2. **Even or odd.** Write a program that, given `n`, prints `"even"` or `"odd"`.
3. **Fix the order** in the program “When the order is wrong” so that with `grade = 9.5` it prints `Excellent`.

The answers are at the end of the chapter.

## Answers

1. It prints **A** and **B**. They are two independent `if` statements, not an `if`/`elif`: both are checked. The `else` belongs only to the second `if`, which is true, so `C` is not printed.
2. One solution:

   ```python
   n = 17
   if n % 2 == 0:
       print("even")
   else:
       print("odd")
   ```

3. Just put the more demanding condition first:

   ```python
   if grade >= 9:
       mark = "Excellent"
   elif grade >= 5:
       mark = "Pass"
   ```
