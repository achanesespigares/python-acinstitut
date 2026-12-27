---
title: Comprehensions, for…else and match
subtitle: Saying a lot in a little, and choosing by shape
kernelspec:
  name: python3
  display_name: Python 3
description: "Comprehensions, for…else and match: saying a lot in a little, and choosing by shape. Python step by step, with viewers and flowcharts."
---

## Starting point

“From this class, I want the names of those who passed, in capitals.” You say it in one sentence. Programmed with a loop, it takes four lines: create the empty list, go through, check, append. Python has a way to write it almost as you say it.

## The question

Can we build a new list from another one in a single line, and still have it read well? And can we choose what to do according to the *shape* of a piece of data, not just its value?

## The idea

A **list comprehension** is a loop that makes a list, squeezed into one line:

```python
new = [expression for item in sequence if condition]
```

It is exactly this loop:

```python
new = []
for item in sequence:
    if condition:
        new.append(expression)
```

It reads almost like plain English: “the expression, for each item in the sequence, if it meets the condition”. The `if` is optional.

## Building it

### 1 · Filtering and transforming at once

:::{tip} Predict
Which words get through the filter? How will they be written?
:::

```{code-cell} python
words = ["sun", "river", "air", "mountain"]
long_words = [w.upper() for w in words if len(w) > 3]
print(long_words)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Filtering and transforming at once","etiqueta":"list comprehension","idea":"The comprehension goes through words one at a time. If the word meets len(w) > 3, it works out w.upper() and adds it to the list it is making. If not, it skips it.","columnas":["long_words"],"fila_en":"cada_linea"}}
```

Look at the **Comprehension** box: at each step it shows what value `w` takes, whether it meets the condition and how the list grows. The variable `w` only exists while the list is being made: when that ends, it disappears.

### 2 · The conditional expression

Sometimes you don't want to filter, but to choose between two values. That is what the **conditional expression** is for, an `if` that fits inside an expression:

```python
value_if_true if condition else value_if_false
```

:::{tip} Predict
How many items will `labels` have? Does any grade get left out?
:::

```{code-cell} python
grades = [4, 7, 5, 9]
labels = ["pass" if g >= 5 else "fail" for g in grades]
print(labels)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Labeling grades","etiqueta":"if … else inside the expression","idea":"There is no filter here: every grade produces an item. The conditional expression chooses which one: 'pass' if g >= 5, 'fail' if not.","columnas":["labels"],"fila_en":"cada_linea"}}
```

:::{warning} Trap · where the `if` goes
- `[x for x in data if x > 0]` → **filters**: the `if` goes at the end and has no `else`.
- `[x if x > 0 else 0 for x in data]` → **chooses**: the `if … else` goes before the `for`, and the `else` is required.

`[x if x > 0 for x in data]` is a syntax error.
:::

### 3 · Dictionary and set comprehensions

With curly braces instead of square brackets you make dictionaries (`key: value`) and sets:

```{code-cell} python
words = ["sun", "river", "air", "mountain"]
lengths = {w: len(w) for w in words}
initials = {w[0] for w in words}
print(lengths)
print(sorted(initials))
```

### 4 · Nested comprehensions

With two `for` parts you go through two nested sequences. You read them **in the same order in which you would write the loops**: the first `for` is the outer one.

```{code-cell} python
cells = [(row, col) for row in range(2) for col in range(3)]
print(cells)
```

The most typical use is **flattening** a list of lists, and you can filter at the same time:

```{code-cell} python
groups = [[7, 4], [9], [3, 8, 6]]
all_grades = [n for g in groups for n in g]
passed = [n for g in groups for n in g if n >= 5]
print(all_grades, passed)
```

It is equivalent to `for g in groups:` and, inside it, `for n in g:`. If you write it the other way around (`for n in g for g in groups`), Python complains because `g` doesn't exist yet.

And a comprehension can have another one inside, to make lists of lists, like a table:

```{code-cell} python
table = [[r * c for c in range(1, 4)] for r in range(1, 4)]
print(table)
```

### 5 · `for … else`: the loop that knows whether it found something

A `for` loop (or a `while`) can have an `else`. It looks odd, but its rule is simple: **the `else` runs if the loop ends on its own, without a `break`**. It is useful for searches: “if I go through everything and find nothing, then…”.

:::{tip} Predict
Will it print “is prime”? On which pass does the loop stop?
:::

```{code-cell} python
n = 15
for d in range(2, n):
    if n % d == 0:
        print(n, "is not prime: it is divisible by", d)
        break
else:
    print(n, "is prime")
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Is it prime?","etiqueta":"for … else · break","idea":"The loop looks for a divisor. When it finds 3, break cuts it off at once, and that is why the else doesn't run. With a prime number, the loop would get to the end without a break and the else would run.","cabecera":2,"puntero":"d","columnas":["d","n % d"],"fila_en":"cada_linea"}}
```

Try changing `n = 15` to `n = 13` in the cell: the loop goes from 2 to 12 without finding a divisor, ends on its own and the `else` runs.

`while` accepts an `else` too, with the same rule: it runs when the condition becomes false, but not if you leave with a `break`.

```{code-cell} python
attempts = 3
while attempts > 0:
    attempts = attempts - 1
else:
    print("No attempts left")
```

### 6 · `match`: choosing by shape

`match` (since Python 3.10) compares a value with a list of **patterns**, from top to bottom, and runs the first one that matches. A pattern can describe the shape of the data and, at the same time, **capture** its parts in variables.

:::{tip} Predict
The point is `(0, 3)`. Which `case` matches? What will `y` be?
:::

```{code-cell} python
point = (0, 3)
match point:
    case (0, 0):
        print("the origin")
    case (0, y):
        print("on the vertical axis, at height", y)
    case (x, 0):
        print("on the horizontal axis, at", x)
    case _:
        print("off the axes")
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Where is the point?","etiqueta":"match · case · capture","idea":"(0, 0) doesn't match because the second number is not 0. (0, y) does: the 0 is the same and y captures the 3. The cases below it are never checked.","columnas":["point","y"],"fila_en":"cada_linea"}}
```

The most useful patterns:

| Pattern | Matches | Example |
|---|---|---|
| a literal | that exact value | `case "quit":` |
| several with `\|` | any of them | `case "q" \| "quit":` |
| a name | any value, and captures it | `case (0, y):` |
| `_` | anything, without capturing it | `case _:` |
| with an `if` guard | the pattern, if the condition also holds | `case (x, y) if x == y:` |

:::{important} `match` is not an `if` in disguise
An `if … elif` evaluates conditions; a `match` compares **the shape** of a single value with patterns, and can take its pieces out along the way. To ask “is it greater than 10?”, an `if` is still better.

`case (0, y):` doesn't compare with a variable `y` that already existed: it **creates** `y` with whatever is in that position. If you want to compare with the value of a variable, use a guard: `case (0, v) if v == limit:`.
:::

## Connections

- A comprehension is the running-total pattern from [Going through lists](08-going-through-lists.md), with a list in place of the total, written on one line. If the line gets hard to read, go back to the loop: clarity comes first.
- The `else` on the `for` saves you the typical flag variable (`found = False`) in searches.
- `match` shines with data that has structure: tuples, lists, dictionaries and objects.

## What is still missing

In `sorted(students, key=…)` you have to pass **a function** as data, to say what to sort by. Can you store a function in a variable or pass it to another function, as if it were a number? Yes, and that opens up a whole world of possibilities.

## Exam-style questions

Questions like the ones on the PCAP exam, about what you have seen in this chapter. They are graded on the spot, and you can watch the ones with code run step by step. There is a full mock exam at the end of the book.

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcap","capitulo":"15","titulo":"Exam-style questions","etiqueta":"PCAP"}}
```

## Exercises

1. **From loop to comprehension.** Rewrite this in one line:

   ```python
   squares = []
   for x in range(1, 6):
       squares.append(x * x)
   ```

2. **Only the even ones.** Starting from `data = [3, 8, 11, 6, 2]`, use a comprehension to create the list of even numbers.
3. **No negatives.** Starting from `temperatures = [3, -2, 5, -7]`, create a list in which every negative is replaced with 0 and the rest stay the same.
4. **What does it print?**

   ```python
   for x in [1, 3, 5]:
       if x % 2 == 0:
           print("there is an even one")
           break
   else:
       print("none of them is even")
   ```

5. **Commands.** With `match`, write a program that, for `command = "n"`, prints “north”; for `"s"`, “south”; for `"quit"` or `"q"`, “goodbye”; and for anything else, “I don't understand”.

The answers are at the end of the chapter.

## Answers

1. `squares = [x * x for x in range(1, 6)]`, which gives `[1, 4, 9, 16, 25]`.
2. `evens = [d for d in data if d % 2 == 0]`, which gives `[8, 6, 2]`.
3. `[t if t >= 0 else 0 for t in temperatures]`, which gives `[3, 0, 5, 0]`. Here we don't filter: we choose, so the `if … else` goes before the `for`.
4. It prints **none of them is even**. The loop goes through the three numbers without finding an even one, ends without a `break` and the `else` runs.
5. One solution:

   ```python
   command = "n"
   match command:
       case "n":
           print("north")
       case "s":
           print("south")
       case "quit" | "q":
           print("goodbye")
       case _:
           print("I don't understand")
   ```
