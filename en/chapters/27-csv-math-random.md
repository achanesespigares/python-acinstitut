---
title: CSV, math and random
subtitle: Tables in files, rounding and chance
kernelspec:
  name: python3
  display_name: Python 3
description: "CSV, math and random: tables in files, rounding and chance. Python step by step, with viewers and flowcharts."
---

## Starting point

When you export the grades from a spreadsheet to use them in another program, you almost always choose the same format: **CSV**. It is a table written as text, and any program understands it. Knowing how to read it and write it from Python opens the door to working with real data.

## The question

How do you store a table in a text file and how do you get it back? And while we are at it: how do you always round up, or pick something at random from a list?

## The idea

A **CSV** file (*comma-separated values*) stores one row per line and separates the columns with commas. The first row is usually the **header**, with the name of each column:

```text
name,grade
Ana,7
Biel,9
```

The `csv` module knows how to read and write this format, including the difficult cases, such as a piece of data with a comma inside it (`"García, Ana"`), which goes in quotes.

First, just enough about files. You open a file with `open(name, mode)`:

| Mode | What for |
|---|---|
| `"r"` | reading (the default mode); if the file doesn't exist, `FileNotFoundError` |
| `"w"` | writing; if the file exists, it **empties it** |
| `"a"` | adding at the end, without deleting what was there |

And you open it using `with`, which closes it by itself when the block ends, whatever happens. All of this, with the disk in plain view, is studied in depth in [Files and streams](17-files.md).

## Building it

### 1 · A text file in two minutes

```{code-cell} python
with open("diary.txt", "w", encoding="utf-8") as f:
    f.write("Monday: algebra\n")
with open("diary.txt", "a", encoding="utf-8") as f:
    f.write("Tuesday: functions\n")
with open("diary.txt", encoding="utf-8") as f:
    for line in f:
        print(line.strip())
try:
    open("missing.txt")
except FileNotFoundError as e:
    print("Error:", e)
```

The most common errors when opening: `FileNotFoundError` (the file doesn't exist, or the path is misspelled), `PermissionError` (you don't have permission) and `IsADirectoryError` (the name is a folder's).

### 2 · Writing and reading a CSV

:::{tip} Predict
When you read it, what does each row turn into? What type is the grade `'7'`?
:::

```{code-cell} python
import csv
with open("grades.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["name", "grade"])
    w.writerow(["Ana", 7])
    w.writerow(["Biel", 9])
with open("grades.csv", newline="") as f:
    rows = list(csv.reader(f))
print(rows)
total = 0
for row in rows[1:]:
    total += int(row[1])
print(total)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"A table in a file","etiqueta":"csv.writer · csv.reader","idea":"writerow turns each list into a line separated by commas; look at the file on the disk when it is closed. reader does the opposite: each line becomes a list again, but everything arrives as text, and the grade has to be converted with int.","columnas":["total"],"fila_en":"cada_linea"}}
```

Three details:

- You open it with **`newline=""`**, as the documentation of the `csv` module asks: that way the module itself controls the line endings. By default it ends each row with `\r\n`, the Windows line ending: on the disk you will see it as `␍↵`.
- Each row you read is a **list of strings**: the `7` arrives as `'7'`.
- `rows[1:]` skips the header.

If the separator is a different one, you say so with `delimiter`. You will need it for files that come from much of Europe: there the comma marks the decimals (`7,5`), so spreadsheets separate the columns with `;`. To read one, `csv.reader(f, delimiter=";")`.

### 3 · The `math` module: four ways to round

```{code-cell} python
import math
for x in [2.5, -2.5, 2.7]:
    print(x, math.ceil(x), math.floor(x), math.trunc(x), round(x))
print(math.sqrt(16), math.pi, math.factorial(5), math.hypot(3, 4))
```

| Function | What it does | `2.7` | `-2.5` |
|---|---|---|---|
| `math.ceil(x)` | rounds **up** (to the integer greater than or equal to it) | `3` | `-2` |
| `math.floor(x)` | rounds **down** (to the integer less than or equal to it) | `2` | `-3` |
| `math.trunc(x)` | **removes** the decimals | `2` | `-2` |
| `round(x)` | rounds to the nearest integer | `3` | `-2` |

:::{warning} Trap · negatives and `round`
With negatives, “down” means toward the smaller number: `floor(-2.5)` is `-3`, while `trunc(-2.5)` is `-2`. And `round` rounds ties (`.5`) to the nearest **even** number: `round(2.5)` gives `2` and `round(3.5)` gives `4`.
:::

### 4 · The `random` module: chance you can repeat

```{code-cell} python
import random
random.seed(42)
print(random.random())                 # a decimal in [0, 1)
print(random.randint(1, 6))            # a whole number between 1 and 6, both included
students = ["Ana", "Biel", "Carla", "Dani", "Eva"]
print(random.choice(students))         # one at random
print(random.sample(students, 3))      # three different ones at random
random.shuffle(students)               # shuffles the list in place
print(students)
```

| Function | What it gives |
|---|---|
| `random()` | a `float` between 0 (included) and 1 (not included) |
| `randint(a, b)` | a whole number between `a` and `b`, **both included** |
| `randrange(a, b)` | a whole number between `a` and `b`, not including `b`, like `range` |
| `choice(sequence)` | one item at random |
| `sample(sequence, k)` | `k` different items, without repeating |
| `shuffle(some_list)` | shuffles the list in place (returns `None`) |
| `seed(n)` | sets the starting point: same seed, same results |

The seed makes chance **reproducible** (in [Modules](12-modules.md) you will see why): if you run the cell twice, you get the same thing. Take out the line `random.seed(42)` and each time you will get something different.

## Connections

- A CSV is a text file with a rule for the columns; each row is a list, as in [Lists in depth](22-lists-in-depth.md).
- `int(row[1])` is the same conversion as with `input()`: everything that comes from outside arrives as text.
- `random.sample` is good for picking students at random without repeating, and `shuffle` for making groups.

## What is still missing

This completes the PCEP syllabus. What comes next is the PCAP, and it starts with a question of organization: when a program grows, how do you spread it over several files and reuse what is already done? That is what modules and packages are for.

## Exam-style questions

Questions like the ones on the PCEP exam, about what you have seen in this chapter. They are graded on the spot, and you can watch the ones with code run step by step. There is a full mock exam at the end of the book.

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcep","capitulo":"27","titulo":"Exam-style questions","etiqueta":"PCEP"}}
```

## Exercises

1. **Average grade.** Write a program that reads `grades.csv` (the one from section 2) and works out the average of the column `grade`.
2. **Adding a row.** Add the row `Carla,8` at the end of `grades.csv` without deleting the previous ones.
3. **What does it print?** `print(math.ceil(4.01), math.floor(-0.5), math.trunc(9.99), round(0.5))`
4. **Teams.** With `random`, split `["Ana", "Biel", "Carla", "Dani"]` into two teams of two, at random.
5. **A loaded die?** Simulate 1000 rolls of a die with `randint` and use a dictionary to count how many times each number comes up.

The answers are at the end of the chapter.

## Answers

1. One solution:

   ```python
   import csv
   with open("grades.csv", newline="") as f:
       rows = list(csv.reader(f))[1:]
   grades = [int(row[1]) for row in rows]
   print(sum(grades) / len(grades))
   ```

2. With mode `"a"`:

   ```python
   with open("grades.csv", "a", newline="") as f:
       csv.writer(f).writerow(["Carla", 8])
   ```

3. It prints **5 -1 9 0**. `round(0.5)` gives `0` because ties are rounded to the even number.
4. One solution:

   ```python
   import random
   group = ["Ana", "Biel", "Carla", "Dani"]
   random.shuffle(group)
   print(group[:2], group[2:])
   ```

5. One solution:

   ```python
   import random
   count = {}
   for _ in range(1000):
       t = random.randint(1, 6)
       count[t] = count.get(t, 0) + 1
   print(count)
   ```
