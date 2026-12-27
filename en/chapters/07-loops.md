---
title: while and for loops
subtitle: Repeating without copying
kernelspec:
  name: python3
  display_name: Python 3
description: "while and for loops: repeating without copying. Python step by step, with viewers and flowcharts."
---

## Starting point

Before a launch, someone counts down: five, four, three, two, one… liftoff! Nobody tells them each number separately. They know three things: **where to start**, **when to stop** and **how to get to the next one** (take one away).

## The question

How do we ask a program to repeat something without writing the same line over and over again?

## The idea

A **loop** repeats a block of code. Every loop has three parts, just like the countdown:

1. **Start**: the value you begin with (`n = 5`).
2. **Condition**: the question that decides whether to go around again (`n > 0`).
3. **Progress**: what changes on each pass to get closer to the end (`n = n - 1`).

Python has two loops:

- `while` repeats **as long as** a condition is true. Use it when you don't know how many passes there will be.
- `for` goes through a **known sequence** of values, such as the numbers `range` gives.

## Building it

### 1 · The countdown with `while`

:::{tip} Predict
How many times will the condition `n > 0` be checked? Careful: it is not 5.
:::

```{code-cell} python
n = 5
while n > 0:
    print(n)
    n = n - 1
print("Liftoff!")
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"The countdown","etiqueta":"while · start, condition, progress","idea":"Before each pass, n > 0 is checked. Inside, n goes down by one. When n reaches 0, the condition is False and the loop ends.","cabecera":2,"puntero":"n","columnas":["n"],"fila_en":"comprobacion"}}
```

The condition is checked **6 times**: five times it is `True` (with n = 5, 4, 3, 2, 1) and the sixth time it is `False` (with n = 0). That last check is the one that gets us out of the loop.

:::{warning} Trap · the infinite loop
If you forget the line that makes progress (`n = n - 1`), `n` stays at 5 forever, the condition never becomes false and the program never ends. Whenever you write a `while`, check that something inside the loop moves the condition closer to `False`.
:::

### 2 · Adding from 1 to 5 with `for`

:::{tip} Predict
Which numbers does `range(1, 6)` give? Is 6 one of them?
:::

```{code-cell} python
total = 0
for k in range(1, 6):
    total = total + k
print(total)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Adding from 1 to 5","etiqueta":"for · range","idea":"range(1, 6) gives 1, 2, 3, 4 and 5: it starts at the first number and stops before the second. The for takes care of the start, the condition and the progress by itself.","cabecera":2,"puntero":"k","columnas":["k","total"],"fila_en":"fin_iteracion"}}
```

With `for` you write neither the condition nor the progress: `range` already knows where to start, how to move on and where to stop. That is why, when you know how many passes there will be, `for` is safer: it cannot get stuck in an infinite loop.

| Call | Values it gives |
|---|---|
| `range(5)` | 0, 1, 2, 3, 4 |
| `range(1, 6)` | 1, 2, 3, 4, 5 |
| `range(0, 10, 2)` | 0, 2, 4, 6, 8 |
| `range(5, 0, -1)` | 5, 4, 3, 2, 1 |

### 3 · Doubling until we pass 100

Here we don't know in advance how many passes it will take: that is a job for `while`.

:::{tip} Predict
Before working it out: how many times do you have to double 1 to get past 100? Hint: 2 to what power?
:::

```{code-cell} python
x = 1
steps = 0
while x <= 100:
    x = x * 2
    steps = steps + 1
print(steps, x)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Doubling until we pass 100","etiqueta":"while · unknown number of passes","idea":"We don't know how many passes there will be: it repeats as long as x has not gone past 100. steps is a counter that counts the passes.","cabecera":3,"puntero":"x","columnas":["x","steps"],"fila_en":"comprobacion"}}
```

If you predicted 7, you were right: 2⁶ = 64 is still not past 100, and 2⁷ = 128 is. Predicting before you run lets you check that the program does what you think it does.

## `while` or `for`?

| If… | Use |
|---|---|
| you know how many passes there will be, or you are going through a sequence | `for` |
| you repeat until something happens, without knowing when | `while` |

## Connections

- The counter `steps = steps + 1` and the running total `total = total + k` are the scoreboard from the chapter on variables, repeated inside a loop.
- A loop with an `if` inside is already a complete algorithm: assignment, condition and repetition, all three pieces.

## What is still missing

We have repeated things with numbers we generated ourselves. What if the data already exists, like the grades of a whole class? For that Python has lists, and going through them is the subject of the next chapter: [Going through lists](08-going-through-lists.md).

## Exam-style questions

Questions like the ones on the PCEP exam, about what you have seen in this chapter. They are graded on the spot, and you can watch the ones with code run step by step. There is a full mock exam at the end of the book.

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcep","capitulo":"07","titulo":"Exam-style questions","etiqueta":"PCEP"}}
```

## Exercises

1. **Trace this loop by hand.** What does it print?

   ```python
   i = 1
   while i < 20:
       i = i * 3
   print(i)
   ```

2. **Write with `for`** a program that prints the multiples of 5 from 5 to 50.
3. **The broken loop.** Why does this program never end? Fix it.

   ```python
   n = 10
   while n != 0:
       n = n - 3
   ```

The answers are at the end of the chapter.

## Answers

1. `i` goes 1 → 3 → 9 → 27. With `i = 27`, the condition `27 < 20` is false and the loop ends. It prints **27**.
2. One solution:

   ```python
   for m in range(5, 51, 5):
       print(m)
   ```

   The end is 51 because `range` stops before the second number.
3. `n` goes 10, 7, 4, 1, −2, −5… and is never exactly 0, so `n != 0` is always true. Fix it with a condition that does fail at some point: `while n > 0:`.
