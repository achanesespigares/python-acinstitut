---
title: The course in 30 sessions
subtitle: From zero to PCEP, and from PCEP to PCAP, in two-hour sessions
description: "The course in 30 sessions: from zero to PCEP, and from PCEP to PCAP, in two-hour sessions. Python step by step, with viewers and flowcharts."
---

## Who this guide is for

You can read this book on your own, but it is also designed for a classroom course: **30 sessions of 2 hours**, one a week, split into two modules of 30 hours.

- **Module 1 · From zero to PCEP** (sessions 1 to 15): for students who have never programmed. It covers the whole PCEP syllabus.
- **Module 2 · From PCEP to PCAP** (sessions 16 to 30): object orientation, advanced constructs, files and testing. It covers the PCAP syllabus.

Each module ends with a **practical project** that the students build over the last few weeks and present in the last session. The sessions have no dates: they fit any calendar.

## The map of the course

| Session | Topic | In the book | On leaving class |
|---|---|---|---|
| **1** | Specifying a problem | [How to read](00-how-to-read.md) · [Specification](01-specification.md) | assignment 1 |
| **2** | Designing the algorithm | [Algorithm](02-algorithm.md) | assignment 2 |
| **3** | Following a program with a trace | [Traces](03-traces.md) | assignment 3 |
| **4** | Variables, `input` and `print` | [Variables](04-variables-assignment.md) · [How Python works](21-how-python-works.md) §1–2 | assignment 4 |
| **5** | Types, literals and operators | [Data types](05-data-types.md) · [How Python works](21-how-python-works.md) §3–5 | assignment 5 |
| **6** | Deciding: `if`, `elif`, `else` | [Conditionals](06-conditionals.md) | assignment 6 |
| **7** | Repeating: `while`, `for`, `range` | [Loops](07-loops.md) | assignment 7 |
| **8** | `break`, `continue`, sentinels and nested loops | [Loops in depth](25-loops-in-depth.md) | assignment 8 |
| **9** | Going through lists and changing them | [Going through lists](08-going-through-lists.md) · [Lists in depth](22-lists-in-depth.md) §1–4 | assignment 9 |
| **10** | Tables, tuples and sets | [Lists in depth](22-lists-in-depth.md) §5 · [Tuples and sets](23-tuples-and-sets.md) | assignment 10 |
| **11** | Strings and formatting | [Strings](10-strings.md) · [Strings and formatting](26-strings-and-formatting.md) | assignment 11 |
| **12** | Dictionaries | [Dictionaries](11-dictionaries.md) | assignment 12 · project 1 begins |
| **13** | Functions | [Functions](09-functions.md) · [Functions in depth](24-functions-in-depth.md) | assignment 13 · milestone 2 |
| **14** | Errors, files, CSV and modules | [Exceptions](13-exceptions.md) §1–2 · [CSV, math and random](27-csv-math-random.md) | milestone 3 |
| **15** | **Project 1** and PCEP mock exam | [Project 1](course-project-1.md) · [PCEP mock exam](mock-exam-pcep.md) | presentation |
| **16** | Modules and packages | [Modules](12-modules.md) | assignment 16 |
| **17** | Exceptions in depth | [Exceptions](13-exceptions.md) §3–6 | assignment 17 |
| **18** | Classes and objects | [Classes and objects](14-classes.md) §1–2 | assignment 18 |
| **19** | Class attributes, `__str__` and inheritance | [Classes and objects](14-classes.md) §3–4 | assignment 19 |
| **20** | Hidden names and polymorphism | [Classes in depth](18-classes-in-depth.md) §1–3 | assignment 20 |
| **21** | Multiple inheritance, MRO and introspection | [Classes in depth](18-classes-in-depth.md) §4–8 | assignment 21 |
| **22** | Comprehensions and the `else` of loops | [Comprehensions](15-comprehensions.md) §1–5 | assignment 22 |
| **23** | `match` and lambdas | [Comprehensions](15-comprehensions.md) §6 · [Functions as values](16-functions-as-values.md) §1–2 | assignment 23 |
| **24** | Closures and generators | [Functions as values](16-functions-as-values.md) §3–4 | assignment 24 |
| **25** | Files, bytes and paths | [Files and streams](17-files.md) | assignment 25 |
| **26** | Strings in depth | [Strings in depth](19-strings-in-depth.md) | assignment 26 · project 2 begins |
| **27** | Testing and debugging | [Testing and debugging](20-testing-and-debugging.md) §1–4 | assignment 27 · milestone 2 |
| **28** | Working as a team and with AI | [Testing and debugging](20-testing-and-debugging.md) §5–6 | assignment 28 · milestone 3 |
| **29** | Project workshop and PCAP mock exam | [Project 2](course-project-2.md) · [PCAP mock exam](mock-exam-pcap.md) | milestone 4 |
| **30** | **Project 2**: presentations | [Project 2](course-project-2.md) | presentation |

When “§ 3” of a chapter is mentioned, it means section 3 of its “Building it” part: a session may cover only some of a long chapter.

The details of each session are in [Module 1](course-module-1.md) and [Module 2](course-module-2.md). The projects, with their milestones, their rubric and a reference solution, are in [Project 1](course-project-1.md) and [Project 2](course-project-2.md).

## What a session is like

All the sessions follow the same plan, that of this book's method: first an everyday situation with an obvious answer, then the question that makes it general, and only then the code.

| Time | Moment | What you do |
|---|---|---|
| 0:00 – 0:15 | **Starting point** | The previous assignment is gone over aloud and the day's everyday situation is set out. |
| 0:15 – 0:40 | **Predict and watch** | Each student writes on paper what the day's program will do; then the viewer is shown on the big screen and checked step by step. |
| 0:40 – 1:20 | **Building it** | Everyone writes the code together in Colab, starting from the idea in the chapter. |
| 1:20 – 1:45 | **Practice** | Exercises from the chapter, in pairs. |
| 1:45 – 2:00 | **Closing** | Exam-style questions from the chapter, live, and an introduction to the semi-guided assignment. |

:::{tip} Predicting before running
The golden rule of the course: **never run a program without first predicting what it will do**. If the prediction is wrong, the mistake is in the mental model, and that is exactly what the viewer helps to put right. Predicting wrongly costs no marks: it is the best information in the whole class.
:::

## The tools

- **The book**, open in the browser: each chapter has its viewers, its exercises with answers and its exam-style questions.
- **Google Colab** (or Jupyter) for writing and running your own code. You copy the code from the book's cells into a new notebook. The book can also run its cells in the browser, except for `input()`; for programs that ask for data, use Colab.
- **A class notebook** for each student, in Colab, with one section per session: what they predicted, what happened and the assignments.

## The semi-guided assignments

Each session ends with a **semi-guided assignment**: a small problem, the size of what was seen in class, split into steps and with a final check (“with these data, this is what must come out”). The idea is that students never get stuck in front of a blank screen, but that they are the ones who write the code.

The solutions are at the end of each module. They are gone over at the beginning of the next session, during the starting point.

## Assessment

A suggestion, to be adapted:

| What | Weight |
|---|---|
| Semi-guided assignments, handed in on time and working | 25% |
| The module's project (code, documentation and presentation) | 45% |
| Mock exam at the end of the module | 30% |

The mock exam is the one in the book: you can take it in class, under the same conditions as the official exam, and the mark comes out on the spot.
