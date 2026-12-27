---
title: PCAP mock exam
subtitle: 42 questions, 65 minutes, like the real one
description: "PCAP mock exam: 42 questions, 65 minutes, like the real one. Python step by step, with viewers and flowcharts."
---

## What the exam is like

The **PCAP** (*Certified Associate Python Programmer*) is the Python Institute's associate-level certification, the next step after the PCEP. In its current version, PCAP-31-04, it has **42 questions**, you get **65 minutes**, and the passing score is **72%**. The questions are shared out like this among the six sections of the syllabus:

| Section | What it covers | Weight | Questions | Where it is in the book |
|---|---|---|---|---|
| 1 | Modules and packages: importing, `sys.path`, packages, `pip` | 12% | 5 | [Modules and packages](12-modules.md) |
| 2 | Exceptions: hierarchy, `else` and `finally`, propagating, your own exceptions | 12% | 5 | [Exceptions](13-exceptions.md) |
| 3 | Strings: Unicode and UTF-8, comparing, checking, searching and counting | 9.5% | 4 | [Strings in depth](19-strings-in-depth.md) |
| 4 | Object-oriented programming: attributes, hidden names, inheritance, MRO | 28.5% | 12 | [Classes and objects](14-classes.md) and [Classes in depth](18-classes-in-depth.md) |
| 5 | Advanced constructs and I/O: comprehensions, `match`, lambdas, closures, files | 24% | 10 | [Comprehensions](15-comprehensions.md), [Functions as values](16-functions-as-values.md) and [Files](17-files.md) |
| 6 | Testing, debugging, teamwork and use of AI | 14% | 6 | [Testing, debugging and working as a team](20-testing-and-debugging.md) |

The details of the exam are those of the official syllabus published by the Python Institute (PCAP-31-04, revised on November 2, 2026). Always check the official page before you take it: the format may change.

## The mock exam

Every time you start, the mock exam picks 42 questions at random from the bank, keeping to the share for each section, and shuffles the order of the options. Some questions ask for **several** answers, as in the real exam: the question tells you so. You can move between questions, flag them for review and submit whenever you like; if time runs out, it is submitted automatically.

At the end you will see your mark, how many you got right in each section and the explanation of each mistake, with the step-by-step run of the questions that have code. All the questions are original: they were written for this book and checked by running the code.

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcap","modo":"simulacro","titulo":"PCAP mock exam","etiqueta":"PCAP-31-04","n":42,"minutos":65,"aprobado":72,"idea":"Take the mock exam under the same conditions as the real one: no notes, no running code and all in one sitting."}}
```

:::{tip} How to get the most out of it
- Section 4, object orientation, is worth almost a third of the exam: if you are weak there, start with it.
- Go over the questions at the end of each chapter, which are graded one by one, and take the mock exam again: each time you get different questions.
- When you get past 80% comfortably, you are ready.
:::
