---
title: "Module 2 · From PCEP to PCAP"
subtitle: Sessions 16 to 30, each with its plan, its program to predict and its assignment
description: "Module 2 · From PCEP to PCAP: sessions 16 to 30, each with its plan, its program to predict and its assignment. Python step by step, with viewers and flowcharts."
---

## How to read this page

The sessions have the same shape as in [module 1](course-module-1.md): **goal**, a program to **predict**, the plan of the session **in class** and a semi-guided **assignment**. The answers and the solutions are at the end, in [Solutions](#solutions-module-2).

In this module the code grows. From session 16 on, each student saves their programs in modules of their own inside Colab (with `%%writefile`), and from session 26 on they work on project 2 with a repository.

---

## Session 16 · Modules and packages

**Goal.** To use modules from the standard library with any form of `import`, and write a module of your own that can be both imported and run.

**In the book.** [Modules](12-modules.md).

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-16.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-16.pdf)

### Predict

```python
import math
from random import randint as r
print(math.floor(-2.5), math.ceil(-2.5), round(2.5))
print(type(r(1, 6)))
```

### In class

| Time | What you do |
|---|---|
| 0:00 | Going over the PCEP mock exam from session 15: which sections went worst. If there are presentations of project 1 left, they are done now. |
| 0:20 | **Situation**: a toolbox; you don't take everything out just to tighten a screw. |
| 0:30 | **Predict**. `round(2.5)` gives 2: rounding to the even number, a classic exam question. |
| 0:45 | Building it: forms of `import`, `dir`, `__name__`, `sys.path`, packages and subpackages, `pip` and PyPI, and what happens when an import fails. |
| 1:20 | Exercises from the chapter. |
| 1:45 | PCAP exam-style questions and assignment 16. |

### Assignment 16 · Your first module

1. In a Colab cell write `%%writefile geometry.py` on the first line and the module below it.
2. Define a constant `PI` taken from `math` and the functions `circle_area(r)` and `rectangle_area(base, height)`.
3. Add an `if __name__ == "__main__":` block with two tests that print results.
4. In another cell, do `import geometry` and use both functions. Do the tests in the block run? Why?
5. Run the module as a program with `!python geometry.py`. What about now?

**Check.** `geometry.rectangle_area(3, 4)` returns 12, and nothing is printed when you import it.

---

## Session 17 · Exceptions in depth

**Goal.** To raise exceptions, create your own and control exactly which part of a `try` runs.

**In the book.** [Exceptions](13-exceptions.md) § 3–6.

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-17.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-17.pdf)

### Predict

```python
def f(x):
    try:
        return 10 / x
    except ZeroDivisionError:
        return "div0"
    finally:
        print("f", x)

print(f(2))
print(f(0))
```

### In class

| Time | What you do |
|---|---|
| 0:00 | Going over assignment 16. |
| 0:15 | **Situation**: a repair desk; each type of fault goes to a different technician. |
| 0:25 | **Predict**. The `finally` prints before the `print` outside, even though there is a `return`. |
| 0:45 | Building it: `raise`, `else`, `finally`, the order of the `except` clauses, several types in one `except`, the hierarchy up to `BaseException`, raising again with `raise`, classes of your own. |
| 1:20 | Exercises from the chapter. |
| 1:45 | Exam-style questions and assignment 17. |

### Assignment 17 · An integer within its range

1. Create the class `OutOfRange`, a child of `ValueError`, whose constructor receives the value, the minimum and the maximum, and prepares a clear message.
2. Write `to_integer(text, minimum, maximum)`: it converts with `int` and, if the number is not in the range, raises `OutOfRange`.
3. Write `ask_integer(question, minimum, maximum)`, which asks with `input` until it receives a valid value. Catch `OutOfRange` first and then `ValueError`, with a different message for each.
4. Use the `else` branch of the `try` to return the number.
5. What would happen if you caught `ValueError` before `OutOfRange`?

**Check.** If `twelve` is typed, then `150` and then `15`, with the range 0–120, you get two different messages and 15 is returned.

---

## Session 18 · Classes and objects

**Goal.** To define a class with its constructor and its methods, create objects and tell two equal objects from two names for the same object.

**In the book.** [Classes and objects](14-classes.md) § 1–2.

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-18.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-18.pdf)

### Predict

```python
class Counter:
    def __init__(self):
        self.n = 0

    def add(self):
        self.n += 1
        return self

a = Counter()
b = a
a.add().add()
b.add()
print(a.n, b.n, a is b)
```

### In class

| Time | What you do |
|---|---|
| 0:00 | Going over assignment 17. |
| 0:15 | **Situation**: the blueprint of a house and the houses built from it. Painting one doesn't paint the others. |
| 0:25 | **Predict** and viewer: there is just one object with two names. |
| 0:45 | Building it: `class`, `__init__`, `self`, attributes, methods, identity. |
| 1:20 | Exercises from the chapter (the ones for sections 1 and 2). |
| 1:45 | Assignment 18. |

### Assignment 18 · A thermometer

1. Create the class `Thermometer` with a constructor that receives the degrees Celsius, 0 by default.
2. Store the highest temperature recorded too, which at first is the initial one.
3. Add `to_fahrenheit()`, which returns the temperature in °F (times 9/5, plus 32).
4. Add `change(degrees)`, which raises or lowers the temperature and updates the highest one if necessary.
5. Create a thermometer at 20 °C, raise it by 5 and lower it by 8. Print the temperature, the highest one and the °F.

**Check.** It ends up at 17 °C, which is 62.6 °F, with a highest temperature of 25 °C.

---

## Session 19 · Class attributes, `__str__` and inheritance

**Goal.** To share data among all the objects of a class, give them a readable representation and reuse a class through inheritance.

**In the book.** [Classes and objects](14-classes.md) § 3–4.

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-19.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-19.pdf)

### Predict

```python
class Animal:
    legs = 4

    def speak(self):
        return "..."

    def __str__(self):
        return f"{type(self).__name__} that says {self.speak()}"

class Dog(Animal):
    def speak(self):
        return "woof"

class Hen(Animal):
    legs = 2

for a in [Dog(), Hen()]:
    print(a, a.legs)
```

### In class

| Time | What you do |
|---|---|
| 0:00 | Going over assignment 18. |
| 0:15 | **Situation**: a general enrollment form and the one for a scholarship, which is the same with two more boxes. |
| 0:25 | **Predict**. The `__str__` of `Animal` calls the `speak` of each child: a first contact with polymorphism. |
| 0:45 | Building it: class attributes, `__str__`, inheritance, `super()`. |
| 1:20 | Exercises from the chapter (sections 3 and 4). |
| 1:45 | Exam-style questions and assignment 19. |

### Assignment 19 · Shapes

1. Create the class `Shape` with a method `area()` that raises `NotImplementedError` and a `__str__` that writes the name of the class and the area with two decimals.
2. Create `Rectangle(base, height)` and `Circle(radius)`, children of `Shape`, each with its own `area()` and `perimeter()`.
3. Make a list with two rectangles and two circles, sort it by area with `sort` and `key`, and print each shape.
4. Why don't you need to write `__str__` in the children?

**Check.** The smallest shape in the list `[Rectangle(3, 4), Circle(1), Rectangle(1, 1), Circle(2)]` is the 1 × 1 rectangle.

---

## Session 20 · Hidden names and polymorphism

**Goal.** To protect an object's internal data and write code that works with any class that has the right methods.

**In the book.** [Classes in depth](18-classes-in-depth.md) § 1–3.

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-20.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-20.pdf)

### Predict

```python
class Box:
    def __init__(self):
        self.__secret = 42
        self._internal = 1

c = Box()
print(c._internal)
print(hasattr(c, "__secret"), hasattr(c, "_Box__secret"))
```

### In class

| Time | What you do |
|---|---|
| 0:00 | Going over assignment 19. |
| 0:15 | **Situation**: the back room of a shop; customers could walk in, but there is a “staff only” sign. |
| 0:25 | **Predict** and viewer: the attribute exists under another name. |
| 0:45 | Building it: class and instance attributes, `__dict__`, name mangling, overriding, polymorphism. |
| 1:20 | Exercises from the chapter. |
| 1:45 | Exam-style questions and assignment 20. |

### Assignment 20 · Products with a protected price

1. Create the class `Product` with two class attributes: `created = 0` and `VAT = 0.21` (the sales tax in Spain).
2. In the constructor, store the name and call `set_price(price)`. Only if the price is valid, add 1 to `Product.created`.
3. `set_price` stores the price in `self.__price` and raises `ValueError` if it is not positive.
4. Add `get_price()` and `price_with_vat()`, rounded to the cent.
5. Create two products, try to create one with price 0 and check how many have been created.

**Check.** A €2 notebook costs €2.42 with VAT, and the product with price 0 doesn't count.

---

## Session 21 · Multiple inheritance, MRO and introspection

**Goal.** To know which method runs when there are several parent classes, and ask an object about its attributes and its class.

**In the book.** [Classes in depth](18-classes-in-depth.md) § 4–8.

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-21.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-21.pdf)

### Predict

```python
class A:
    def who(self):
        return "A"

class B(A):
    def who(self):
        return "B"

class C(A):
    def who(self):
        return "C"

class D(B, C):
    pass

print(D().who())
print([k.__name__ for k in D.__mro__])
print(isinstance(D(), C), issubclass(C, B))
```

### In class

| Time | What you do |
|---|---|
| 0:00 | Going over assignment 20. |
| 0:15 | **Situation**: asking a question: first the person sitting next to you, then the subject teacher, then your homeroom teacher. Always in the same order. |
| 0:25 | **Predict**. The MRO is drawn as a diamond. |
| 0:45 | Building it: multiple inheritance, `__mro__`, `isinstance`, `issubclass`, `hasattr`, `getattr`, `is` versus `==`, `__repr__`. |
| 1:20 | Exercises from the chapter. |
| 1:45 | Exam-style questions and assignment 21. |

### Assignment 21 · The diamond, and commands by name

1. Create four classes in a diamond: `Base`, `Left(Base)`, `Right(Base)` and `Bottom(Left, Right)`. Each constructor prints the name of its class and calls `super().__init__()`.
2. **Predict** in what order the four names come out when you create a `Bottom()`, and then check it with `Bottom.__mro__`.
3. Create a class `Robot` with the methods `greet()` and `move()`.
4. With a list of commands as text, `["greet", "dance", "move"]`, run each one with `getattr` if the robot has it (`hasattr`), and if not, write `I can't dance`.

**Check.** `Base` is printed only once, last of all.

---

## Session 22 · Comprehensions and the `else` of loops

**Goal.** To build lists, dictionaries and sets in one line, and know when a loop ended without a `break`.

**In the book.** [Comprehensions](15-comprehensions.md) § 1–5.

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-22.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-22.pdf)

### Predict

```python
print([x * x for x in range(6) if x % 2])
print({w: len(w) for w in ["sun", "moon"]})
for n in [3, 5, 7]:
    if n % 2 == 0:
        break
else:
    print("no even number")
```

### In class

| Time | What you do |
|---|---|
| 0:00 | Going over assignment 21. |
| 0:15 | **Situation**: “from the people on the list, the ones who are of age, in capitals”: one sentence that does three things. |
| 0:25 | **Predict** and viewer. |
| 0:45 | Building it: comprehensions with a filter, conditional expression, dictionary and set comprehensions, nested ones, `for … else`. |
| 1:20 | Exercises from the chapter. |
| 1:45 | Exam-style questions and assignment 22. |

### Assignment 22 · From loop to comprehension

With `numbers = [3, -1, 4, -1, 5, 9, -2, 6]` and `words = ["sun", "air", "sun", "ray"]`, write each result **first with a loop and then with a comprehension**:

1. The positive numbers.
2. The squares of all the numbers.
3. The list with `"even"` or `"odd"` for each number (conditional expression).
4. A dictionary of each word with its length.
5. The set of the initials of the words.
6. Going further: the transpose of `[[1, 2, 3], [4, 5, 6]]` with a nested comprehension.

**Check.** The set of initials has 3 items and the transpose is `[[1, 4], [2, 5], [3, 6]]`.

---

## Session 23 · `match` and lambdas

**Goal.** To choose according to the shape of a piece of data, and pass short functions as arguments to sort, transform and filter.

**In the book.** [Comprehensions](15-comprehensions.md) § 6 and [Functions as values](16-functions-as-values.md) § 1–2.

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-23.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-23.pdf)

### Predict

```python
students = [("Ana", 7), ("Luis", 9), ("Eva", 7)]
students.sort(key=lambda s: (-s[1], s[0]))
print(students)
print(list(map(lambda s: s[0][0], students)))
```

### In class

| Time | What you do |
|---|---|
| 0:00 | Going over assignment 22. |
| 0:15 | **Situation**: sorting the league standings by points and, if there is a tie, in alphabetical order. |
| 0:25 | **Predict**. The `-` in front of the grade reverses only that criterion. |
| 0:45 | Building it: `match` with sequence patterns, `lambda`, `key`, `map`, `filter`. |
| 1:20 | Exercises from both chapters. |
| 1:45 | Exam-style questions and assignment 23. |

### Assignment 23 · Calculator and ranking

1. Write `calculate(line)`: split the line with `split` and use `match` on the list of parts. Patterns: `[a, "+", b]`, `[a, "-", b]`, `[a, "*", b]`, `[a, "/", b]`, `["quit"]` and `_`.
2. For the division, return a message if the divisor is 0. For `quit`, return `None`. For anything else, `I don't understand`.
3. With `grades = [("Eva", 7.5), ("Ana", 9), ("Luis", 7.5), ("Bea", 5)]`, sort with `sorted` and a `lambda` from highest to lowest grade and, for equal grades, by name.
4. With `filter` and a `lambda`, keep the ones who have 7 or more.

**Check.** `calculate("10 / 4")` gives 2.5, and the order starts with Ana, Eva, Luis.

---

## Session 24 · Closures and generators

**Goal.** To make functions that remember a piece of data, and produce values one by one without storing them all.

**In the book.** [Functions as values](16-functions-as-values.md) § 3–4. Generators go beyond the PCAP: they are covered if the group is moving at a good pace.

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-24.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-24.pdf)

### Predict

```python
def multiplier(k):
    def f(x):
        return k * x
    return f

double = multiplier(2)
triple = multiplier(3)
print(double(5), triple(double(1)))

def count_down(n):
    while n > 0:
        yield n
        n -= 1

print(list(count_down(3)), sum(count_down(4)))
```

### In class

| Time | What you do |
|---|---|
| 0:00 | Going over assignment 23. |
| 0:15 | **Situation**: a rubber stamp with the date already set; each stamp remembers its own date. |
| 0:25 | **Predict** and viewer: the frame of `multiplier` is still alive after it ends. |
| 0:45 | Building it: functions inside functions, closures, `yield`, `next`. |
| 1:20 | Exercises from the chapter. |
| 1:45 | Exam-style questions and assignment 24. |

### Assignment 24 · Discounts and Fibonacci

1. Write `discount(pct)`, which returns a function `apply(price)` that gives the reduced price, rounded to the cent.
2. Create `sales = discount(20)` and `black_friday = discount(35)` and apply them to €50.
3. Write the generator `fibonacci(limit)`, which produces the terms of the sequence (0, 1, 1, 2, 3…) as long as they don't go past the limit.
4. Turn the ones up to 100 into a list, and take the first three out of another generator with `next`.

**Check.** The sales turn €50 into €40; the last term up to 100 is 89.

---

## Session 25 · Files, bytes and paths

**Goal.** To read and write text and binary files using `with`, and move around folders with `pathlib`.

**In the book.** [Files and streams](17-files.md).

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-25.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-25.pdf)

### Predict

```python
with open("test.txt", "w") as f:
    f.write("one\ntwo\n")
with open("test.txt", "a") as f:
    print("three", file=f)
with open("test.txt") as f:
    lines = f.readlines()
print(len(lines), lines[-1].strip())
b = bytearray(b"abc")
b[0] = 65
print(b)
```

### In class

| Time | What you do |
|---|---|
| 0:00 | Going over assignment 24. |
| 0:15 | **Situation**: a notebook: you can start from scratch, add at the end or just read. |
| 0:25 | **Predict** and viewer: you can see the disk change. |
| 0:45 | Building it: modes `r`, `w`, `a`, `b`, `with`, `read`, `readline`, `readlines`, `bytes`, `bytearray`, `pathlib`, `errno`. |
| 1:20 | Exercises from the chapter. |
| 1:45 | Exam-style questions and assignment 25. |

### Assignment 25 · A diary and a copy

1. With `pathlib`, create the folder `diary` if it doesn't exist.
2. Write `write_entry(date, text)`, which adds the text to the file `diary/<date>.txt`.
3. Write `entries()`, which returns the dates that have an entry, sorted (use `glob` and `stem`).
4. Write `read_entry(date)`, which returns the text, or `None` if there is no file for that day.
5. Write `copy_file(source, target)`, which copies a binary file in blocks of 1024 bytes and returns how many bytes it copied. Check that the copy is identical.

**Check.** Two calls to `write_entry` with the same date leave two lines in the same file.

---

## Session 26 · Strings in depth

**Goal.** To work with character codes, compare strings and use the methods for checking and splitting.

**In the book.** [Strings in depth](19-strings-in-depth.md). At the end of the session, [Project 2](course-project-2.md) is introduced.

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-26.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-26.pdf) · [Project notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/project-2.ipynb)

### Predict

```python
print(ord("A"), chr(98), "abc" < "abd", "Zeta" < "alpha")
print("a,b,,c".split(","), "-".join("xyz"))
print("3".isdigit(), "3.5".isdigit(), " hello ".strip().title())
```

### In class

| Time | What you do |
|---|---|
| 0:00 | Going over assignment 25. |
| 0:15 | **Situation**: a paper dictionary: “Zeta” comes before “alpha” if capitals count first. |
| 0:25 | **Predict**. |
| 0:40 | Building it: Unicode, `ord`, `chr`, comparison, the `is…` methods, `split`, `join`, `find`, `index`. |
| 1:10 | Exercises from the chapter. |
| 1:30 | **Introducing project 2**: brief, milestones and rubric. |
| 1:50 | Assignment 26 and milestone 1. |

### Assignment 26 · The Caesar cipher

1. Write `caesar(text, k)`, which shifts each letter `k` positions along the English alphabet, wrapping around to the start when it gets to z.
2. Capitals stay capitals and lowercase letters stay lowercase. Anything that isn't a letter stays the same.
3. Use `ord`, `chr` and the remainder `%` 26.
4. Check that `caesar(caesar(t, k), -k)` returns `t`.

**Check.** `caesar("Hello, World!", 3)` is `Khoor, Zruog!`.

**Milestone 1 of the project.** The design of the library's classes (see [Project 2](course-project-2.md)).

---

## Session 27 · Testing and debugging

**Goal.** To read a traceback from the bottom up, write unit tests and look for the cause of an error methodically.

**In the book.** [Testing and debugging](20-testing-and-debugging.md) § 1–4.

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-27.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-27.pdf) · [Project notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/project-2.ipynb)

### Predict

What comes out, and on which line will Python say the error is?

```python
def average(values):
    return sum(values) / len(values)

def report(data):
    return f"Average: {average(data):.1f}"

print(report([4, 6]))
print(report([]))
```

### In class

| Time | What you do |
|---|---|
| 0:00 | Going over assignment 26. |
| 0:15 | **Situation**: a chain of faults: the car won't start because the battery won't charge because the belt is broken. |
| 0:25 | **Predict** and viewer: the traceback shows the call stack the other way around. |
| 0:45 | Building it: `assert`, tracebacks, `unittest`, debugging by hypothesis. |
| 1:20 | Exercises from the chapter. |
| 1:45 | Exam-style questions, assignment 27 and milestone 2. |

### Assignment 27 · Tests for the mark

1. Take `mark(grade)` from assignment 13 and change it so that it **raises** `ValueError` if the grade is not between 0 and 10, instead of returning a text.
2. Write a class `MarkTests(unittest.TestCase)` with three tests: the boundaries (5, 9, 10), just below them (4.99, 8.99) and out of range, with `assertRaises`.
3. In Colab, run them with `unittest.main(argv=["ignored"], exit=False)`.
4. Break the function on purpose (change a `<` to `<=`) and see which test fails.

**Check.** All three tests pass with the right function; with `grade <= 5`, the one for the boundaries fails.

**Milestone 2 of the project.** The project's classes, exceptions and tests.

---

## Session 28 · Working as a team and with AI

**Goal.** To use branches, commits and reviews, and check code generated by an AI before accepting it.

**In the book.** [Testing and debugging](20-testing-and-debugging.md) § 5–6.

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-28.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-28.pdf) · [Project notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/project-2.ipynb)

### Predict

An AI has proposed this function. What do the three calls return?

```python
def is_prime(n):
    for d in range(2, n):
        if n % d == 0:
            return False
        return True

print(is_prime(9), is_prime(7), is_prime(2))
```

### In class

| Time | What you do |
|---|---|
| 0:00 | Going over assignment 27. |
| 0:15 | **Situation**: writing a group paper with a single document: each person works on their own copy, and someone reviews before putting it together. |
| 0:25 | **Predict**. The indentation of `return True` changes everything; and with 2 the program never goes into the loop. |
| 0:40 | Building it: repository, branch, commit, pull request, review; the cycle of asking, reading, testing and correcting with AI. |
| 1:10 | Project workshop: each team opens its first branch and its first review. |
| 1:45 | Assignment 28 and milestone 3. |

### Assignment 28 · Checking the AI's code

1. Write tests for `is_prime` with these cases: 0, 1, 2, 3, 9, 25 and 97. Use `self.subTest(n=n)` inside a loop to see all the failures at once.
2. Run the tests on the AI's version and write down which cases fail and why.
3. Fix the function. Going further: make it try divisors only up to the square root of `n`.
4. Write in three lines how you would do it in a team: on which branch, what the commit would say and what the review would ask for.

**Check.** The AI's version fails in 5 of the 7 cases.

**Milestone 3 of the project.** Files, git workflow and a record of how AI was used.

---

## Session 29 · Project workshop and PCAP mock exam

**Goal.** To get the project ready for presenting and find out, under exam conditions, where you stand on the PCAP.

**In the book.** [Project 2](course-project-2.md) and [PCAP mock exam](mock-exam-pcap.md).

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-29.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-29.pdf) · [Project notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/project-2.ipynb)

| Time | What you do |
|---|---|
| 0:00 | **PCAP mock exam**: 42 questions in 65 minutes, with the book's timer. |
| 1:10 | Going over the mock exam: each student writes down the three questions that taught them most. |
| 1:25 | **Project workshop**: last reviews, all tests passing and a rehearsal of the presentation. |
| 1:55 | Milestone 4: the project, handed in. |

---

## Session 30 · Project 2: presentations

**Goal.** To explain a program of your own to others: its design and its decisions.

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-30.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-30.pdf) · [Project notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/project-2.ipynb)

| Time | What you do |
|---|---|
| 0:00 | **Presentations**: 7 minutes per team. A demonstration, how one class works inside, one test that failed and how it was fixed, and what the AI was asked for and what was corrected. |
| 1:30 | Cross-questions: each team asks another one a question. |
| 1:45 | End of the course: how to take the PCEP and the PCAP, and where to go from here. |

---

(solutions-module-2)=
## Solutions

### Output of the “Predict” programs

| Session | Output | The key |
|---|---|---|
| 16 | `-3 -2 2` · `<class 'int'>` | `floor` goes down, `ceil` goes up; `round` rounds to the even number when it is halfway. |
| 17 | `f 2` · `5.0` · `f 0` · `div0` | `finally` runs before the returned value gets to the `print`. |
| 18 | `3 3 True` | `a` and `b` are the same object; `add` returns `self` and can be chained. |
| 19 | `Dog that says woof 4` · `Hen that says ... 2` | Each object uses the `speak` and the `legs` closest to it in its class. |
| 20 | `1` · `False True` | `__secret` is stored as `_Box__secret`. |
| 21 | `B` · `['D', 'B', 'C', 'A', 'object']` · `True False` | The MRO goes from left to right and leaves `A` for the end. |
| 22 | `[1, 9, 25]` · `{'sun': 3, 'moon': 4}` · `no even number` | The `else` of the `for` runs because there was no `break`. |
| 23 | `[('Luis', 9), ('Ana', 7), ('Eva', 7)]` · `['L', 'A', 'E']` | First by grade, highest first; for equal grades, by name. |
| 24 | `10 6` · `[3, 2, 1] 10` | `triple(double(1))` is 3 · 2; 4 + 3 + 2 + 1 = 10. |
| 25 | `3 three` · `bytearray(b'Abc')` | 65 is the code for `A`. |
| 26 | `65 b True True` · `['a', 'b', '', 'c'] x-y-z` · `True False Hello` | Capitals have lower codes than lowercase letters. |
| 27 | `Average: 5.0` and then `ZeroDivisionError` | The traceback ends on the line in `average`, the division; the cause is in the code that called it with an empty list. |
| 28 | `True True None` | `return True` is inside the loop: only the divisor 2 is looked at. With 2 the loop makes no passes and the function returns `None`. |

### Assignment 16

```python
%%writefile geometry.py
"""Areas of simple shapes."""
import math

PI = math.pi


def circle_area(r):
    return PI * r ** 2


def rectangle_area(base, height):
    return base * height


if __name__ == "__main__":
    print(round(circle_area(1), 4))      # 3.1416
    print(rectangle_area(3, 4))          # 12
```

```python
import geometry
print(round(geometry.circle_area(2), 2), geometry.rectangle_area(3, 4))   # 12.57 12
```

When you import it, `__name__` is `"geometry"` and the block of tests doesn't run. With `!python geometry.py` it is `"__main__"`, and it does. If you change the module after importing it, Colab doesn't read it again: you have to restart the runtime or use `importlib.reload(geometry)`.

### Assignment 17

```python
class OutOfRange(ValueError):
    def __init__(self, value, minimum, maximum):
        super().__init__(f"{value} is not between {minimum} and {maximum}")
        self.value = value


def to_integer(text, minimum, maximum):
    n = int(text)
    if not minimum <= n <= maximum:
        raise OutOfRange(n, minimum, maximum)
    return n


def ask_integer(question, minimum, maximum):
    while True:
        text = input(question)
        try:
            n = to_integer(text, minimum, maximum)
        except OutOfRange as e:
            print("Out of range:", e)
        except ValueError:
            print("That is not a whole number")
        else:
            return n
```

With `twelve`, `150` and `15`: “That is not a whole number”, “Out of range: 150 is not between 0 and 120”, and it returns 15. Since `OutOfRange` is a child of `ValueError`, if `except ValueError` came first it would catch both and the range message would never come out.

### Assignment 18

```python
class Thermometer:
    def __init__(self, celsius=0):
        self.celsius = celsius
        self.highest = celsius

    def to_fahrenheit(self):
        return self.celsius * 9 / 5 + 32

    def change(self, degrees):
        self.celsius += degrees
        if self.celsius > self.highest:
            self.highest = self.celsius


t = Thermometer(20)
t.change(5)
t.change(-8)
print(t.celsius, t.highest, t.to_fahrenheit())    # 17 25 62.6
```

### Assignment 19

```python
import math


class Shape:
    def area(self):
        raise NotImplementedError

    def __str__(self):
        return f"{type(self).__name__} with area {self.area():.2f}"


class Rectangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return self.base * self.height

    def perimeter(self):
        return 2 * (self.base + self.height)


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius


shapes = [Rectangle(3, 4), Circle(1), Rectangle(1, 1), Circle(2)]
shapes.sort(key=lambda s: s.area())
for s in shapes:
    print(s)
```

What comes out, in order: Rectangle with area 1.00, Circle with area 3.14, Rectangle with area 12.00 and Circle with area 12.57. The children inherit the `__str__` from `Shape`, and that `__str__` calls the `area()` of each one: that is polymorphism. (The `lambda` in the `key` is covered in depth in session 23; here it is enough to read it as “sort by area”.)

### Assignment 20

```python
class Product:
    created = 0
    VAT = 0.21

    def __init__(self, name, price):
        self.name = name
        self.set_price(price)
        Product.created += 1

    def set_price(self, price):
        if price <= 0:
            raise ValueError("The price must be positive")
        self.__price = price

    def get_price(self):
        return self.__price

    def price_with_vat(self):
        return round(self.__price * (1 + Product.VAT), 2)


notebook = Product("notebook", 2)
pen = Product("pen", 1.20)
try:
    Product("broken", 0)
except ValueError as e:
    print(e)

print(notebook.price_with_vat(), Product.created)   # 2.42 2
```

The counter goes up **after** `set_price`: if the price is not valid, the exception comes out first and the broken product doesn't count. You have to write `Product.created += 1`; with `self.created += 1` each object would create its own attribute and the class attribute would still be 0.

### Assignment 21

```python
class Base:
    def __init__(self):
        print("Base")

class Left(Base):
    def __init__(self):
        print("Left")
        super().__init__()

class Right(Base):
    def __init__(self):
        print("Right")
        super().__init__()

class Bottom(Left, Right):
    def __init__(self):
        print("Bottom")
        super().__init__()

Bottom()                                        # Bottom, Left, Right, Base
print([c.__name__ for c in Bottom.__mro__])     # ['Bottom', 'Left', 'Right', 'Base', 'object']


class Robot:
    def greet(self):
        return "hello"

    def move(self):
        return "moving"

r = Robot()
for command in ["greet", "dance", "move"]:
    if hasattr(r, command):
        print(getattr(r, command)())
    else:
        print(f"I can't {command}")
```

The `super()` in `Left` doesn't call `Base` but the next one in the MRO of `Bottom`, which is `Right`. That is why `Base` comes out only once.

### Assignment 22

```python
numbers = [3, -1, 4, -1, 5, 9, -2, 6]
words = ["sun", "air", "sun", "ray"]

positives = [n for n in numbers if n > 0]                       # [3, 4, 5, 9, 6]
squares = [n * n for n in numbers]                              # [9, 1, 16, 1, 25, 81, 4, 36]
parity = ["even" if n % 2 == 0 else "odd" for n in numbers]
lengths = {w: len(w) for w in words}                            # {'sun': 3, 'air': 3, 'ray': 3}
initials = {w[0] for w in words}                                # {'s', 'a', 'r'}, in any order

m = [[1, 2, 3], [4, 5, 6]]
transpose = [[row[j] for row in m] for j in range(len(m[0]))]   # [[1, 4], [2, 5], [3, 6]]
```

The versions with a loop are those from module 1: an empty list and an `append` on each pass. The dictionary has 3 keys even though there are 4 words, because “sun” is repeated. The set has no order: it may be printed in any.

### Assignment 23

```python
def calculate(line):
    match line.split():
        case [a, "+", b]:
            return float(a) + float(b)
        case [a, "-", b]:
            return float(a) - float(b)
        case [a, "*", b]:
            return float(a) * float(b)
        case [a, "/", b]:
            if float(b) == 0:
                return "you can't divide by 0"
            return float(a) / float(b)
        case ["quit"]:
            return None
        case _:
            return "I don't understand"


print(calculate("3 + 4"), calculate("10 / 4"), calculate("7 % 2"))   # 7.0 2.5 I don't understand

grades = [("Eva", 7.5), ("Ana", 9), ("Luis", 7.5), ("Bea", 5)]
print(sorted(grades, key=lambda s: (-s[1], s[0])))
# [('Ana', 9), ('Eva', 7.5), ('Luis', 7.5), ('Bea', 5)]
print(list(filter(lambda s: s[1] >= 7, grades)))
# [('Eva', 7.5), ('Ana', 9), ('Luis', 7.5)]
```

`filter` keeps the order of the original list, not that of the sorted one.

### Assignment 24

```python
def discount(pct):
    def apply(price):
        return round(price * (1 - pct / 100), 2)
    return apply

sales = discount(20)
black_friday = discount(35)
print(sales(50), black_friday(50))     # 40.0 32.5


def fibonacci(limit):
    a, b = 0, 1
    while a <= limit:
        yield a
        a, b = b, a + b

print(list(fibonacci(100)))   # [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
g = fibonacci(100)
print(next(g), next(g), next(g))   # 0 1 1
```

Each function that `discount` returns remembers its own `pct`: that is the closure.

### Assignment 25

```python
from pathlib import Path

folder = Path("diary")
folder.mkdir(exist_ok=True)


def write_entry(date, text):
    with open(folder / f"{date}.txt", "a", encoding="utf-8") as f:
        f.write(text + "\n")


def entries():
    return sorted(p.stem for p in folder.glob("*.txt"))


def read_entry(date):
    path = folder / f"{date}.txt"
    if not path.exists():
        return None
    return path.read_text(encoding="utf-8")


def copy_file(source, target, block=1024):
    copied = 0
    with open(source, "rb") as fs, open(target, "wb") as ft:
        while True:
            piece = fs.read(block)
            if not piece:
                break
            ft.write(piece)
            copied += len(piece)
    return copied


write_entry("2026-11-17", "I'm starting the diary.")
write_entry("2026-11-18", "Today: files and paths.")
write_entry("2026-11-18", "And bytes.")
print(entries())                  # ['2026-11-17', '2026-11-18']
print(read_entry("2026-11-18"))   # two lines

Path("data.bin").write_bytes(bytes(range(256)) * 40)
print(copy_file("data.bin", "copy.bin"))                                   # 10240
print(Path("data.bin").read_bytes() == Path("copy.bin").read_bytes())     # True
```

`read` returns `b""` when it gets to the end: that is how the loop knows when to stop.

### Assignment 26

```python
def caesar(text, k):
    result = ""
    for c in text:
        if "a" <= c <= "z":
            result += chr((ord(c) - ord("a") + k) % 26 + ord("a"))
        elif "A" <= c <= "Z":
            result += chr((ord(c) - ord("A") + k) % 26 + ord("A"))
        else:
            result += c
    return result

secret = caesar("Hello, World!", 3)
print(secret, caesar(secret, -3), caesar("xyz", 3))   # Khoor, Zruog! Hello, World! abc
```

The `% 26` wraps around the alphabet, with a negative `k` too: in Python `-1 % 26` is 25.

### Assignment 27

```python
import unittest


def mark(grade):
    if not 0 <= grade <= 10:
        raise ValueError(f"Grade out of range: {grade}")
    if grade < 5:
        return "Fail"
    if grade < 6:
        return "Sufficient"
    if grade < 7:
        return "Fair"
    if grade < 9:
        return "Good"
    return "Excellent"


class MarkTests(unittest.TestCase):
    def test_boundaries(self):
        self.assertEqual(mark(5), "Sufficient")
        self.assertEqual(mark(9), "Excellent")
        self.assertEqual(mark(10), "Excellent")

    def test_just_below(self):
        self.assertEqual(mark(4.99), "Fail")
        self.assertEqual(mark(8.99), "Good")

    def test_out_of_range(self):
        with self.assertRaises(ValueError):
            mark(10.5)
        with self.assertRaises(ValueError):
            mark(-1)


unittest.main(argv=["ignored"], exit=False)   # Ran 3 tests ... OK
```

With `if grade <= 5:` in the first branch, a 5 would give Fail and `test_boundaries` would fail: boundary tests are the ones that catch a `<` written as `<=`.

### Assignment 28

```python
import unittest


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


class PrimeTests(unittest.TestCase):
    def test_cases(self):
        cases = [(0, False), (1, False), (2, True), (3, True), (9, False), (25, False), (97, True)]
        for n, expected in cases:
            with self.subTest(n=n):
                self.assertIs(is_prime(n), expected)


unittest.main(argv=["ignored"], exit=False)
```

The AI's version fails with 0, 1 and 2 (it returns `None`, neither `False` nor `True`) and with 9 and 25 (it says they are prime because it only tries 2). It gets 3 and 97 right by chance.

In a team: a branch `fix-is-prime`; a commit “Fix is_prime: check all the divisors up to the square root and the cases below 2”; and a review that asks to see the tests passing and a case with the square of a prime, like 49.
