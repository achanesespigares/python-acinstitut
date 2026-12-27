---
title: "Project 2 · An object-oriented library"
subtitle: The closing project of module 2, from session 26 to 30
description: "Project 2 · An object-oriented library: the closing project of module 2, from session 26 to 30."
---

## The brief

The school library lends books and magazines. You have to write a **Python package** called `library` that manages it:

- each **resource** has a unique code, a title and a year, and knows whether it is on loan;
- there are two kinds of resource: **books**, with an author, and **magazines**, with an issue number;
- a **catalog** stores the resources, lends and takes back by code, searches for text in the title, goes through the available ones and sorts them by any field;
- the errors have **exceptions of their own**: a code that doesn't exist, a resource already on loan, a repeated code;
- the catalog is **saved** to a CSV file and **loaded** from it, without losing what is on loan;
- everything is covered by **unit tests**.

The work is done **as a team** (two or three people) with a git repository, branches and reviews, and with a **record of how AI was used**: what it was asked for, what it returned and what had to be corrected.

## What you practice

| From the course | Where it appears in the project |
|---|---|
| Modules and packages | `library/` with its `__init__.py` and one module per responsibility |
| Exceptions of your own | `LibraryError` and its two children |
| Classes, inheritance, `super()` | `Resource`, `Book` and `Magazine` |
| Hidden names | The loan status, accessible only through methods |
| Polymorphism | `__str__` in the parent, `detail()` in each child |
| Class attributes | The counter of resources created |
| Comprehensions, lambdas, generators | Searching, sorting and going through the available ones |
| `match` | Rebuilding each resource when the CSV is loaded |
| Files and `pathlib` | Saving and loading the catalog |
| `unittest` | The package's tests |
| Git and AI | The team's workflow |

## Working in Colab

Each module in the package is written in its own cell with `%%writefile`. The folder is created once with `!mkdir -p library`. The tests are run with:

```python
!python -m unittest test_library -v
```

If you change a module after importing it in the notebook, you have to restart the runtime (or use `importlib.reload`) for Python to read it again. The tests with `!python` don't have that problem: they start a new Python every time.

## The milestones

| Session | Milestone | What you hand in |
|---|---|---|
| 26 | **1 · Design** | A diagram of the classes: attributes, methods and who inherits from whom. The list of exceptions and when each one is raised. How the work is shared out in the team. |
| 27 | **2 · Classes and tests** | `errors.py` and `models.py` finished, and the first tests passing. |
| 28 | **3 · Catalog, files and git** | `catalog.py` with saving and loading; the work done on branches, with at least one review between teammates; the AI record begun. |
| 29 | **4 · Delivery** | All the tests passing, the AI record complete and the presentation rehearsed. |
| 30 | **Presentation** | 7 minutes per team. |

## The AI record

Every time the team uses an AI, write down a row:

| Date | What was asked | What it returned (summary) | What was checked | What was corrected |
|---|---|---|---|---|

Using AI doesn't cost you marks. What counts is **having checked** what it returned: a test that confirms it or a case that breaks it.

## The minimum version and the extensions

The **minimum version** is that of the reference solution: the three resource classes, the catalog with its seven operations, the three exceptions, saving and loading, and at least four tests.

Extensions:

- a third class of resource (for example `Film`, with its length);
- members: who has each loan and how many they can have at a time;
- loan date and a reminder for the ones that are more than 15 days old (`datetime`);
- a small console menu in a `__main__.py`, to run the package with `python -m library`;
- `__repr__` in the classes, and a test that uses it.

## The rubric

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| **It works** | One of the required operations fails | Everything works with good data | Everything works, even loading a file that doesn't exist |
| **Class design** | No inheritance | Inheritance, but with repeated code in the children | Clean inheritance: what is common in the parent, what is specific in each child |
| **Exceptions** | Generic errors | Exceptions of your own, but with no hierarchy | A hierarchy of your own, with clear messages |
| **Tests** | None | Tests that only cover what works | Tests of the error cases and of saving and loading |
| **Package and style** | Everything in one file | A package with modules | A package with modules, clear names and docstrings |
| **Git and teamwork** | No repository | A repository with commits | Branches, reviews and commits with messages that explain |
| **Use of AI** | No record | Incomplete record | A record with what was checked and what was corrected |
| **Presentation** | It can't be followed | It is clear how to use it | The design is clear, and an error and its fix are explained |
| **Extensions** | None | One | Two or more |

Project grade: the sum of the nine criteria, out of 18, converted to a scale of 10.

:::{tip} How to support the project
The delicate moment is session 28: teams that haven't shared out the work well run into each other when they merge their branches. It is a good idea to ask, in milestone 1, which module each person is going to write, and to have the tests written before the code they test.
:::

---

## Reference solution

One possible solution, for the teacher only. It consists of five files, each in its own Colab cell. The four tests pass.

### `library/__init__.py`

```python
%%writefile library/__init__.py
"""The library package: resources, catalog and errors."""
from .errors import LibraryError, NotFound, NotAvailable
from .models import Resource, Book, Magazine
from .catalog import Catalog, load
```

### `library/errors.py`

```python
%%writefile library/errors.py
class LibraryError(Exception):
    """Any error that belongs to the library."""


class NotFound(LibraryError):
    def __init__(self, code):
        super().__init__(f"There is no resource with the code {code}")
        self.code = code


class NotAvailable(LibraryError):
    def __init__(self, resource):
        super().__init__(f"“{resource.title}” is already on loan")
        self.resource = resource
```

### `library/models.py`

```python
%%writefile library/models.py
from .errors import NotAvailable, LibraryError


class Resource:
    created = 0

    def __init__(self, code, title, year):
        if not title.strip():
            raise LibraryError("The title can't be empty")
        self.code = code
        self.title = title
        self.year = year
        self.__on_loan = False
        Resource.created += 1

    def is_on_loan(self):
        return self.__on_loan

    def lend(self):
        if self.__on_loan:
            raise NotAvailable(self)
        self.__on_loan = True

    def give_back(self):
        self.__on_loan = False

    def detail(self):
        return ""

    def __str__(self):
        status = "on loan" if self.__on_loan else "available"
        return f"[{self.code}] {self.title} ({self.year}){self.detail()} · {status}"


class Book(Resource):
    def __init__(self, code, title, year, author):
        super().__init__(code, title, year)
        self.author = author

    def detail(self):
        return f", by {self.author}"


class Magazine(Resource):
    def __init__(self, code, title, year, issue):
        super().__init__(code, title, year)
        self.issue = issue

    def detail(self):
        return f", no. {self.issue}"
```

### `library/catalog.py`

```python
%%writefile library/catalog.py
import csv
from pathlib import Path

from .errors import LibraryError, NotFound
from .models import Book, Magazine


class Catalog:
    def __init__(self):
        self.resources = {}

    def add(self, resource):
        if resource.code in self.resources:
            raise LibraryError(f"The code {resource.code} already exists")
        self.resources[resource.code] = resource

    def find(self, code):
        try:
            return self.resources[code]
        except KeyError:
            raise NotFound(code) from None

    def lend(self, code):
        self.find(code).lend()

    def give_back(self, code):
        self.find(code).give_back()

    def with_text(self, text):
        text = text.lower()
        return [r for r in self.resources.values() if text in r.title.lower()]

    def available(self):
        for r in self.resources.values():
            if not r.is_on_loan():
                yield r

    def sorted_by(self, field="title"):
        return sorted(self.resources.values(), key=lambda r: getattr(r, field))

    def save(self, path):
        path = Path(path)
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            for r in self.resources.values():
                extra = r.author if isinstance(r, Book) else r.issue
                writer.writerow([type(r).__name__, r.code, r.title, r.year, extra,
                                 int(r.is_on_loan())])


def load(path):
    catalog = Catalog()
    path = Path(path)
    if not path.exists():
        return catalog
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.reader(f):
            match row:
                case ["Book", code, title, year, author, on_loan]:
                    r = Book(code, title, int(year), author)
                case ["Magazine", code, title, year, issue, on_loan]:
                    r = Magazine(code, title, int(year), int(issue))
                case _:
                    continue
            if on_loan == "1":
                r.lend()
            catalog.add(r)
    return catalog
```

### `test_library.py`

```python
%%writefile test_library.py
import tempfile
import unittest
from pathlib import Path

from library import (Catalog, Book, Magazine, load,
                     LibraryError, NotAvailable, NotFound)


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.c = Catalog()
        self.c.add(Book("B1", "One Hundred Years of Solitude", 1967, "García Márquez"))
        self.c.add(Book("B2", "The Aleph", 1949, "Borges"))
        self.c.add(Magazine("M1", "World of Science", 2026, 590))

    def test_lend_and_give_back(self):
        self.c.lend("B1")
        self.assertTrue(self.c.find("B1").is_on_loan())
        with self.assertRaises(NotAvailable):
            self.c.lend("B1")
        self.c.give_back("B1")
        self.assertFalse(self.c.find("B1").is_on_loan())

    def test_errors(self):
        with self.assertRaises(NotFound):
            self.c.lend("X9")
        with self.assertRaises(LibraryError):
            self.c.add(Book("B1", "Repeated", 2000, "Nobody"))
        with self.assertRaises(LibraryError):
            Book("B3", "  ", 2000, "Nobody")

    def test_searches(self):
        self.assertEqual([r.code for r in self.c.with_text("ALEPH")], ["B2"])
        self.c.lend("B2")
        self.assertEqual([r.code for r in self.c.available()], ["B1", "M1"])
        self.assertEqual([r.code for r in self.c.sorted_by("year")], ["B2", "B1", "M1"])

    def test_save_and_load(self):
        self.c.lend("M1")
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "catalog.csv"
            self.c.save(path)
            other = load(path)
        self.assertEqual(len(other.resources), 3)
        self.assertTrue(other.find("M1").is_on_loan())
        self.assertEqual(str(other.find("B2")), str(self.c.find("B2")))


if __name__ == "__main__":
    unittest.main()
```

### A live test

```python
from library import Catalog, Book, Magazine, LibraryError

c = Catalog()
c.add(Book("B2", "The Aleph", 1949, "Borges"))
c.add(Magazine("M1", "World of Science", 2026, 590))
c.lend("M1")
for r in c.sorted_by():
    print(r)
try:
    c.lend("M1")
except LibraryError as e:
    print("Error:", e)
```

```text
[B2] The Aleph (1949), by Borges · available
[M1] World of Science (2026), no. 590 · on loan
Error: “World of Science” is already on loan
```

### Decisions worth discussing in class

- **Imports with a dot** (`from .errors import …`) look inside the package itself. The `__init__.py` gathers what matters, so that from outside `from library import Catalog` is enough.
- **`__on_loan` is hidden**: nobody can mark a book as on loan without going through `lend()`, which is what checks whether it already was.
- **`detail()` is the hook for polymorphism**: the parent writes the whole line and each child only adds its own piece. Adding `Film` doesn't force you to touch `__str__`.
- **`raise NotFound(code) from None`** swaps the dictionary's `KeyError` for your own error, and the `from None` keeps the traceback from showing both.
- **`available()` is a generator**: it doesn't build any list, and that is why the tests go through it with a comprehension.
- **`match` on loading** checks both the type of resource and that the row has six columns; an odd row is skipped with `case _`.
- **`setUp`** in the tests creates a new catalog before each test, so that none of them depends on what another one did.
