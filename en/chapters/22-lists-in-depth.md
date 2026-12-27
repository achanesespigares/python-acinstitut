---
title: Lists in depth
subtitle: Copying, inserting, removing and storing whole tables
kernelspec:
  name: python3
  display_name: Python 3
description: "Lists in depth: copying, inserting, removing and storing whole tables. Python step by step, with viewers and flowcharts."
---

## Starting point

If you lend a friend the key to your house, they don't have another house: they have another way into the same one. If they move the furniture around, you will find it moved. That is exactly what happens with lists, and it is one of the most common surprises when you start out.

## The question

What happens when you write `b = a` with a list? How do you make a real copy? How do you put an item in the middle or take one out? And how do you store a table with rows and columns?

## The idea

A list stores values in order, each one at a position. You can count **from the beginning** (0, 1, 2…) or **from the end** (-1 is the last one, -2 the second to last…):

```text
          'a'   'b'   'c'   'd'   'e'
from 0:    0     1     2     3     4
from -1:  -5    -4    -3    -2    -1
```

And most important of all: a variable doesn't contain the list, it **points** to it. `b = a` copies nothing; it sticks a second label on the same list.

## Building it

### 1 · Negative indexes and slices

Slices work as they do in strings: `some_list[start:end:step]`, with the `end` not included.

```{code-cell} python
letters = ["a", "b", "c", "d", "e"]
print(letters[-1], letters[-2])
print(letters[1:4], letters[:2], letters[3:])
print(letters[::2], letters[::-1])
print(letters[-3:])
```

### 2 · Alias or copy

:::{tip} Predict
At the end, how many items does `a` have? Does `c[0] = 99` affect it?
:::

```{code-cell} python
a = [1, 2, 3]
b = a
c = a[:]
b.append(4)
c[0] = 99
print(a, b, c)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Two labels, one list","etiqueta":"alias · copy with [:]","idea":"b = a doesn't copy: a and b are the same list. That is why, when b.append(4) runs, a changes too. On the other hand, a[:] makes a new list: c is independent, and changing it doesn't touch a.","columnas":["a","b","c"],"fila_en":"cada_linea"}}
```

Three ways to copy a list: `a[:]`, `list(a)` and `a.copy()`. To check whether two variables are the same list, use `is`: `a is b` gives `True`, `a is c` gives `False`.

:::{warning} A copy with `[:]` is shallow
If the list contains other lists, `[:]` copies the outer list, but the inner ones are still shared. To copy everything, all the way down, there is `copy.deepcopy`.
:::

### 3 · Inserting, searching and removing

:::{tip} Predict
Who is first in line after each statement? What is stored in `served`?
:::

```{code-cell} python
queue = ["Ana", "Biel", "Carla"]
queue.insert(1, "Dani")
queue.append("Eva")
del queue[0]
served = queue.pop(0)
print(queue, served, "Eva" in queue)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"The lunch line","etiqueta":"insert · append · del · pop","idea":"insert puts an item in the middle and moves the rest to the right; del and pop take one out and move the rest to the left. The difference: pop also returns what it takes out.","lista":"queue","foco":"ninguno","columnas":["queue","served"],"fila_en":"cada_linea"}}
```

| Operation | What it does | Returns |
|---|---|---|
| `some_list.append(x)` | adds `x` at the end | `None` |
| `some_list.insert(i, x)` | puts `x` at position `i` | `None` |
| `some_list.index(x)` | finds the position of the first `x` (error if it is not there) | the position |
| `some_list.count(x)` | counts how many `x` there are | a number |
| `some_list.remove(x)` | removes the first `x` (error if it is not there) | `None` |
| `some_list.pop(i)` | removes the one at position `i` (without `i`, the last one) | the item removed |
| `del some_list[i]` | removes the one at position `i`; slices too: `del some_list[1:3]` | (it is a statement) |
| `x in some_list`, `x not in some_list` | is it there or not? | `True` or `False` |
| `len(some_list)` | how many items it has | a number |

### 4 · Sorting: `sort` or `sorted`

```{code-cell} python
grades = [7, 4, 9, 5]
in_order = sorted(grades)        # makes a new list; grades doesn't change
print(grades, in_order)
grades.sort(reverse=True)        # sorts grades in place
print(grades)
result = grades.sort()
print(result)                    # sort doesn't return the list: it returns None
```

:::{warning} Trap · `some_list = some_list.sort()`
`sort()` changes the list and returns `None`. If you write `grades = grades.sort()`, you end up with `grades = None` and you have lost the list. Use just `grades.sort()`, or `grades = sorted(grades)`.
:::

`reverse()` turns a list around in place; `some_list[::-1]` makes a new one, backwards.

### 5 · Tables: lists of lists

A table with rows and columns is a list whose items are lists: each one, a row. To get to a box you use **two indexes**: first the row, then the column.

:::{tip} Predict
Which boxes does the program go through, and in what order? What will the averages be?
:::

```{code-cell} python
grades = [[7, 5, 9], [6, 8, 4]]
averages = []
for i in range(len(grades)):
    total = 0
    for j in range(len(grades[i])):
        total = total + grades[i][j]
    averages.append(total / len(grades[i]))
print(averages)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Each student's average","etiqueta":"list of lists · two indexes","idea":"Each row is a student, and each column is an exam. The outer loop chooses the row with i; the inner one goes through its columns with j. grades[i][j] is the box in row i and column j.","matriz":"grades","fila":"i","col":"j","columnas":["i","j","total","averages"],"fila_en":"cada_linea"}}
```

You change a box just as in an ordinary list, with its two indexes. And if you nest more levels, you get “cubes”: `cube[layer][row][column]`.

```{code-cell} python
grades = [[7, 5, 9], [6, 8, 4]]
grades[1][2] = 10
print(grades, len(grades), len(grades[0]))

board = [[0] * 3 for _ in range(3)]         # 3 × 3 zeros, independent rows
board[1][1] = "X"
print(board)

cube = [[[0] * 2 for _ in range(2)] for _ in range(2)]
cube[1][0][1] = 5
print(cube)
```

:::{warning} Trap · `[[0] * 3] * 3`
It looks like a 3 × 3 board, but they are **three labels on the same row**: when you change a box, it changes in all three rows. That is why the rows are made with a comprehension, as above, so that each one is a different list.
:::

## Connections

- The idea of labels will come up again with objects, in [Classes and objects](14-classes.md): variables are never boxes, always labels.
- `sorted` and `sort` also accept a sorting criterion, `key`, which you will see in [Functions as values](16-functions-as-values.md).
- List slices work just like those in [Strings](10-strings.md); the difference is that a list can be modified.

## What is still missing

A list can be changed at any moment, and sometimes that is dangerous. Is there a list that can't be touched? And a collection that allows no repeats? Those are tuples and sets.

## Exam-style questions

Questions like the ones on the PCEP exam, about what you have seen in this chapter. They are graded on the spot, and you can watch the ones with code run step by step. There is a full mock exam at the end of the book.

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcep","capitulo":"22","titulo":"Exam-style questions","etiqueta":"PCEP"}}
```

## Exercises

1. **Negative indexes.** With `days = ["Mon", "Tue", "Wed", "Thu", "Fri"]`, write the expressions that give: the last one, the last two and the list backwards.
2. **What does it print?**

   ```python
   x = [1, 2]
   y = x
   y = y + [3]
   print(x, y)
   ```

3. **Removing them all.** Write a program that removes every `0` from `data = [3, 0, 5, 0, 0, 2]` using `remove` and `in`.
4. **The table's total.** Add up all the boxes in `grades = [[7, 5, 9], [6, 8, 4]]` with two nested loops.
5. **The diagonal.** For the table `m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]`, write a comprehension that gives its diagonal, `[1, 5, 9]`.

The answers are at the end of the chapter.

## Answers

1. `days[-1]` gives `'Fri'`; `days[-2:]` gives `['Thu', 'Fri']`; `days[::-1]` gives the list backwards.
2. It prints **[1, 2] [1, 2, 3]**. `y + [3]` **makes a new list** and sticks the label `y` on it; `x` still points to the old one. With `y.append(3)`, `x` would have changed.
3. One solution:

   ```python
   data = [3, 0, 5, 0, 0, 2]
   while 0 in data:
       data.remove(0)
   print(data)
   ```

   It prints `[3, 5, 2]`. `data = [d for d in data if d != 0]` works too.
4. One solution:

   ```python
   total = 0
   for row in grades:
       for grade in row:
           total = total + grade
   print(total)
   ```

   It prints `39`.
5. `[m[i][i] for i in range(len(m))]`.
