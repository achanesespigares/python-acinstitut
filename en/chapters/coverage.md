---
title: The official syllabus, objective by objective
subtitle: Where this book covers each point of the PCEP and the PCAP
description: "The official syllabus, objective by objective: where this book covers each point of the PCEP and the PCAP."
---

The Python Institute publishes the syllabus of each exam as a list of numbered **objectives**. This page goes through all of them, in summary, and says in which chapters of the book each one is worked on.

The syllabuses are those of **version 1.5**, revised by the Python Institute on **November 2, 2026**. The complete official text is in [the PCEP syllabus](https://pythoninstitute.org/pcep-exam-syllabus) and [the PCAP syllabus](https://pythoninstitute.org/pcap-exam-syllabus).

:::{note} How it is checked
The page is written by the script `herramientas/cobertura.py`. For each objective, it looks in the chapters given for the terms that the objective requires: ✓ if they are all there, ◐ if one is missing (and it says which) and ✗ if there are none. If a chapter changes, the script is run again and the page is updated.
:::

## At a glance

**PCEP-30-03** · 34 of 35 objectives covered

| Section | Questions in the exam | Weight | Objectives covered | Questions in the bank |
|---|---|---|---|---|
| 1 · Programming and Python fundamentals | 6 | 17% | 6 of 6 | 18 |
| 2 · Control flow: conditionals and loops | 8 | 23% | 8 of 8 | 17 |
| 3 · Collections: lists, tuples, sets, dictionaries and strings | 9 | 26% | 8 of 9 | 31 |
| 4 · Functions and exceptions | 7 | 20% | 7 of 7 | 16 |
| 5 · Files and importing modules | 5 | 14% | 5 of 5 | 14 |

**PCAP-31-04** · 42 of 42 objectives covered

| Section | Questions in the exam | Weight | Objectives covered | Questions in the bank |
|---|---|---|---|---|
| 1 · Modules and packages | 5 | 12% | 5 of 5 | 14 |
| 2 · Exceptions | 5 | 12% | 5 of 5 | 13 |
| 3 · Strings | 4 | 9.5% | 4 of 4 | 10 |
| 4 · Object-oriented programming | 12 | 28.5% | 12 of 12 | 25 |
| 5 · Advanced constructs and input and output | 10 | 24% | 10 of 10 | 24 |
| 6 · Testing, debugging, teamwork and AI | 6 | 14% | 6 of 6 | 13 |

## PCEP-30-03

35 questions in 50 minutes; the passing score is 70%. You can practice the whole of it in the [mock exam](mock-exam-pcep.md).

### Section 1 · Programming and Python fundamentals

6 questions in the exam (17%) · 18 questions in the bank of this book

| Objective | What it asks for | Where it is in the book | |
|---|---|---|---|
| **1.1.1** | What a language is like and how it runs: lexis, syntax, semantics, errors, interpreter and compiler | [How Python works](21-how-python-works.md) | ✓ |
| **1.2.1** | Rules of structure: keywords, expressions and statements, indentation, comments | [How Python works](21-how-python-works.md) · [Conditionals](06-conditionals.md) | ✓ |
| **1.3.1** | `int`, `float`, `str` and `bool` literals, and the limits of floating point | [Data types](05-data-types.md) · [How Python works](21-how-python-works.md) | ✓ |
| **1.3.2** | Variables and identifiers, with the naming rules and the PEP 8 guide | [Variables and assignment](04-variables-assignment.md) · [How Python works](21-how-python-works.md) | ✓ |
| **1.4.1** | Numeric, string, assignment, logical and comparison operators, and their precedence | [Data types](05-data-types.md) · [How Python works](21-how-python-works.md) | ✓ |
| **1.4.2** | Console input and output with `print()` and `input()`, and type conversion | [Variables and assignment](04-variables-assignment.md) · [Data types](05-data-types.md) · [How Python works](21-how-python-works.md) | ✓ |

### Section 2 · Control flow: conditionals and loops

8 questions in the exam (23%) · 17 questions in the bank of this book

| Objective | What it asks for | Where it is in the book | |
|---|---|---|---|
| **2.1.1** | `if` and `if-else` | [Conditionals](06-conditionals.md) | ✓ |
| **2.1.2** | `if-elif-else` chains and the order of the branches | [Conditionals](06-conditionals.md) | ✓ |
| **2.1.3** | Compound and nested conditions | [Conditionals](06-conditionals.md) | ✓ |
| **2.2.1** | `while`, sentinel values, infinite loops and the walrus operator | [while and for loops](07-loops.md) · [Loops in depth](25-loops-in-depth.md) | ✓ |
| **2.2.2** | `for` and going through iterables with `in` | [while and for loops](07-loops.md) · [Going through lists](08-going-through-lists.md) | ✓ |
| **2.2.3** | `range()` with start, stop and step | [while and for loops](07-loops.md) | ✓ |
| **2.2.4** | Nested loops and combined structures | [Loops in depth](25-loops-in-depth.md) | ✓ |
| **2.2.5** | `break`, `continue` and `pass` | [Loops in depth](25-loops-in-depth.md) | ✓ |

### Section 3 · Collections: lists, tuples, sets, dictionaries and strings

9 questions in the exam (26%) · 31 questions in the bank of this book

| Objective | What it asks for | Where it is in the book | |
|---|---|---|---|
| **3.1.1** | Creating lists, positive and negative indexes, slices and copies | [Going through lists](08-going-through-lists.md) · [Lists in depth](22-lists-in-depth.md) | ✓ |
| **3.1.2** | Changing, searching, sorting and going through lists; `in` and `len()` | [Going through lists](08-going-through-lists.md) · [Lists in depth](22-lists-in-depth.md) | ✓ |
| **3.1.3** | Multidimensional lists | [Lists in depth](22-lists-in-depth.md) | ✓ |
| **3.2.1** | Tuples: immutability, nesting and differences from lists | [Tuples and sets](23-tuples-and-sets.md) | ✓ |
| **3.3.1** | Sets: creating, adding, removing and membership | [Tuples and sets](23-tuples-and-sets.md) | ✓ |
| **3.4.1** | Dictionaries: access, changes, deletion and going through them with `keys()`, `values()` and `items()` | [Dictionaries](11-dictionaries.md) | ◐ missing: `del ` |
| **3.5.1** | Building strings: quotes, escapes, multiline strings, indexes, slices and immutability | [Strings](10-strings.md) · [Strings and formatting](26-strings-and-formatting.md) | ✓ |
| **3.5.2** | Transforming strings: upper and lower case, `find()`, `split()`, `join()`, `strip()`, `replace()` | [Strings](10-strings.md) · [Strings in depth](19-strings-in-depth.md) · [Strings and formatting](26-strings-and-formatting.md) | ✓ |
| **3.5.3** | Formatting: f-strings, `format()` and the `%` operator | [Strings and formatting](26-strings-and-formatting.md) | ✓ |

### Section 4 · Functions and exceptions

7 questions in the exam (20%) · 16 questions in the bank of this book

| Objective | What it asks for | Where it is in the book | |
|---|---|---|---|
| **4.1.1** | Defining and calling your own functions | [Functions](09-functions.md) | ✓ |
| **4.1.2** | Return values, `None` and returning several values | [Functions](09-functions.md) · [Functions in depth](24-functions-in-depth.md) | ✓ |
| **4.1.3** | Parameters, arguments, default values and keyword arguments | [Functions](09-functions.md) · [Functions in depth](24-functions-in-depth.md) | ✓ |
| **4.1.4** | `*args` and `**kwargs` | [Functions in depth](24-functions-in-depth.md) | ✓ |
| **4.1.5** | Local and global scope, names that shadow others and the `global` statement | [Functions](09-functions.md) · [Functions in depth](24-functions-in-depth.md) | ✓ |
| **4.2.1** | Python's basic exceptions and when they are raised | [Exceptions](13-exceptions.md) | ✓ |
| **4.2.2** | Handling exceptions with `try` and `except` | [Exceptions](13-exceptions.md) | ✓ |

### Section 5 · Files and importing modules

5 questions in the exam (14%) · 14 questions in the bank of this book

| Objective | What it asks for | Where it is in the book | |
|---|---|---|---|
| **5.1.1** | Text files: the `r`, `w` and `a` modes, and the `with` statement | [Files and streams](17-files.md) · [CSV, math and random](27-csv-math-random.md) | ✓ |
| **5.1.2** | CSV files with the `csv` module: `reader()` and `writer()` | [CSV, math and random](27-csv-math-random.md) | ✓ |
| **5.2.1** | Importing and using modules | [Modules and packages](12-modules.md) · [CSV, math and random](27-csv-math-random.md) | ✓ |
| **5.2.2** | The `math` module: `ceil()`, `floor()`, `trunc()`, `sqrt()` | [CSV, math and random](27-csv-math-random.md) | ✓ |
| **5.2.3** | The `random` module: `random()`, `seed()`, `choice()`, `sample()` | [CSV, math and random](27-csv-math-random.md) | ✓ |

## PCAP-31-04

42 questions in 65 minutes; the passing score is 72%. You can practice the whole of it in the [mock exam](mock-exam-pcap.md).

### Section 1 · Modules and packages

5 questions in the exam (12%) · 14 questions in the bank of this book

| Objective | What it asks for | Where it is in the book | |
|---|---|---|---|
| **1.1.1** | Forms of `import`, aliases, `import *`, qualified names and names that clash | [Modules and packages](12-modules.md) | ✓ |
| **1.1.2** | `dir()`, the `sys.path` search path and what goes wrong when importing | [Modules and packages](12-modules.md) | ✓ |
| **1.2.1** | Modules of your own, `if __name__ == "__main__"`, `__pycache__` and circular imports | [Modules and packages](12-modules.md) | ✓ |
| **1.2.2** | Packages and subpackages, the role of `__init__.py` and the errors when importing them | [Modules and packages](12-modules.md) | ✓ |
| **1.3.1** | PyPI, `pip` and `requirements.txt` | [Modules and packages](12-modules.md) | ✓ |

### Section 2 · Exceptions

5 questions in the exam (12%) · 13 questions in the bank of this book

| Objective | What it asks for | Where it is in the book | |
|---|---|---|---|
| **2.1.1** | The order of the `except` clauses, several types at once, the exception object and which branch handles it | [Exceptions](13-exceptions.md) | ✓ |
| **2.1.2** | `else` and `finally` with `try` and `except` | [Exceptions](13-exceptions.md) | ✓ |
| **2.1.3** | The exception hierarchy, `BaseException` versus `Exception`, and `args` | [Exceptions](13-exceptions.md) | ✓ |
| **2.1.4** | Raising exceptions, raising them again and how they propagate between functions | [Exceptions](13-exceptions.md) | ✓ |
| **2.2.1** | Defining, raising and organizing exceptions of your own | [Exceptions](13-exceptions.md) | ✓ |

### Section 3 · Strings

4 questions in the exam (9.5%) · 10 questions in the bank of this book

| Objective | What it asks for | Where it is in the book | |
|---|---|---|---|
| **3.1.1** | ASCII, Unicode, UTF-8, `str` versus `bytes`, `ord()` and `chr()` | [Strings in depth](19-strings-in-depth.md) | ✓ |
| **3.2.1** | Immutability, new strings, and equality and order between strings | [Strings in depth](19-strings-in-depth.md) | ✓ |
| **3.2.2** | The `is…()` methods and how to combine them | [Strings in depth](19-strings-in-depth.md) | ✓ |
| **3.2.3** | Searching: `index`, `find`, `rindex`, `rfind`, `count`, `startswith`, `endswith` and `sorted()` | [Strings in depth](19-strings-in-depth.md) | ✓ |

### Section 4 · Object-oriented programming

12 questions in the exam (28.5%) · 25 questions in the bank of this book

| Objective | What it asks for | Where it is in the book | |
|---|---|---|---|
| **4.1.1** | The four pillars: abstraction, encapsulation, inheritance and polymorphism | [Classes and objects](14-classes.md) · [Classes in depth](18-classes-in-depth.md) | ✓ |
| **4.1.2** | Classes, objects, attributes, methods and how they relate to each other | [Classes and objects](14-classes.md) | ✓ |
| **4.2.1** | Class and instance variables, and attributes that hide others | [Classes and objects](14-classes.md) · [Classes in depth](18-classes-in-depth.md) | ✓ |
| **4.2.2** | `__dict__` and name mangling | [Classes in depth](18-classes-in-depth.md) | ✓ |
| **4.3.1** | Instance methods, `self`, arguments and `__str__()` | [Classes and objects](14-classes.md) · [Classes in depth](18-classes-in-depth.md) | ✓ |
| **4.4.1** | `hasattr()`, `getattr()` and how attributes are looked up along the hierarchy | [Classes in depth](18-classes-in-depth.md) | ✓ |
| **4.4.2** | A class's metadata: `__name__`, `__module__` and `__bases__` | [Classes in depth](18-classes-in-depth.md) | ✓ |
| **4.5.1** | Single inheritance, overriding methods and `super()` | [Classes and objects](14-classes.md) · [Classes in depth](18-classes-in-depth.md) | ✓ |
| **4.5.2** | Multiple inheritance, the MRO, the diamond and cooperative `super()` | [Classes in depth](18-classes-in-depth.md) | ✓ |
| **4.5.3** | `isinstance()`, `is` versus `==`, and polymorphism | [Classes in depth](18-classes-in-depth.md) | ✓ |
| **4.6.1** | `__init__()`, attributes, default values and `super().__init__()` | [Classes and objects](14-classes.md) · [Classes in depth](18-classes-in-depth.md) | ✓ |
| **4.6.2** | Keyword arguments, validating with exceptions and mutable default values | [Classes in depth](18-classes-in-depth.md) | ✓ |

### Section 5 · Advanced constructs and input and output

10 questions in the exam (24%) · 24 questions in the bank of this book

| Objective | What it asks for | Where it is in the book | |
|---|---|---|---|
| **5.1.1** | List, set and dictionary comprehensions, with filters and conditional expressions | [Comprehensions, for…else and match](15-comprehensions.md) | ✓ |
| **5.1.2** | Nested comprehensions, the order of the `for` clauses and flattening lists | [Comprehensions, for…else and match](15-comprehensions.md) | ✓ |
| **5.2.1** | `match-case` and how it differs from `if-elif-else` | [Comprehensions, for…else and match](15-comprehensions.md) | ✓ |
| **5.2.2** | The `else` of `while` and `for`, and when it runs | [Comprehensions, for…else and match](15-comprehensions.md) | ✓ |
| **5.3.1** | `lambda` functions and when a named function is better | [Functions as values](16-functions-as-values.md) | ✓ |
| **5.3.2** | `map()` and `filter()` as iterators, and converting their result | [Functions as values](16-functions-as-values.md) | ✓ |
| **5.3.3** | Closures, functions that return functions and factories | [Functions as values](16-functions-as-values.md) | ✓ |
| **5.4.1** | Standard streams (`sys.stdin`, `sys.stdout`, `sys.stderr`), text and binary mode, open modes | [Files and streams](17-files.md) | ✓ |
| **5.4.2** | Files using `with`, reading and writing, `bytearray` and file exceptions | [Files and streams](17-files.md) | ✓ |
| **5.4.3** | `pathlib`: paths, going through folders and reading and writing text and `bytes` | [Files and streams](17-files.md) | ✓ |

### Section 6 · Testing, debugging, teamwork and AI

6 questions in the exam (14%) · 13 questions in the bank of this book

| Objective | What it asks for | Where it is in the book | |
|---|---|---|---|
| **6.1.1** | Unit tests, test cases, `assert`, isolation and regressions | [Testing, debugging and working as a team](20-testing-and-debugging.md) | ✓ |
| **6.1.2** | Syntax, runtime and logic errors; reading tracebacks and checking fixes | [Testing, debugging and working as a team](20-testing-and-debugging.md) | ✓ |
| **6.2.1** | Shared repositories, branches, commits, pull requests and conflicts | [Testing, debugging and working as a team](20-testing-and-debugging.md) | ✓ |
| **6.2.2** | Issues, documentation, code reviews, automated tests and continuous integration | [Testing, debugging and working as a team](20-testing-and-debugging.md) | ✓ |
| **6.3.1** | Asking an AI with context and constraints, and evaluating and refining what it returns | [Testing, debugging and working as a team](20-testing-and-debugging.md) | ✓ |
| **6.3.2** | Human review, testing the AI's code, checking references, protecting data and responsibility | [Testing, debugging and working as a team](20-testing-and-debugging.md) | ✓ |

## What the book leaves out

Nothing in the official syllabus is left out: every objective has at least one chapter. What the book **adds** of its own, because it helps you understand, is the part about thinking before programming (specification, algorithm and traces), generators and the lab.
