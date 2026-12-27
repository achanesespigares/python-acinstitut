---
title: Tuples and sets
subtitle: Collections you can't change and collections with no repeats
kernelspec:
  name: python3
  display_name: Python 3
description: "Tuples and sets: collections you can't change and collections with no repeats. Python step by step, with viewers and flowcharts."
---

## Starting point

A date of birth doesn't change: if it did, it would be someone else's. A shopping list, on the other hand, changes every day. And on the guest list for a party it makes no sense to write anyone down twice. Each type of collection meets one of these needs.

## The question

How do you store a group of values that must never change? And how do you store a collection in which each item appears only once, whatever the order?

## The idea

| | List | Tuple | Set |
|---|---|---|---|
| You write it | `[1, 2, 3]` | `(1, 2, 3)` | `{1, 2, 3}` |
| Does it have order and positions? | yes | yes | **no** |
| Can it be modified? | yes | **no** | yes (adding and removing) |
| Does it allow repeats? | yes | yes | **no** |
| What for | data that changes | fixed data, several values together | membership, removing repeats |

## Building it

### 1 · Tuples: creating them and reading them

```{code-cell} python
empty = ()
one = (5,)               # the comma is what makes the tuple
not_a_tuple = (5)        # this is just the number 5 in parentheses
date = (18, 11, 2026)
point = 3, 7             # the parentheses can be left out
print(type(one).__name__, type(not_a_tuple).__name__, len(date))
print(date[0], date[-1], date[1:])
print(date.count(18), date.index(2026), 2026 in date)
```

:::{warning} Trap · the one-item tuple
`(5)` is the number 5. For a tuple with a single item you need the comma: `(5,)`. It is a classic exam question.
:::

### 2 · Immutable

A tuple can't be changed: you can't modify a position, or add, or remove.

```{code-cell} python
date = (18, 11, 2026)
try:
    date[0] = 19
except TypeError as e:
    print("Error:", e)
date = (19, 11, 2026)    # you can stick the label on a new tuple
print(date)
```

A tuple can contain lists, and those lists can be changed: the tuple only guarantees that its boxes always point to the same objects.

```{code-cell} python
student = ("Ana", [7, 9])
student[1].append(8)      # the list inside does change
print(student, student[1][0])
```

### 3 · Packing and unpacking

Python puts values together into a tuple automatically (it **packs** them) and can spread them across several variables (it **unpacks** them). That way a function can return several values at once.

:::{tip} Predict
`minmax` returns two things. How do they get to `low` and `high`?
:::

```{code-cell} python
def minmax(data):
    return min(data), max(data)

grades = [6, 9, 4, 7]
low, high = minmax(grades)
print(low, high)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Returning two values","etiqueta":"tuple · unpacking","idea":"return min(data), max(data) packs the two values into a tuple, (4, 9). On receiving it, low, high = … unpacks it: the first goes to low and the second to high.","columnas":["low","high"],"fila_en":"cada_linea"}}
```

The same trick lets you swap two variables without a helper, and go through lists of tuples:

```{code-cell} python
a, b = 1, 2
a, b = b, a
print(a, b)
for name, grade in [("Ana", 7), ("Biel", 9)]:
    print(name, "got a", grade)
```

If the number of variables doesn't match the number of values, you get a `ValueError`: `too many values to unpack` if there are too many values, or `not enough values to unpack` if there are too few.

### 4 · Sets: no repeats and no order

A **set** stores each item only once and has no positions: there is no such thing as `some_set[0]`. In return, checking whether something is inside is extremely fast, even if it has millions of items.

:::{tip} Predict
Which names will end up in `repeated`? How many items will `seen` have?
:::

```{code-cell} python
names = ["Ana", "Biel", "Ana", "Carla", "Biel"]
seen = set()
repeated = []
for n in names:
    if n in seen:
        repeated.append(n)
    else:
        seen.add(n)
print(len(seen), repeated)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Who is repeated?","etiqueta":"set · in · add","idea":"seen stores each name the first time it appears. When a name is already in seen, it is a repeat. At the end, seen has 3 different names.","lista":"names","cabecera":4,"puntero":"n","columnas":["n","seen","repeated"],"fila_en":"fin_iteracion"}}
```

:::{important} `{}` is not an empty set
`{}` creates an empty **dictionary**. The empty set is written `set()`. With items in it, you do use curly braces: `{1, 2, 3}`.
:::

| Operation | What it does |
|---|---|
| `s.add(x)` | adds `x` (if it was already there, nothing happens) |
| `s.remove(x)` | removes `x`; error `KeyError` if it is not there |
| `s.discard(x)` | removes `x` if it is there; if not, it does nothing |
| `x in s`, `x not in s` | is it there or not? |
| `set(some_list)` | a set with the items in the list, without repeats |
| `a \| b`, `a & b`, `a - b` | union, intersection and difference |

```{code-cell} python
math_class = {"Ana", "Biel", "Carla"}
physics_class = {"Biel", "Dani"}
print(sorted(math_class | physics_class), sorted(math_class & physics_class), sorted(math_class - physics_class))
print(len(set([3, 1, 3, 2, 1])))
try:
    math_class[0]
except TypeError as e:
    print("Error:", e)
```

We use `sorted` for printing because a set guarantees no order: the same set may be written out in a different order on another computer.

(measuring-with-timeit)=
### 5 · Measuring with `timeit`: how much faster?

We said that searching in a set is extremely fast. How fast? You don't guess that: you measure it. Python comes with the `timeit` module, which runs a piece of code many times and times it.

:::{tip} Predict
A list and a set with the numbers from 0 to 9,999. To find 9,999, how many times longer do you think the list takes?
:::

From the terminal:

```console
$ python -m timeit -s "numbers = list(range(10_000))" "9_999 in numbers"
5000 loops, best of 5: 51.5 usec per loop
$ python -m timeit -s "numbers = set(range(10_000))" "9_999 in numbers"
20000000 loops, best of 5: 16.9 nsec per loop
```

What comes after `-s` is prepared once and is not timed. The rest, the search, is repeated: `timeit` tries 1, 2, 5, 10, 20, 50… loops until all of them together take at least 0.2 seconds, and does that batch 5 times. Of the 5, it keeps the fastest (“best of 5”) and divides it by the number of loops. Searching in the list took 51.5 microseconds (millionths of a second); in the set, 16.9 nanoseconds (billionths). Some three thousand times less.

The list looks box by box, and to get to 9,999 it makes ten thousand comparisons. The set works out where the number should be, like the keys of a dictionary, and looks only there. That is why, with more items, the list takes longer and the set doesn't:

| Items | `in` on the list | `in` on the set |
|---|---|---|
| 1,000 | 4.9 µs | 18.9 ns |
| 10,000 | 49.5 µs | 18.2 ns |
| 100,000 | 510.3 µs | 18.4 ns |

From a program, `timeit.repeat` does the same and gives you the five measurements, in seconds:

```{code-cell} python
import timeit
numbers = list(range(10_000))
times = timeit.repeat("9_999 in numbers", globals=globals(), number=1000, repeat=5)
print([round(t * 1000, 1) for t in times])
print(round(min(times) * 1000, 1), "µs per search")
```

Each measurement is a thousand searches (`number=1000`), so, multiplied by a thousand, it gives the microseconds for one. `globals=globals()` lets the measured code see your variable `numbers`. We ran it three times, with the same code, and this is what came out:

```text
[49.9, 51.1, 50.1, 50.9, 50.9]
[51.3, 50.7, 50.9, 49.9, 49.2]
[48.9, 48.9, 50.0, 51.0, 51.0]
```

The measurement changes every time. **Why look at the fastest?** The `timeit` documentation explains it: the lowest measurement is as fast as your machine can run that code, and the higher ones are not due to Python going slower, but to other programs getting in the way while you measure. That is why it advises you to keep the minimum, and not the average. We checked this by keeping the computer's two cores busy with two other tasks: the five measurements came out between 103.4 and 111.4 µs, twice as much. The code was the same; what had changed was the machine.

**Measure what matters.** With the five names in a group, searching for `"Eva"` in a list took 31.9 ns, and in a set, 10.4 ns. The difference is about 20 nanoseconds: with so little data, you choose the set if you want no repeats, not for its speed. And don't trust a single measurement: repeat it, and if you change the code, measure again on the same computer. These figures are from our test computer, with Python 3.14.6; on yours you will get different ones, but the list should still be far behind the set.

## Connections

- Tuples will turn up again often: as pairs `("Ana", 7)` to be sorted in [Functions as values](16-functions-as-values.md) and as `case (0, y)` patterns in [Comprehensions, for…else and match](15-comprehensions.md).
- The keys of a dictionary behave like a set: no repeats, and fast to search.
- A tuple can be a key in a dictionary; a list can't, precisely because it can change.
- Measuring has its traps, and the Rust book tells you about them with another stopwatch: [*Rendimiento: medir*](https://rust.antonychanes.com/capitulos/medir) (in Spanish).

## What is still missing

`minmax` returned two values. What if we want a function that accepts any number of arguments, like `print`? And what happens with a variable that has the same name inside and outside a function?

## Exam-style questions

Questions like the ones on the PCEP exam, about what you have seen in this chapter. They are graded on the spot, and you can watch the ones with code run step by step. There is a full mock exam at the end of the book.

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcep","capitulo":"23","titulo":"Exam-style questions","etiqueta":"PCEP"}}
```

## Exercises

1. **What type is it?** a) `(3)`; b) `(3,)`; c) `3, 4`; d) `{}`; e) `set()`.
2. **What does it print?**

   ```python
   t = (1, 2, 3)
   a, *rest = t
   print(a, rest)
   ```

3. **No repeats, in order.** Starting from `data = [5, 3, 5, 1, 3]`, get the sorted list of the different values.
4. **In common.** Given two lists of students, write an expression that gives the ones who are in both.
5. **Sum and average.** Write a function `sum_and_average(t)` that receives a tuple of numbers and returns both the sum and the average.

The answers are at the end of the chapter.

## Answers

1. a) `int`; b) `tuple`; c) `tuple`; d) `dict`; e) `set`.
2. It prints **1 [2, 3]**. The `*` gathers all the values that are left over into a **list**.
3. `sorted(set(data))` gives `[1, 3, 5]`.
4. `set(list1) & set(list2)`, or `sorted(set(list1) & set(list2))` if you want it sorted.
5. One solution:

   ```python
   def sum_and_average(t):
       total = sum(t)
       return total, total / len(t)

   s, a = sum_and_average((4, 6, 8))
   print(s, a)
   ```

   It prints `18 6.0`.
