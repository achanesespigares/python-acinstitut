---
title: Functions as values
subtitle: lambda, map, filter, closures and generators
kernelspec:
  name: python3
  display_name: Python 3
description: "Functions as values: lambda, map, filter, closures and generators. Python step by step, with viewers and flowcharts."
---

## Starting point

When you tell someone “sort these cards *by date*”, you don't just give them the cards: you also give them a criterion. The criterion is a small rule that is applied to each card. In Python, that rule is a function, and it can be passed around like any other piece of data.

## The question

So far, functions have been recipes that you call. Can a function be stored in a variable, travel as an argument or even make other functions?

## The idea

In Python, **a function is a value**, like a number or a list. That is why:

- you can store it in a variable: `f = len`, and then `f("book")` gives `4`;
- you can pass it as an argument: `sorted(data, key=len)`;
- a function can return another function.

For small functions that are used only once there is a short form, the **lambda**:

```python
lambda x: x * x          # a function with no name that receives x and returns x * x
```

A lambda has parameters, a colon and **a single expression**, whose value it returns. It has no `return` and can't have several lines.

## Building it

### 1 · Sorting by a criterion

`sorted` sorts from smallest to largest. With `(name, grade)` tuples, it would compare the names first. To sort by grade, we pass it a criterion with `key`: a function that says, for each item, **what has to be compared**.

:::{tip} Predict
How many times will the lambda be called? Who will come first?
:::

```{code-cell} python
students = [("Ana", 7), ("Biel", 9), ("Carla", 5)]
by_grade = sorted(students, key=lambda s: s[1])
print(by_grade)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Sorting by grade","etiqueta":"lambda · key","idea":"sorted calls the lambda once per student. The lambda returns s[1], the grade, and sorted sorts by those grades: 5, 7, 9.","columnas":["by_grade"],"fila_en":"cada_linea"}}
```

`key` works the same way in `max`, `min` and the method `some_list.sort()`. And it doesn't have to be a lambda: `sorted(words, key=len)` sorts by length using the function `len` as it is.

:::{tip} Lambda or `def`?
A lambda is good for a short criterion that is used only once. If it doesn't fit comfortably on one line, if you are going to use it in several places or if you want to test it separately, give it a name with `def`: it reads better and appears under its own name in tracebacks.
:::

### 2 · `map` and `filter`

Two classic functions receive a function and a sequence:

- `map(f, data)` applies `f` to each item;
- `filter(f, data)` keeps the items for which `f` returns `True`.

They return lazy objects, which compute each value only when you ask for it; that is why they are usually wrapped in `list(...)`:

```{code-cell} python
data = [3, 8, 11, 6]
doubles = list(map(lambda x: x * 2, data))
evens = list(filter(lambda x: x % 2 == 0, data))
print(doubles, evens)
```

If you don't wrap them, what you see is the object, not the values: `print(map(abs, data))` writes something like `<map object at 0x…>`. And an iterator gets used up: once you have gone through it, it hands over nothing more.

The same thing with comprehensions: `[x * 2 for x in data]` and `[x for x in data if x % 2 == 0]`. Both forms are correct, and both come up in the PCAP.

### 3 · Functions that make functions: closures

A function can define another one inside and return it. The inner function takes along the outer variables it uses, even if the outer function has already finished. This is called a **closure**.

:::{tip} Predict
When `double(5)` runs, the function `multiplier` finished a while ago. Where does `n` come from?
:::

```{code-cell} python
def multiplier(n):
    def times(x):
        return x * n
    return times

double = multiplier(2)
triple = multiplier(3)
print(double(5), triple(5))
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"A function factory","etiqueta":"closure","idea":"Each call to multiplier makes a new function, times, which remembers its own n. double remembers n = 2 and triple remembers n = 3: that is why the same code gives 10 and 15.","columnas":["double(1)","triple(1)"],"fila_en":"cada_linea"}}
```

Closures are useful for making preconfigured functions (a `double`, a `triple`, a `with_tax`…) and for giving a function a small memory without needing a class. Among the global variables, `double` and `triple` appear as functions that **remember** their `n`. And in the frame of `times`, `n` appears next to `x` even though it is not a parameter.

### 4 · Going further · generators

:::{note} Not in the current syllabus
The PCAP-31-04 syllabus doesn't include generators, but the previous one did, and they turn up all the time in real code. They are well worth a look.
:::

A **generator** is a function with `yield` instead of `return`. When you call it, nothing runs: it returns an object that **hands over values one at a time**, whenever it is asked for the next one. After each `yield` it pauses, with its variables untouched, and resumes right there.

:::{tip} Predict
How many times does the program go in and out of the generator? What is `n` when it resumes?
:::

```{code-cell} python
def countdown(n):
    while n > 0:
        yield n
        n = n - 1

for v in countdown(3):
    print(v)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"The lazy countdown","etiqueta":"yield · pause and resume","idea":"Each pass of the for asks for a value. The generator runs up to the yield, hands over n and freezes. On the next pass it resumes on line 4, with its n untouched.","columnas":["v"],"fila_en":"cada_linea"}}
```

The advantage is that it doesn't build the whole list: it works out each value when it is needed. That is why `range(1_000_000)` doesn't store a million numbers in memory. You can also ask for a value by hand with `next(g)`, and when there are none left, it raises `StopIteration`.

## Connections

- `key=lambda …` is the same idea as this book's genetic-constructive method: we don't give the result, we give the rule that produces it.
- A closure remembers its surroundings just as an object keeps its attributes. Often they are two ways of solving the same thing.
- `for` works with anything that hands over values one at a time: lists, strings, files, `range` and generators.

## What is still missing

Everything we have computed is lost when the program closes. How does a program save its data for next time? By writing it to a file.

## Exam-style questions

Questions like the ones on the PCAP exam, about what you have seen in this chapter. They are graded on the spot, and you can watch the ones with code run step by step. There is a full mock exam at the end of the book.

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcap","capitulo":"16","titulo":"Exam-style questions","etiqueta":"PCAP"}}
```

## Exercises

1. **The longest one.** Use `max` with `key` to find the longest word in `["sun", "river", "air"]`.
2. **Sorting backwards.** Sort `students = [("Ana", 7), ("Biel", 9), ("Carla", 5)]` from highest to lowest grade. Hint: `sorted` has a parameter called `reverse`.
3. **From `map` to comprehension.** Rewrite `list(map(lambda s: s.strip(), lines))` as a comprehension.
4. **What does it print?**

   ```python
   def adder(a):
       return lambda b: a + b

   plus10 = adder(10)
   print(plus10(5), adder(1)(1))
   ```

5. **A generator of even numbers.** Write a generator `evens(n)` that hands over the even numbers from 0 to `n`, both included. Try it with `list(evens(8))`.

The answers are at the end of the chapter.

## Answers

1. `max(["sun", "river", "air"], key=len)` gives `'river'`.
2. `sorted(students, key=lambda s: s[1], reverse=True)` gives `[('Biel', 9), ('Ana', 7), ('Carla', 5)]`.
3. `[s.strip() for s in lines]`.
4. It prints **15 2**. `adder(10)` returns a lambda that remembers `a = 10`; `adder(1)(1)` makes another one that remembers `a = 1` and calls it on the spot.
5. One solution:

   ```python
   def evens(n):
       x = 0
       while x <= n:
           yield x
           x = x + 2

   print(list(evens(8)))
   ```

   It prints `[0, 2, 4, 6, 8]`.
