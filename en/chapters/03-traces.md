---
title: Tracing by hand
subtitle: Being the computer for a while
kernelspec:
  name: python3
  display_name: Python 3
description: "Tracing by hand: being the computer for a while. Python step by step, with viewers and flowcharts."
---

## Starting point

A treasure map says: “From the tree, ten steps north. Turn right and count five. If you see a rock, dig; if not, go three more”. You don't have to travel to the island to know where you will end up: you can follow the instructions with your finger on the map.

## The question

Can we know what a program does without running it? And why would we want to, if the computer runs it in an instant?

## The idea

A **trace** is the run of a program done by hand, in a table:

- **one column per variable** (and another for what gets printed);
- **one row for each line that runs**, with the values right after running it.

:::{important} Why it is worth it
Tracing forces you to **predict before you run**. If your trace and the computer don't agree, you have found something: a mistake in the program or a mistake in what you thought it did. Both are valuable. It is the fastest way to understand someone else's program and to find errors in your own.
:::

**The method, step by step:**

1. Draw the table: one column for the line number, one per variable and one for the screen.
2. Run the lines **in the order in which they run**, which is not always top to bottom.
3. Before an assignment, work out the right-hand side with the **current** values; then write the result in the column of the variable on the left.
4. In each row, write only what changes, or repeat the values if you find that clearer.

## Building it

### 1 · The mystery program

:::{tip} Predict
Do the trace on paper before you press “Step”. What does this program do? Hint: look at how `a` and `b` start, and how they end up.
:::

```{code-cell} python
a = 7
b = 3
a = a + b
b = a - b
a = a - b
print(a, b)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"The mystery program","etiqueta":"tracing a sequence","idea":"Three additions and subtractions that seem to lead nowhere. Follow the table row by row: at the end, a and b have swapped their values without any helper variable.","columnas":["a","b"],"fila_en":"cada_linea"}}
```

It is a **swap without a helper variable**: `a` stores the sum, and two subtractions recover the two original values from it. Without the trace, it is not obvious at all.

### 2 · What does this loop compute?

:::{tip} Predict
This one is harder: there is a loop, and the operators `%` (remainder) and `//` (integer division). Remember that `472 % 10` is 2 and `472 // 10` is 47. Do the trace and find out what it computes.
:::

```{code-cell} python
n = 472
total = 0
while n > 0:
    total = total + n % 10
    n = n // 10
print(total)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"What does this loop compute?","etiqueta":"tracing a loop","idea":"n % 10 is the last digit of n, and n // 10 takes that digit off. Each pass adds one digit and removes it, until n is down to 0.","cabecera":3,"puntero":"n","columnas":["n","total"],"fila_en":"comprobacion"}}
```

It computes the **sum of the digits**: 4 + 7 + 2 = 13. The trace table makes it plain to see: the column `n` loses a digit in every row, and `total` collects it.

### 3 · A trace that finds an error

This program should work out the average of 4, 8 and 6, which is 6. But it doesn't give 6.

:::{tip} Predict
Do the trace and find the line that is wrong before you run it.
:::

```{code-cell} python
total = 0
total = total + 4
total = total + 8
average = total / 3
total = total + 6
print(average)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"A trace that finds an error","etiqueta":"trace · debugging","idea":"The average is worked out on line 4, when total is only 12. The 6 is added afterwards, too late: the order of the lines matters.","columnas":["total","average"],"fila_en":"cada_linea"}}
```

It prints `4.0`: the division happens before the last grade is added. All you need is to move line 4 to after the last sum. This kind of error, an error of **order**, is one of the most common, and a trace uncovers it right away.

## Connections

- All the viewers in this book are automatic traces. Use them to **check** the traces you do by hand, not to replace them: turn on prediction mode and place your bet before every step.
- Tracing is the best preparation for “what does this program print?” exam questions, which come up in the PCEP certification.

## What is still missing

We have traced programs with just a few variables. What happens when the program handles a hundred pieces of data? Doing it by hand would take forever. That is why we need structures like lists, and why we need to learn to reason about “any one pass” instead of about all of them.

## Exercises

1. **Trace** this program and say what it prints:

   ```python
   x = 2
   y = x + 3
   x = x * y
   y = y - x
   print(x, y)
   ```

2. **What does it compute?** Do the trace with `n = 5`:

   ```python
   n = 5
   r = 1
   while n > 1:
       r = r * n
       n = n - 1
   print(r)
   ```

3. **Find the error.** This program should print the numbers from 1 to 3, but it doesn't. Do the trace and fix it.

   ```python
   i = 1
   while i <= 3:
       i = i + 1
       print(i)
   ```

The answers are at the end of the chapter.

## Answers

1. `x = 2`; `y = 5`; `x = 10`; `y = -5`. It prints **10 -5**.
2. `r` goes 1 → 5 → 20 → 60 → 120 while `n` goes down from 5 to 1. It prints **120**: the **factorial** of 5 (5 · 4 · 3 · 2 · 1).
3. It prints 2, 3 and 4: the `print` comes after the addition. Fix it by swapping the two lines in the loop: first `print(i)` and then `i = i + 1`.
