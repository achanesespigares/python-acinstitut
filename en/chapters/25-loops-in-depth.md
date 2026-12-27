---
title: Loops in depth
subtitle: Skipping, nesting and stopping in time
kernelspec:
  name: python3
  display_name: Python 3
description: "Loops in depth: skipping, nesting and stopping in time. Python step by step, with viewers and flowcharts."
---

## Starting point

When you grade exams, you skip the blank ones, go on to the next pile when you finish one and stop when you get to the sheet that says “end”. It isn't a rigid walk from beginning to end: it has shortcuts, levels and a signal to stop.

## The question

How do you skip a pass without leaving the loop? How do you repeat something until the user says stop, without knowing how many times it will be? And what happens when you put one loop inside another?

## The idea

| Tool | What it does |
|---|---|
| `break` | leaves the loop at once |
| `continue` | skips **the rest of this pass** and goes on to the next one |
| `pass` | does nothing: it takes the place of a block that is still empty |
| **sentinel** value | a special value that means “that's all” (for example, `-1`) |
| **nested** loops | one loop inside another: the inner one makes all its passes for each pass of the outer one |

## Building it

### 1 · `continue`: skipping a pass

:::{tip} Predict
Which numbers get added? How many times does the line with the sum run?
:::

```{code-cell} python
data = [4, -2, 7, -5, 3]
total = 0
for d in data:
    if d < 0:
        continue
    total += d
print(total)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Adding only the positives","etiqueta":"continue","idea":"With a negative number, continue skips the rest of the pass: the sum doesn't run and the for goes straight on to the next one. Only 4, 7 and 3 are added.","lista":"data","cabecera":3,"puntero":"d","columnas":["d","total"],"fila_en":"fin_iteracion"}}
```

`continue` saves you from putting the whole rest of the loop inside an `if`. Like `break`, you can use it in a `for` and in a `while`.

### 2 · `while` with a sentinel

When you don't know how many pieces of data will come in, you use a `while` that stops on receiving a special value, the **sentinel**. The pattern has three parts: read the first value **before** the loop, check it in the condition, and read the next one **at the end** of each pass.

:::{tip} Predict
`7`, `9` and `-1` are typed. Does the `-1` get added? How many passes does the loop make?
:::

```{code-cell} python
total = 0
value = int(input("Grade (-1 to finish): "))
while value != -1:
    total += value
    value = int(input("Grade (-1 to finish): "))
print("Total:", total)
```

:::{note} `input()` in the browser
When you run the cells here, in the browser, `input()` doesn't work: the cell keeps waiting without showing you where to type. The viewer below simulates what is typed. To try it for real, copy the code into Google Colab, Thonny or your own Jupyter.
:::

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Adding up to the sentinel","etiqueta":"while · sentinel · input","idea":"The first value is read before the loop. On each pass the value is added and the next one is read. When the -1 arrives, the condition is False and the loop ends without adding it.","entradas":["7","9","-1"],"cabecera":3,"columnas":["value","total"],"fila_en":"comprobacion"}}
```

:::{warning} Trap · the infinite loop
If nothing inside the `while` changes the variable in the condition, the condition never becomes false and the program doesn't end. In the example, if you forgot the last line of the loop (reading the next value), the loop would add the 7 forever. In a notebook, you stop it with the stop button; in the terminal, with `Ctrl+C`.
:::

### 3 · The walrus operator `:=`

The operator `:=` (called the walrus because of its shape) assigns a value **inside an expression**. It lets you read and check on the same line:

```{code-cell} python
data = [3, 8, 1]
if (n := len(data)) > 2:
    print("There are", n, "values")

stack = [1, 2, 3]
while (top := stack.pop()) != 1:
    print("taking out", top)
```

With the sentinel, it would be `while (value := int(input("Grade: "))) != -1:`, without repeating the reading. Use it when it saves you a repeated line, not out of habit: sometimes it is harder to read.

### 4 · `range` with a step, backwards too

`range(start, end, step)` generates numbers from `start` up to just before `end`, going up by `step` each time. With a negative step, it counts backwards, and then `end` has to be **less** than `start`.

```{code-cell} python
print(list(range(0, 10, 3)))
print(list(range(10, 0, -2)))
print(list(range(5, 0, -1)))
print(list(range(0, 5, -1)))      # empty: with a negative step, you never get to 5
```

### 5 · Nested loops

In a nested loop, **the inner one makes all its passes for each pass of the outer one**. If the outer one makes 3 passes and the inner one 4, the inner body runs 3 × 4 = 12 times.

```{code-cell} python
for row in range(1, 4):
    for col in range(1, 5):
        print(row * col, end="\t")
    print()
```

The empty `print()` at the end is in the outer loop: it makes the line break after each row. Going through a table box by box, with its viewer, is in [Lists in depth](22-lists-in-depth.md).

:::{important} `break` only leaves one loop
In nested loops, `break` and `continue` act on the **innermost** loop they are in. To leave both at once, the usual solution is to put the loops in a function and use `return`.
:::

### 6 · `pass`: the gap Python insists on

A block can't be empty. While you are writing a program, `pass` lets you leave a gap to fill in later:

```{code-cell} python
for n in range(3):
    pass                  # something will go here later

def compute_grade():
    pass                  # function still to be written

print(compute_grade())
```

## Connections

- `break` and `continue` will be joined by the `else` of loops, in [Comprehensions, for…else and match](15-comprehensions.md): a block that runs only if the loop ends without a `break`.
- The sentinel pattern is the template for any program that reads data until it runs out: from a keyboard, a file or a network.
- Two nested loops go through a table; three, a cube.

## What is still missing

Much of our data comes in as text that has to be cleaned up and presented: names with extra spaces, capitals all over the place, numbers with too many decimals. It is time to look at the formatting tools for strings.

## Exam-style questions

Questions like the ones on the PCEP exam, about what you have seen in this chapter. They are graded on the spot, and you can watch the ones with code run step by step. There is a full mock exam at the end of the book.

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcep","capitulo":"25","titulo":"Exam-style questions","etiqueta":"PCEP"}}
```

## Exercises

1. **What does it print?**

   ```python
   for i in range(5):
       if i == 2:
           continue
       if i == 4:
           break
       print(i, end=" ")
   ```

2. **Counting passes.** How many times is `"*"` printed?

   ```python
   for i in range(3):
       for j in range(i):
           print("*")
   ```

3. **Guess the number.** Write a program that asks for numbers until the user guesses `7`, and says how many attempts they needed.
4. **Backwards.** Write the list `[20, 15, 10, 5, 0]` with `range`.
5. **Times tables.** Write the times tables for 1 to 3, from 1 to 10, with a blank line between one table and the next.

The answers are at the end of the chapter.

## Answers

1. It prints **0 1 3**. With `i == 2`, `continue` skips the `print`; with `i == 4`, `break` leaves before printing.
2. **3 times**: the inner loop makes 0 passes with `i = 0`, 1 with `i = 1` and 2 with `i = 2`.
3. One solution:

   ```python
   attempts = 1
   n = int(input("Guess: "))
   while n != 7:
       attempts += 1
       n = int(input("Guess: "))
   print("Well done! You got it in", attempts, "attempts")
   ```

4. `list(range(20, -1, -5))`. The end has to be `-1` (or any number between `-5` and `-1`) for the `0` to be included.
5. One solution:

   ```python
   for table in range(1, 4):
       for n in range(1, 11):
           print(table, "x", n, "=", table * n)
       print()
   ```
