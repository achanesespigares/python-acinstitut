---
title: Going through lists
subtitle: Visiting each box, once and in order
kernelspec:
  name: python3
  display_name: Python 3
description: "Going through lists: visiting each box, once and in order. Python step by step, with viewers and flowcharts."
---

## Starting point

You are holding the sheet with the class's grades, and someone asks you for the total. You don't even think about it: you put your finger on the first grade, add it in your head, move your finger down to the next one, add it, and so on to the end. When your finger runs off the column, you are done.

## The question

Your finger does three things without you noticing: it **starts** at the first grade, **moves on** to the next one and **knows when to stop** because there are none left. How do you tell a computer all that?

## The idea

A Python list is a row of boxes numbered **from 0**. Going through it means visiting each box once, in order. There are two ways to do it:

- **By item**: the loop hands you the contents of each box. You don't know which position you are at, and you don't need to.
- **By position**: the loop hands you the box numbers (0, 1, 2…) and you look things up in the list with `grades[i]`.

:::{important} The finger is a variable
The finger that moves down the sheet is a variable that changes on each pass of the loop: `grade` if you go by item, `i` if you go by position. In the viewers you will see it as a pointer over the boxes.
:::

## Building it

### 1 · Going through and adding up

:::{tip} Predict
Before you run it: how many passes will the loop make? What will `total` be at the end of the third one?
:::

```{code-cell} python
grades = [7, 4, 9, 6, 8]
total = 0
for grade in grades:
    total = total + grade
print("Total:", total)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Going through a list and adding up","etiqueta":"for · item by item","idea":"The loop doesn't use positions: on each pass, Python hands the variable grade the next item in the list.","lista":"grades","cabecera":3,"puntero":"grade","foco":"vuelta","columnas":["grade","total"],"fila_en":"fin_iteracion"}}
```

`total` is a **running total**: it starts at 0, and on each pass the value in `grade` is added to it. Look at the trace table: the column `total` is the sum so far, up to that box.

### 2 · Going by position

:::{tip} Predict
On the third pass, what is `i`? And `grades[i]`?
:::

```{code-cell} python
grades = [7, 4, 9, 6, 8]
total = 0
for i in range(len(grades)):
    total = total + grades[i]
print("Average:", total / len(grades))
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Going by position","etiqueta":"for · with an index","idea":"Here the loop goes through positions: i is 0, 1, 2… and grades[i] looks up the box at that position.","lista":"grades","cabecera":3,"puntero":"i","foco":"i","columnas":["i","grades[i]","total"],"fila_en":"fin_iteracion","soltar":5}}
```

`range(len(grades))` produces the numbers 0, 1, 2, 3 and 4: exactly the positions of a list with 5 boxes. The last one is 4, not 5. That is because positions start at 0.

### 3 · The reigning champion

:::{tip} Predict
On which passes will `largest` change? Mark them before you press “Step”.
:::

```{code-cell} python
grades = [7, 4, 9, 6, 8]
largest = grades[0]
for i in range(1, len(grades)):
    if grades[i] > largest:
        largest = grades[i]
print("Maximum:", largest)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"The reigning champion","etiqueta":"for + if · the maximum","idea":"largest holds the reigning champion. Each new box challenges it: if it is larger, it takes its place.","lista":"grades","cabecera":3,"puntero":"i","foco":"i","columnas":["i","grades[i]","largest"],"fila_en":"fin_iteracion","soltar":6}}
```

The loop starts at position 1 because box 0 is already the initial champion. Inside the loop there is an `if`: the viewer shows you the condition with the values in it, for example `4 > 7 → False`.

### 4 · Searching for a value

:::{tip} Predict
How many times will the `while` condition be checked before it finds the 6?
:::

```{code-cell} python
grades = [7, 4, 9, 6, 8]
wanted = 6
i = 0
while i < len(grades) and grades[i] != wanted:
    i = i + 1
if i < len(grades):
    print("It is at position", i)
else:
    print("It is not there")
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Searching for a value","etiqueta":"while · linear search","idea":"The while doesn't know how many passes it will make: it repeats as long as there are boxes left and the current one is not the one we want.","lista":"grades","cabecera":4,"puntero":"i","foco":"i","columnas":["i","grades[i]"],"fila_en":"comprobacion"}}
```

Here the loop is a `while`, because we don't know in advance how many boxes we will have to look at. As soon as it finds the 6, it stops searching.

## Connections

- The **sum** leads to the average, and the average to statistics: you will write your own `average` function in [Testing and debugging](20-testing-and-debugging.md).
- The **reigning champion** is the seed of sorting algorithms: sorting is finding the maximum over and over again.
- The **running total**, the **counter** and the **reigning champion** are the three patterns you will recognize in almost every program that goes through data.

## What is still missing

To find the 6 we looked at the boxes one by one. If the list were **sorted**, would we have to look at them all? Think about how you look up a word in the dictionary. That question opens the door to binary search.

## Exam-style questions

Questions like the ones on the PCEP exam, about what you have seen in this chapter. They are graded on the spot, and you can watch the ones with code run step by step. There is a full mock exam at the end of the book.

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcep","capitulo":"08","titulo":"Exam-style questions","etiqueta":"PCEP"}}
```

## Exercises

1. **Trace by hand.** Make the trace table for this program with `grades = [7, 4, 9, 6, 3]`. What does it print?

   ```python
   passed = 0
   for grade in grades:
       if grade >= 5:
           passed = passed + 1
   print(passed)
   ```

2. **What does it print?** With the same list:

   ```python
   for i in range(len(grades)):
       if grades[i] < 5:
           print(i)
   ```

3. **Searching for what is not there.** In the search program, change `wanted = 6` to `wanted = 5`. What does it print? Why is there no error when it gets to `i = 5`, if the list has no box 5?

The answers are at the end of the chapter.

## Answers

1. The table has 5 rows, one per pass: `grade` is 7, 4, 9, 6, 3 and `passed` is 1, 1, 2, 3, 3. It prints **3**. `passed` is a **counter**: it adds 1 every time the condition holds.
2. It prints **1** and **4**: the positions of the grades below 5 (the 4 and the 3). Careful: it prints positions, not grades.
3. It prints **It is not there**. When `i` reaches 5, the first part of the `and`, `i < len(grades)`, is already `False`, and Python doesn't evaluate the second: it never tries to read `grades[5]`. If you wrote the two conditions the other way around, the program would give an `IndexError`. Order matters.
