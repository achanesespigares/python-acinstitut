---
title: "Module 1 · From zero to PCEP"
subtitle: Sessions 1 to 15, each with its plan, its program to predict and its assignment
description: "Module 1 · From zero to PCEP: sessions 1 to 15, each with its plan, its program to predict and its assignment. Python step by step, with viewers and flowcharts."
---

## How to read this page

Each session has four parts:

- **Goal**: what the students can do when they leave, in one sentence.
- **Predict**: a short program shown on the big screen at the start. Each student writes on paper what they think will come out, and then you run it and watch it in the chapter's viewer.
- **In class**: the plan for the two hours, with the everyday situation it starts from and the exercises from the chapter that are done in the classroom.
- **Assignment**: the semi-guided homework, split into steps and with a final check.

The answers to the “Predict” programs and the solutions to the assignments are together at the end, in [Solutions](#solutions-module-1). When “§ 3” of a chapter is mentioned, it means section 3 of its “Building it” part.

---

## Session 1 · Specifying a problem

**Goal.** To say precisely what goes in, what comes out and what is taken for granted before writing a single line.

**In the book.** [How to read this book](00-how-to-read.md) and [Specification](01-specification.md).

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-01.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-01.pdf)

### Predict

It is the first session: nobody has programmed before. Three lines are shown and the question is what each one will write.

```python
print("Hello")
print(2 + 3)
print("2 + 3")
```

### In class

| Time | What you do |
|---|---|
| 0:00 | Introduction to the course, the book and Colab. Each student opens their class notebook. |
| 0:15 | **Situation**: asking someone over the phone to buy us “some bread”. What can go wrong? How many loaves, what kind, what to do if there is none. |
| 0:30 | **Predict**: the three lines above. They are run in Colab. The difference between `2 + 3` and `"2 + 3"` is the first open question of the course. |
| 0:45 | Building it: inputs, output, precondition and test examples, with the chapter. |
| 1:20 | Exercises from the chapter, in pairs: each pair writes a specification and the pair next to them looks for a case that breaks it. |
| 1:45 | Closing and introduction to assignment 1. |

### Assignment 1 · The price with a discount

A shop wants a program that works out what a customer pays with a percentage discount.

1. Write the **inputs**: what data the program needs and what type each piece is.
2. Write the **output**: what it returns and in what unit.
3. Write the **preconditions**: which values make no sense (a discount of 150%?).
4. Write **three test examples** with their result, worked out by hand. One must be an edge case.
5. Look for **what is still missing**: a case in which the specification doesn't say what to do.

**Check.** With a price of €100 and a discount of 20%, your specification must give €80.

---

## Session 2 · Designing the algorithm

**Goal.** To write the steps of a solution in plain language, numbered, and test them by hand.

**In the book.** [Algorithm](02-algorithm.md).

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-02.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-02.pdf)

### Predict

No code yet: this algorithm is read aloud, and the question is which number it says at the end if the list is 4, 9, 2, 7.

> 1. Write the first number down on a piece of paper.
> 2. For each of the following numbers: if it is larger than the one on the paper, cross out the one on the paper and write this one down.
> 3. Say the number on the paper.

### In class

| Time | What you do |
|---|---|
| 0:00 | Going over assignment 1: each student reads out their edge case. |
| 0:15 | **Situation**: finding the highest card in a deck that is face down, looking at them one at a time. |
| 0:25 | **Predict**: the algorithm above, by hand. |
| 0:40 | Building it: sequence, decision and repetition, with the chapter. |
| 1:20 | Exercises from the chapter. |
| 1:45 | Closing and assignment 2. |

### Assignment 2 · The smallest in a list

1. Write in plain language, with numbered steps, an algorithm that finds **the smallest** in a list of numbers.
2. Test it by hand with the list 7, 3, 9, 3, 5. Write down what is on the paper after each step.
3. What does your algorithm do if the list has a single number? And if it is empty? Write that as a precondition.

**Check.** With 7, 3, 9, 3, 5 you must get 3.

---

## Session 3 · Following a program with a trace

**Goal.** To run a program by hand, line by line, writing down the value of each variable.

**In the book.** [Traces](03-traces.md).

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-03.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-03.pdf)

### Predict

```python
a = 1
b = 0
while a < 20:
    b = b + a
    a = a * 3
print(a, b)
```

### In class

| Time | What you do |
|---|---|
| 0:00 | Going over assignment 2. |
| 0:15 | **Situation**: the score of a game; whoever keeps it on the board always knows how things stand. |
| 0:25 | **Predict**: the program above, with a trace table on paper. Then, the viewer. |
| 0:45 | Building it: the trace table, with the chapter. |
| 1:20 | Exercises from the chapter. |
| 1:45 | Closing and assignment 3. |

### Assignment 3 · A complete trace

```python
x = 10
y = 3
while x > y:
    x = x - y
    y = y + 1
print(x, y)
```

1. Draw a table with one column for `x`, another for `y` and another for the condition `x > y`.
2. Fill it in row by row, one for each pass of the loop.
3. Write what the program prints.
4. Check it in Colab. If it doesn't match, look for the first row where you went wrong.

**Check.** The loop makes exactly two passes.

---

## Session 4 · Variables, `input` and `print`

**Goal.** To store data in variables, ask the user for them and show them in whatever format you want.

**In the book.** [Variables and assignment](04-variables-assignment.md) and [How Python works](21-how-python-works.md) § 1–2.

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-04.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-04.pdf)

### Predict

```python
x = 5
y = x
x = x + 2
print(x, y)
```

### In class

| Time | What you do |
|---|---|
| 0:00 | Going over assignment 3. |
| 0:15 | **Situation**: a label with a name stuck on a box. Changing what is inside doesn't change the label. |
| 0:25 | **Predict** and viewer. |
| 0:40 | Building it: assignment, `input`, conversion with `int` and `float`, `print` with `sep` and `end`. |
| 1:20 | Exercises from both chapters, in Colab (here `input` does work). |
| 1:45 | Exam-style questions from chapter 4 and assignment 4. |

### Assignment 4 · Introduction card

1. Use `input` to ask for the name, the year of birth and the current year.
2. Convert both years to `int` and work out the age the person turns this year.
3. Show the card on three lines: the name between dashes, the age and a goodbye.
4. Write the second line with a single `print` and the parameter `sep`.

**Check.** With “Ada”, 2008 and 2026, the second line must say that she turns 18.

---

## Session 5 · Types, literals and operators

**Goal.** To tell `int`, `float`, `str` and `bool` apart, and predict the result of any expression with their operators and precedence.

**In the book.** [Data types](05-data-types.md) and [How Python works](21-how-python-works.md) § 3–5.

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-05.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-05.pdf)

### Predict

```python
print(7 / 2, 7 // 2, 7 % 2)
print(2 ** 3 ** 2)
print("3" + "4", 3 + 4)
print(-7 // 2)
```

### In class

| Time | What you do |
|---|---|
| 0:00 | Going over assignment 4. |
| 0:15 | **Situation**: sharing 7 candies between 2 people: each one gets 3 and there is 1 left over. |
| 0:25 | **Predict**. Almost everyone gets the second and last lines wrong: it is the moment to talk about precedence and about integer division with negatives. |
| 0:45 | Building it: types, literals (`0b`, `0o`, `0x`, `1e3`), operators and their precedence. |
| 1:20 | Exercises from both chapters. |
| 1:45 | Exam-style questions from chapter 5 and assignment 5. |

### Assignment 5 · From seconds to hours, minutes and seconds

1. Ask for a whole number of seconds.
2. Work out the hours with `//`.
3. Work out what is left over with `%`, and from that the minutes and the seconds.
4. Show the result with an f-string: `1 h 6 min 40 s`.
5. Try it with 3600 and with 59 before you call the assignment done.

**Check.** 4000 seconds are 1 h 6 min 40 s.

---

## Session 6 · Deciding: `if`, `elif`, `else`

**Goal.** To choose among several paths and know exactly which one is taken.

**In the book.** [Conditionals](06-conditionals.md).

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-06.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-06.pdf)

### Predict

```python
grade = 7.5
if grade >= 5:
    print("Pass")
if grade >= 7:
    print("Good")
elif grade >= 9:
    print("Excellent")
else:
    print("Sufficient")
```

### In class

| Time | What you do |
|---|---|
| 0:00 | Going over assignment 5. |
| 0:15 | **Situation**: a traffic light, and a crossing with two traffic lights in a row. Two questions are not the same as one question with two answers. |
| 0:25 | **Predict**. Why doesn't “Excellent” come out with a 9.5? (The grade is changed and everyone predicts again.) |
| 0:45 | Building it: a chain of `if` statements versus `elif`, logical operators, chained comparisons. |
| 1:20 | Exercises from the chapter. |
| 1:45 | Exam-style questions and assignment 6. |

### Assignment 6 · A mark, with validation

1. Ask for a grade with decimals.
2. If it is not between 0 and 10, write `Invalid grade` and go no further.
3. If it is valid, write the mark: Fail (< 5), Sufficient (< 6), Fair (< 7), Good (< 9) or Excellent.
4. Order the conditions so that each one only has to check one limit.
5. Test the boundaries: 4.99, 5, 9, 10 and 10.5.

**Check.** A 6.5 is Fair and a 9 is Excellent.

---

## Session 7 · Repeating: `while`, `for` and `range`

**Goal.** To repeat a block a fixed number of times or as long as a condition holds, and know which of the two to use.

**In the book.** [Loops](07-loops.md).

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-07.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-07.pdf)

### Predict

```python
for i in range(1, 10, 3):
    print(i, end=" ")
print()
n = 0
while n < 3:
    n += 1
print(n)
```

### In class

| Time | What you do |
|---|---|
| 0:00 | Going over assignment 6. |
| 0:15 | **Situation**: running 10 laps of the track versus running until you get tired. |
| 0:25 | **Predict** and viewer. |
| 0:40 | Building it: `while`, `for`, `range` with one, two and three arguments, running totals. |
| 1:20 | Exercises from the chapter. |
| 1:45 | Exam-style questions and assignment 7. |

### Assignment 7 · The times table

1. Ask for a number `n`.
2. Write its table from 1 to 10 with a `for` and `range`, in this format: `7 x 3 = 21`.
3. Write it again with a `while`. What do you have to do by hand that the `for` did by itself?
4. Going further: write only the lines whose result is even.

**Check.** The last line of the 7 times table is `7 x 10 = 70`.

---

## Session 8 · `break`, `continue`, sentinels and nested loops

**Goal.** To leave a loop early, skip a pass and repeat until a special value comes in.

**In the book.** [Loops in depth](25-loops-in-depth.md).

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-08.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-08.pdf)

### Predict

```python
for n in range(1, 10):
    if n % 2 == 0:
        continue
    if n > 6:
        break
    print(n, end=" ")
```

### In class

| Time | What you do |
|---|---|
| 0:00 | Going over assignment 7. |
| 0:15 | **Situation**: calling the roll and skipping those who have already left; closing the attendance book when the bell rings. |
| 0:25 | **Predict** and viewer. |
| 0:40 | Building it: `break`, `continue`, the sentinel value, `while True`, nested loops. |
| 1:20 | Exercises from the chapter. |
| 1:45 | Exam-style questions and assignment 8. |

### Assignment 8 · The average with a sentinel

1. Ask for grades one by one until `-1` is typed.
2. If a grade is not between 0 and 10, give a warning and skip it with `continue`.
3. Keep two running totals: the sum and how many valid grades there are so far.
4. At the end, write the average with two decimals, or `There are no grades` if no valid one was typed.

**Check.** With 7, 12, 5, 8 and −1, the 12 is ignored and the average is 6.67.

---

## Session 9 · Going through lists and changing them

**Goal.** To store many pieces of data in a list, go through it, change it and not mistake an alias for a copy.

**In the book.** [Going through lists](08-going-through-lists.md) and [Lists in depth](22-lists-in-depth.md) § 1–4.

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-09.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-09.pdf)

### Predict

```python
a = [3, 1, 2]
b = a
b.append(4)
c = a[:]
c[0] = 99
print(a, b, c)
```

### In class

| Time | What you do |
|---|---|
| 0:00 | Going over assignment 8. |
| 0:15 | **Situation**: a shopping list shared on your phones versus a photo of that list. |
| 0:25 | **Predict** and viewer: you can see the alias as two arrows pointing to the same box. |
| 0:45 | Building it: indexes, slices, `append`, `insert`, `pop`, `del`, `sort` and `sorted`. |
| 1:20 | Exercises from both chapters. |
| 1:45 | Exam-style questions and assignment 9. |

### Assignment 9 · Statistics without shortcuts

With the list `data = [4, 8, 15, 16, 23, 42]`, and **without using** `max`, `min` or `sum`:

1. Go through the list once and work out the maximum, the minimum and the sum at the same time.
2. Work out the average.
3. Go through the list again and count how many values are above the average.
4. Check your first three results with `max`, `min` and `sum`.

**Check.** The average is 18 and there are 2 values above it.

---

## Session 10 · Tables, tuples and sets

**Goal.** To represent a table with a list of lists, and choose between a list, a tuple and a set according to what is needed.

**In the book.** [Lists in depth](22-lists-in-depth.md) § 5 and [Tuples and sets](23-tuples-and-sets.md).

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-10.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-10.pdf)

### Predict

```python
t = (1, 2) + (3,)
s = {3, 1, 3, 2}
print(t, len(s), 2 in s)
m = [[0] * 3 for _ in range(2)]
m[1][2] = 5
print(m)
```

### In class

| Time | What you do |
|---|---|
| 0:00 | Going over assignment 9. |
| 0:15 | **Situation**: the seating plan of a movie theater; a ticket gives a row and a seat. |
| 0:25 | **Predict**. `[[0] * 3 for _ in range(2)]` is compared with `[[0] * 3] * 2`: the viewer shows why the second one goes wrong. |
| 0:45 | Building it: tables, tuples and unpacking, sets and their operations. |
| 1:20 | Exercises from both chapters. |
| 1:45 | Exam-style questions and assignment 10. |

### Assignment 10 · Movie theater seats

1. Create a theater with 5 rows and 8 seats using a list of lists: `0` is free and `1` is taken.
2. Fill the whole first row and the first two seats of the second.
3. Write a function `first_free(theater)` that returns the tuple `(row, seat)` of the first free seat, going row by row.
4. Write a function `free_seats(theater)` that counts the free seats.
5. Book the seat that `first_free` gives you, unpacking the tuple, and draw the theater with `X` and `·`.

**Check.** Before you book, the first free one is `(1, 2)` and there are 30 free.

---

## Session 11 · Strings and formatting

**Goal.** To go through text and slice it, use its methods and present results with f-strings.

**In the book.** [Strings](10-strings.md) and [Strings and formatting](26-strings-and-formatting.md).

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-11.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-11.pdf)

### Predict

```python
s = "Programmer"
print(s[0], s[-1], s[2:5], s[::-1])
print(s.upper().count("R"))
print(f"{3.14159:.2f}|{42:>5}|")
```

### In class

| Time | What you do |
|---|---|
| 0:00 | Going over assignment 10. |
| 0:15 | **Situation**: a word spelled out with magnetic letters on the fridge; to change one you have to put together another word. |
| 0:25 | **Predict**. The slices are drawn with the indexes between the letters. |
| 0:45 | Building it: immutability, methods, `in`, f-strings with width and decimals. |
| 1:20 | Exercises from both chapters. |
| 1:45 | Exam-style questions and assignment 11. |

### Assignment 11 · Password checker

A password is valid if it has at least 8 characters, a capital letter, a lowercase letter, a digit and no spaces.

1. Ask for a password.
2. Go through its characters once and use three `bool` variables to note whether you have seen a capital, a lowercase letter and a digit.
3. Store in a list the text of each rule that isn't met.
4. If the list is empty, write `valid`; if not, write each problem on its own line.

**Check.** `Python2026` is valid; `python 2026A` only fails because of the space.

---

## Session 12 · Dictionaries

**Goal.** To store data by name instead of by position, and count with a dictionary.

**In the book.** [Dictionaries](11-dictionaries.md). At the end of the session, [Project 1](course-project-1.md) is introduced.

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-12.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-12.pdf) · [Project notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/project-1.ipynb)

### Predict

```python
stock = {"bread": 3, "milk": 0}
stock["eggs"] = 12
stock["bread"] -= 1
print(stock.get("cheese", "none"), len(stock))
for k, v in stock.items():
    if v == 0:
        print(k)
```

### In class

| Time | What you do |
|---|---|
| 0:00 | Going over assignment 11. |
| 0:15 | **Situation**: an address book: you search by name, not by page number. |
| 0:25 | **Predict** and viewer. |
| 0:40 | Building it: keys and values, `get`, `items`, going through, counting. |
| 1:10 | Exercises from the chapter. |
| 1:35 | **Introducing project 1**: the brief, the milestones and the rubric. Pairs are formed if you work that way. |
| 1:50 | Assignment 12 and first milestone. |

### Assignment 12 · Word frequency

1. Store a text in a variable. Use this one: `The dog eats. The cat eats. The dog sleeps, and the cat? Still eats!`
2. Put it in lowercase and take out the punctuation marks `.,;:!?` with `replace` inside a loop.
3. Split the text into words with `split`.
4. Count each word with a dictionary and `get(word, 0)`.
5. Go through the dictionary to find the word that is repeated most.

**Check.** The one repeated most is “the”, 4 times; “eats” appears 3.

**Milestone 1 of the project.** The specification and the algorithm of the grade manager (see [Project 1](course-project-1.md)).

---

## Session 13 · Functions

**Goal.** To give a name to a piece of a program, pass data to it and receive a result, and understand what each function can see.

**In the book.** [Functions](09-functions.md) and [Functions in depth](24-functions-in-depth.md).

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-13.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-13.pdf) · [Project notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/project-1.ipynb)

### Predict

```python
def double(x):
    x = x * 2
    return x

n = 5
print(double(n), n)

def greet(name, greeting="Hello"):
    print(greeting, name)

greet("Ana")
greet("Luis", greeting="Welcome")
```

### In class

| Time | What you do |
|---|---|
| 0:00 | Going over assignment 12 and a review of milestone 1. |
| 0:15 | **Situation**: a recipe used in many dishes; “make the white sauce” sums up six steps. |
| 0:25 | **Predict** and viewer: each call opens its own frame. |
| 0:40 | Building it: parameters, `return`, default values, keyword arguments, `*args`, scope, `global`, recursion. |
| 1:20 | Exercises from both chapters. |
| 1:45 | Exam-style questions and assignment 13. |

### Assignment 13 · Refactoring into functions

Go back to three earlier assignments and turn them into functions that **return** the result, with no `input` or `print` inside.

1. `seconds_to_hms(total)` returns a tuple `(h, m, s)` (assignment 5).
2. `mark(grade)` returns the text of the mark (assignment 6).
3. `average_of(*numbers)` accepts as many numbers as you like and returns their average, or `None` if it receives none.
4. Below them, test each function with the cases from the original assignments.

**Check.** `seconds_to_hms(4000)` returns `(1, 6, 40)` and `average_of()` returns `None`.

**Milestone 2 of the project.** The functions of the grade manager, tested with data written by hand.

---

## Session 14 · Errors, files, CSV and modules

**Goal.** To keep a program from breaking with unexpected data, read and write CSV files, and use `math` and `random`.

**In the book.** [Exceptions](13-exceptions.md) § 1–2 and [CSV, math and random](27-csv-math-random.md).

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-14.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-14.pdf)

### Predict

```python
try:
    n = int("12a")
    print("converted")
except ValueError:
    print("not a number")
finally:
    print("end")
```

### In class

| Time | What you do |
|---|---|
| 0:00 | Going over assignment 13. |
| 0:15 | **Situation**: an ATM that, if the card fails, tells you so and gives you the card back instead of shutting down. |
| 0:25 | **Predict** and viewer. |
| 0:40 | Building it: `try`/`except`, the loop that keeps asking until the value is valid, reading and writing a CSV, `math` and `random`. |
| 1:10 | Exercises from both chapters. |
| 1:30 | **Project workshop**: the teacher goes around to each pair. |
| 1:50 | Milestone 3. |

**Milestone 3 of the project.** The complete manager: it reads the CSV, has the menu, doesn't break with bad data and saves the changes.

---

## Session 15 · Project 1 and PCEP mock exam

**Goal.** To present the project and find out, under exam conditions, how much of the PCEP is already mastered.

**In the book.** [Project 1](course-project-1.md) and [PCEP mock exam](mock-exam-pcep.md).

**Materials.** [Colab notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/session-15.ipynb) · [Slides in PDF](https://python.antonychanes.com/en/slides/session-15.pdf) · [Project notebook](https://colab.research.google.com/github/achanesespigares/python-acinstitut/blob/main/en/notebooks/project-1.ipynb)

| Time | What you do |
|---|---|
| 0:00 | **Presentations** of project 1: 5 minutes per student or pair, with a live demonstration and one question from the audience. |
| 1:00 | **PCEP mock exam**: 35 questions in 50 minutes, in silence, with the book's timer. |
| 1:50 | Each student writes down their mark for each section: it is the diagnosis that module 2 starts from. |

:::{tip} If the group is large
More than ten presentations don't fit in one hour. You can share them out between sessions 15 and 16, and have the students take the mock exam at home, on the promise that they won't pause the timer.
:::

---

(solutions-module-1)=
## Solutions

### Output of the “Predict” programs

| Session | Output | The key |
|---|---|---|
| 1 | `Hello` · `5` · `2 + 3` | In quotes, it is text: Python doesn't work it out. |
| 2 | 9 | The paper always holds the largest one seen so far. |
| 3 | `27 13` | Three passes: (b, a) goes through (1, 3), (4, 9) and (13, 27). |
| 4 | `7 5` | `y = x` copies the value 5; changing `x` afterwards doesn't touch `y`. |
| 5 | `3.5 3 1` · `512` · `34 7` · `-4` | `**` is grouped from the right (2⁹); `//` rounds down, with negatives too. |
| 6 | `Pass` · `Good` | They are two independent `if` statements. With 9.5, Excellent doesn't come out either: the `elif` is never reached because 9.5 ≥ 7 is already true. |
| 7 | `1 4 7` · `3` | `range(1, 10, 3)` stops before 10. |
| 8 | `1 3 5` | The even numbers are skipped; on reaching 7, the program leaves the loop. |
| 9 | `[3, 1, 2, 4] [3, 1, 2, 4] [99, 1, 2, 4]` | `b` is the same list as `a`; `c` is a copy. |
| 10 | `(1, 2, 3) 3 True` · `[[0, 0, 0], [0, 0, 5]]` | `(3,)` is a one-item tuple; the set has no repeats. |
| 11 | `P r ogr remmargorP` · `3` · `3.14\|   42\|` | `s[2:5]` goes from index 2 to 4. |
| 12 | `none 3` · `milk` | `get` doesn't fail if the key doesn't exist. |
| 13 | `10 5` · `Hello Ana` · `Welcome Luis` | The function's `x` is a different variable: `n` is still 5. |
| 14 | `not a number` · `end` | `finally` always runs. |

### Assignment 1

- **Inputs**: `price`, a real number greater than or equal to 0, in euros; `discount`, a real number between 0 and 100, as a percentage.
- **Output**: the final price in euros: `price − price · discount / 100`.
- **Preconditions**: `price ≥ 0` and `0 ≤ discount ≤ 100`.
- **Examples**: (100, 20) → 80; (59.90, 15) → 50.915; (10, 0) → 10, an edge case with no discount. Another edge: (35, 100) → 0.
- **What is still missing**: you can't pay €50.915. The specification must say how to round to the cent, and it does make a difference: `round(50.915, 2)` in Python gives 50.91 because 50.915 isn't stored exactly in binary.

### Assignment 2

> 1. Write down the first number in the list.
> 2. For each of the following numbers: if it is **smaller** than the one written down, write this one down instead.
> 3. Say the number written down.

With 7, 3, 9, 3, 5, what is written down goes through 7, 3, 3, 3, 3: you get 3. The second 3 changes nothing because it isn't *smaller*. With a single number you get that number; with an empty list step 1 can't be done, so the precondition is that the list has at least one number.

### Assignment 3

| x | y | x > y? |
|---|---|---|
| 10 | 3 | yes |
| 7 | 4 | yes |
| 3 | 5 | no |

It prints `3 5`.

### Assignment 4

```python
name = input("What's your name? ")
birth = int(input("What year were you born? "))
current = int(input("What year is it now? "))
age = current - birth

print("---", name, "---")
print("This year you turn", age, "years old", sep=" · ")
print("Nice to meet you!")
```

With Ada, 2008 and 2026, the second line is `This year you turn · 18 · years old`. The `sep` goes between each pair of arguments: it is a way of seeing how it works.

### Assignment 5

```python
total = int(input("Seconds: "))
h = total // 3600
rest = total % 3600
m = rest // 60
s = rest % 60
print(f"{h} h {m} min {s} s")
```

4000 → `1 h 6 min 40 s`; 3600 → `1 h 0 min 0 s`; 59 → `0 h 0 min 59 s`.

### Assignment 6

```python
grade = float(input("Grade: "))
if grade < 0 or grade > 10:
    print("Invalid grade")
elif grade < 5:
    print("Fail")
elif grade < 6:
    print("Sufficient")
elif grade < 7:
    print("Fair")
elif grade < 9:
    print("Good")
else:
    print("Excellent")
```

Since each `elif` is only looked at if the previous ones failed, it is enough to check the upper limit. 4.99 → Fail; 5 → Sufficient; 9 → Excellent; 10 → Excellent; 10.5 → Invalid grade.

### Assignment 7

```python
n = int(input("Number: "))
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")

i = 1
while i <= 10:
    print(f"{n} x {i} = {n * i}")
    i += 1
```

With `while` you have to create the counter, check it and increase it by hand; the `for` does it by itself. To go further, add `if n * i % 2 == 0:` before the `print`.

### Assignment 8

```python
total = 0
how_many = 0
while True:
    grade = float(input("Grade (-1 to finish): "))
    if grade == -1:
        break
    if grade < 0 or grade > 10:
        print("Out of range, I'll ignore it")
        continue
    total += grade
    how_many += 1

if how_many == 0:
    print("There are no grades")
else:
    print(f"Average of {how_many} grades: {total / how_many:.2f}")
```

With 7, 12, 5, 8, −1: `Average of 3 grades: 6.67`.

### Assignment 9

```python
data = [4, 8, 15, 16, 23, 42]
largest = data[0]
smallest = data[0]
total = 0
for x in data:
    if x > largest:
        largest = x
    if x < smallest:
        smallest = x
    total += x
average = total / len(data)

above = 0
for x in data:
    if x > average:
        above += 1

print(largest, smallest, total, average, above)   # 42 4 108 18.0 2
print(max(data), min(data), sum(data))            # 42 4 108
```

### Assignment 10

```python
theater = [[0] * 8 for _ in range(5)]
for s in range(8):
    theater[0][s] = 1
theater[1][0] = 1
theater[1][1] = 1

def first_free(theater):
    for r in range(len(theater)):
        for s in range(len(theater[r])):
            if theater[r][s] == 0:
                return (r, s)
    return None

def free_seats(theater):
    n = 0
    for row in theater:
        for seat in row:
            if seat == 0:
                n += 1
    return n

print(first_free(theater), free_seats(theater))   # (1, 2) 30
row, seat = first_free(theater)
theater[row][seat] = 1
for r in theater:
    line = ""
    for s in r:
        if s == 1:
            line += "X "
        else:
            line += "· "
    print(line)
```

After booking, the first free one is `(1, 3)` and 29 are left. The `return` inside the two loops leaves both of them at once: it is the clean way to stop a nested loop.

### Assignment 11

```python
password = input("Password: ")
problems = []
if len(password) < 8:
    problems.append("it has fewer than 8 characters")

upper = lower = digit = False
for c in password:
    if c.isupper():
        upper = True
    elif c.islower():
        lower = True
    elif c.isdigit():
        digit = True

if not upper:
    problems.append("it has no capital letters")
if not lower:
    problems.append("it has no lowercase letters")
if not digit:
    problems.append("it has no digits")
if " " in password:
    problems.append("it has spaces")

if problems:
    for p in problems:
        print("-", p)
else:
    print("valid")
```

`abc` fails on length, capitals and digits; `Python2026` is valid; `python 2026A` only has spaces.

### Assignment 12

```python
text = "The dog eats. The cat eats. The dog sleeps, and the cat? Still eats!"
clean = text.lower()
for sign in ".,;:!?":
    clean = clean.replace(sign, "")

frequency = {}
for word in clean.split():
    frequency[word] = frequency.get(word, 0) + 1

most = None
for word, times in frequency.items():
    if most is None or times > frequency[most]:
        most = word

print(frequency)
print(most, frequency[most])     # the 4
```

The dictionary ends up as `{'the': 4, 'dog': 2, 'eats': 3, 'cat': 2, 'sleeps': 1, 'and': 1, 'still': 1}`. Without the `lower`, “The” and “the” would count as different words.

### Assignment 13

```python
def seconds_to_hms(total):
    return total // 3600, total % 3600 // 60, total % 60

def mark(grade):
    if grade < 0 or grade > 10:
        return "Invalid grade"
    elif grade < 5:
        return "Fail"
    elif grade < 6:
        return "Sufficient"
    elif grade < 7:
        return "Fair"
    elif grade < 9:
        return "Good"
    return "Excellent"

def average_of(*numbers):
    if len(numbers) == 0:
        return None
    return sum(numbers) / len(numbers)

print(seconds_to_hms(4000))              # (1, 6, 40)
print(mark(6.5))                         # Fair
print(average_of(7, 5, 8), average_of()) # 6.666666666666667 None
```

Inside `mark` a final `else` isn't needed: if the program gets to that line, it is because no earlier `return` ran.
