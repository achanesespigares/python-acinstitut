---
title: Mirar y ver · Python
subtitle: how your code thinks
description: "A free Python book by AC Institut, from zero to PCEP and PCAP: watch every program run step by step, with a lab and flowcharts."
---

**Volume 1 · The language · From zero to PCEP and PCAP**

*Mirar y ver* is Spanish for “to look and to see”. This book teaches you to program in Python **by watching what the computer does**. Every important program comes with its step-by-step run: the line that just ran, the list boxes being looked at, the variables that change and the trace table you would draw by hand on the board.

:::{important} How we work here
**Predict before you run.** Before you press “Step”, bet on the value each variable will have. The viewers' prediction mode asks you to. When a prediction goes wrong, that is where you learn.
:::

## The method in three steps

To create a program we always follow the same path:

1. **Analyze** the problem until you have a specification: what goes in and what comes out.
2. **Design** the algorithm with only three pieces: assignment, conditional and iteration.
3. **Implement**: translate the algorithm into Python.

## Roadmap

| Block | Chapters | Status |
|---|---|---|
| 0 · Thinking before programming | [Specifying the problem](chapters/01-specification.md) · [Designing the algorithm](chapters/02-algorithm.md) · [Tracing by hand](chapters/03-traces.md) | Ready |
| 1 · Storing and deciding | [Variables and assignment](chapters/04-variables-assignment.md) · [Data types](chapters/05-data-types.md) · [Conditionals](chapters/06-conditionals.md) | Ready |
| 2 · Repeating | [`while` and `for` loops](chapters/07-loops.md) · [Going through lists](chapters/08-going-through-lists.md) | Ready |
| 3 · Organizing | [Functions](chapters/09-functions.md) · [Strings](chapters/10-strings.md) · [Dictionaries](chapters/11-dictionaries.md) | Ready |
| 3+ · The whole PCEP | [How Python works](chapters/21-how-python-works.md) · [Lists in depth](chapters/22-lists-in-depth.md) · [Tuples and sets](chapters/23-tuples-and-sets.md) · [Functions in depth](chapters/24-functions-in-depth.md) · [Loops in depth](chapters/25-loops-in-depth.md) · [Strings and formatting](chapters/26-strings-and-formatting.md) · [CSV, math and random](chapters/27-csv-math-random.md) | Ready |
| 4 · Toward the PCAP | [Modules](chapters/12-modules.md) · [Exceptions](chapters/13-exceptions.md) · [Classes and objects](chapters/14-classes.md) | Ready |
| 5 · PCAP in depth | [Comprehensions and match](chapters/15-comprehensions.md) · [Functions as values](chapters/16-functions-as-values.md) · [Files](chapters/17-files.md) · [Classes in depth](chapters/18-classes-in-depth.md) · [Strings in depth](chapters/19-strings-in-depth.md) · [Testing and debugging](chapters/20-testing-and-debugging.md) | Ready |
| Exam | [PCEP mock exam](chapters/mock-exam-pcep.md) · [PCAP mock exam](chapters/mock-exam-pcap.md), exam-style questions at the end of each chapter and [the official syllabus, objective by objective](chapters/coverage.md) | Ready |
| Course | [The course in 30 sessions](chapters/course-map.md): a plan for each session, semi-guided assignments and two projects · [guide in PDF](downloads/the-course-in-30-sessions.pdf) | Ready |

:::{seealso} The lab “Mirar y ver · how your code thinks”
Eight areas and 22 stations, one for each Python construct, each with four parts: the memory step by step, the prediction before you run, how to use it, and the trap with its check. There is also an area where you can paste a program of your own. [Open the lab](https://python.antonychanes.com/en/mirar-y-ver/)
:::

:::{tip} About the code in this book
Every cell can be run right here, with nothing to install: Python works inside the browser. The step-by-step runs were produced by real Python.
:::

:::{note} Two volumes
**Volume 1 · The language.** This book: Python from zero, up to the PCEP and the PCAP.

**[Volume 2 · The libraries](https://librerias.antonychanes.com) (in Spanish).** It starts where this one ends: tables with pandas, calculations with NumPy, charts, Excel files and two complete projects.
:::

:::{note} How to cite this book
Chanes Espigares, A. (2026). *Mirar y ver · Python · cómo piensa tu código. Volumen 1: El lenguaje* (version 0.1.0). AC Institut. [https://doi.org/10.5281/zenodo.25642500](https://zenodo.org/records/25642500)

That is the reference of the original, in Spanish; this is its English edition. That version is stored in Zenodo and doesn't change. To recommend the book, use [https://doi.org/10.5281/zenodo.25642499](https://zenodo.org/records/25642499), which always leads to the latest one.
:::

:::{note} License
Text, diagrams, design and lab: [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.en) © Antonio Chanes Espigares. In addition, the example programs in the book and the lab may be freely copied, changed and shared for learning or teaching.
:::
