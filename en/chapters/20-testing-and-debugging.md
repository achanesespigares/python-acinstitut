---
title: Testing, debugging and working as a team
subtitle: Knowing that the program works, and not programming alone
kernelspec:
  name: python3
  display_name: Python 3
description: "Testing, debugging and working as a team: knowing that the program works, and not programming alone. Python step by step, with viewers and flowcharts."
---

## Starting point

A bridge doesn't open because the engineer “thinks” it will hold: loaded trucks are driven over it and the sag is measured. A program doesn't work just because it looks as if it does, either. It works when you have checked it, and you keep checking it every time you change it.

## The question

How do you check that a program does what it should? When it fails, how do you find out why? And how do several people, and now AI assistants too, work on the same code without getting in each other's way?

## The idea

There are three kinds of errors, and each is uncovered in its own way:

| Error | When it shows up | Example | How it is uncovered |
|---|---|---|---|
| **syntax** | before anything runs | `print("hello"` left open | Python refuses to start: `SyntaxError` |
| **runtime** | on reaching the line | `int("twelve")`, `10 / 0` | an exception is raised and you get a traceback |
| **logic** | it never tells you | `average = total / 2` when there were 3 grades | only with **tests**: the result is not the expected one |

Logic errors are the dangerous ones, because the program doesn't complain. To catch them you write **tests**: cases with a known input and its **expected result**, which are compared with the **actual result**.

## Building it

### 1 · `assert`: a check in one line

`assert condition, "message"` does nothing if the condition holds. If it doesn't, it raises `AssertionError` with that message. It is used to check results and to watch over conditions that should **always** be true, the invariants.

:::{tip} Predict
The first call goes well. What happens in the second? Does the `return` ever run?
:::

```{code-cell} python
def average(grades):
    assert len(grades) > 0, "the list is empty"
    return sum(grades) / len(grades)

print(average([6, 8]))
print(average([]))
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"An assert that goes off","etiqueta":"assert · traceback","idea":"With [6, 8] the assert holds and does nothing. With [] it is False: it raises AssertionError, the function is cut short before dividing by zero, nothing handles the error and the program stops with a traceback.","columnas":["grades"],"fila_en":"cada_linea"}}
```

Without the `assert`, the second call would fail too, but with a `ZeroDivisionError` that doesn't explain the problem. The `assert` fails sooner and says what happened.

### 2 · Reading a traceback

The traceback that has just appeared on the viewer's screen is read **from the bottom up**:

```text
Traceback (most recent call last):
  File "program.py", line 6, in <module>
    print(average([]))
  File "program.py", line 2, in average
    assert len(grades) > 0, "the list is empty"
AssertionError: the list is empty
```

1. **The last line** says what happened: the type of error and its message.
2. **Just above it**, where it came up: the file, line 2, inside the function `average`.
3. **Further up**, how the program got there: line 6, in the main program (`<module>`), called `average`.

It is the stack of frames you have seen in the viewers, written as text, with the most recent call at the bottom.

### 3 · Unit tests with `unittest`

A **unit test** checks a single piece, normally a function. A **test case** is a class with several tests, and a **test suite** groups many of them together. Python comes with the `unittest` module:

```{code-cell} python
import unittest

def average(grades):
    if len(grades) == 0:
        raise ValueError("the list is empty")
    return sum(grades) / len(grades)

class AverageTests(unittest.TestCase):
    def test_typical_case(self):
        self.assertEqual(average([6, 8]), 7)

    def test_single_value(self):             # edge case
        self.assertEqual(average([5]), 5)

    def test_decimals(self):
        self.assertAlmostEqual(average([1, 2, 2]), 5 / 3)

    def test_empty_list(self):               # invalid input
        with self.assertRaises(ValueError):
            average([])

unittest.main(argv=["ignored"], exit=False, verbosity=2)
```

Each method that starts with `test_` is a test. When you run it, each one comes out as `ok`, `FAIL` (the result is not the expected one) or `ERROR` (an unforeseen exception came up).

:::{important} How to choose the cases
For each function, at least:
- a **typical case**, the normal use;
- the **edge cases**: an empty list, a single item, 0, the largest value allowed;
- the **invalid inputs**: what should happen if something impossible comes in.

Tests must be **repeatable** (they give the same thing every time) and **isolated** (one doesn't depend on another). And you run them again after every change: that is how you catch **regressions**, things that used to work and broke when you touched something else.
:::

In real projects, tests go in separate files and are run from the terminal with `python -m unittest`. Many projects also use `pytest`, which you install with `pip` and which lets you write the tests with plain `assert`.

### 4 · Debugging: finding out why

When a test fails, you have to find the cause. The tools, from the simplest to the most powerful:

1. **Reading the traceback** all the way, from the bottom up.
2. **Diagnostic output**: a temporary `print` that shows the value of the variables at the suspicious point. With `print(f"{total=}")` you get both the name and the value.
3. **Following the program step by step** and **tracing it**: exactly what the viewers in this book do, and what you learned to do by hand in the chapter [Tracing by hand](03-traces.md).
4. **A debugger**: the function `breakpoint()` stops the program at that line and lets you inspect the variables and move on line by line. Editors like VS Code or Thonny have their own, with buttons.

And at the end, **check the fix with a test**: if you first write the test that reproduces the failure, you will know for certain when it is solved, and that failure can't come back without you noticing.

### 5 · Working as a team: repositories, branches and reviews

When several people work on the same code, you need a system that keeps the history and lets you work in parallel. The most widely used is **Git**, normally with a shared repository on GitHub or GitLab.

| Concept | What it is |
|---|---|
| **repository** | the project with its whole history |
| **commit** | a snapshot of the project with a message that explains the change: “Add the average calculation”, not “changes” |
| **branch** | a parallel line of work: each improvement is made on its own branch, without touching the main one |
| **pull request** (or *merge request*) | the request to merge a branch into the main one; it is where the review happens |
| **code review** | someone else reads the change, asks questions and makes suggestions before it is accepted |
| **merge conflict** | two branches changed the same lines and Git doesn't know which one to keep: a person decides |
| **issue** | an entry for writing down a bug, a task or a decision |
| **continuous integration** (CI) | a service that runs the tests automatically on every change |

```text
git switch -c weighted-average       # creates a branch and switches to it
git add grades.py                    # prepares the change
git commit -m "Add the weighted average"
git push                             # uploads it to the shared repository
                                     # … and on GitHub you open the pull request
```

You avoid conflicts with small, short-lived branches, by merging changes often and by talking with your team about who is working on what. When you review, comment on the code, not on the person; when you receive comments, answer each one, and either fix it or explain why not.

:::{note} This book is an example
This book lives in a GitHub repository. Every time a change is uploaded, a continuous integration system generates the traces of all the viewers again, builds the book and, only if everything goes well, publishes it. If something breaks, the change doesn't reach the website. So the result of the tests decides whether a change is merged or not.
:::

### 6 · Programming with help from AI

AI assistants can draft, explain, complete, reorganize (*refactor*), document and test code. Used well, they speed things up a lot. The rules for using them well:

**Ask well.** The clearer the request, the better the answer:
- the **requirements**: what it must do and what it must not;
- the **context**: Python version, what code already exists, who it is for;
- **examples** of inputs and expected outputs;
- the **constraints**: “no external libraries”, “a high school student should be able to understand it”.

If you're not happy with the answer, refine the request, or ask for alternatives and compare them.

**Always check, and check independently.** Generated code can look perfect and be wrong. Before you use it:
- **read it and understand it**: the person reviews and approves, and is still the one responsible for the result;
- **run it and test it** with your own cases, typical ones and edge cases;
- check that the **modules, functions and APIs it uses really exist**: sometimes assistants make up plausible names;
- make sure it is **readable, maintainable and secure**, and that you can use it legally.

**Protect the data.** Don't paste passwords, API keys, anyone's personal data or code you can't share into an assistant. If you need an example, use made-up data.

## Connections

- The traces from block 0, exceptions and function frames all come together here: debugging is tracing with a purpose.
- A test is a specification that runs: it is the “what it must do” from the chapter [Specifying the problem](01-specification.md), turned into code.
- Checking what an AI proposes is the same as checking what a colleague writes: read, test and ask.

## What is still missing

This completes the PCAP syllabus. The next step is no longer learning separate pieces, but building: a project of your own, with its modules, its classes, its files and its tests, in a real repository.

## Exam-style questions

Questions like the ones on the PCAP exam, about what you have seen in this chapter. They are graded on the spot, and you can watch the ones with code run step by step. There is a full mock exam at the end of the book.

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcap","capitulo":"20","titulo":"Exam-style questions","etiqueta":"PCAP"}}
```

## Exercises

1. **Classify the error.** Say whether it is a syntax, runtime or logic error:
   a) `if x > 3 print(x)`; b) `items[10]` with a list of 3 items; c) working out the area of a circle with `3.14 * r * 2`.
2. **Read the traceback.** On which line and in which function did the error happen? Which error was it?

   ```text
   Traceback (most recent call last):
     File "shop.py", line 12, in <module>
       total = final_price(20, "10")
     File "shop.py", line 4, in final_price
       return price - price * discount / 100
   TypeError: unsupported operand type(s) for /: 'str' and 'int'
   ```

3. **Design the cases.** Write three `assert` lines for a function `is_even(n)`: a typical case, an edge case and a negative number.
4. **A test with `unittest`.** Write a `TestCase` for the function `is_zip_code(s)` from the previous chapter with one valid case, one with letters and one that is too short.
5. **Review the AI.** An assistant proposes `import statistics` and `statistics.average(data)` to work out an average. How would you check whether it is right before using it?

The answers are at the end of the chapter.

## Answers

1. a) **Syntax**: the `:` after the condition is missing. b) **Runtime**: `IndexError` on reaching that line. c) **Logic**: the program works, but the formula is the one for the perimeter; the area is `3.14 * r ** 2`.
2. On **line 4**, inside **`final_price`**, and it was a **`TypeError`**. Line 12 called the function with `discount = "10"`, a string: `price * "10"` doesn't give an error, it repeats the string 20 times, and the error comes up when that string is divided by 100. The real mistake is in the call, which should pass the number `10`.
3. For example:

   ```python
   assert is_even(8) == True
   assert is_even(0) == True
   assert is_even(-3) == False
   ```

4. One solution:

   ```python
   import unittest

   def is_zip_code(s):
       return len(s) == 5 and s.isdigit()

   class ZipCodeTests(unittest.TestCase):
       def test_valid(self):
           self.assertTrue(is_zip_code("08029"))

       def test_with_letters(self):
           self.assertFalse(is_zip_code("08A29"))

       def test_too_short(self):
           self.assertFalse(is_zip_code("0802"))

   unittest.main(argv=["ignored"], exit=False)
   ```

5. By checking that the function exists: in the official documentation of the `statistics` module, or by running `"average" in dir(statistics)`, which gives `False`. The right function is `statistics.mean`. And then by testing it with a known case: `statistics.mean([6, 8])` must give `7`.
