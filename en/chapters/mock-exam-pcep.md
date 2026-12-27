---
title: PCEP mock exam
subtitle: 35 questions, 50 minutes, like the real one
description: "PCEP mock exam: 35 questions, 50 minutes, like the real one. Python step by step, with viewers and flowcharts."
---

## What the exam is like

The **PCEP** (*Certified Entry-Level Python Programmer*) is the Python Institute's entry-level certification. In its current version, PCEP-30-03, it has **35 questions**, you get **50 minutes**, and the passing score is **70%**. The questions are shared out like this among the five sections of the syllabus:

| Section | What it covers | Weight | Questions | Where it is in the book |
|---|---|---|---|---|
| 1 | Fundamentals: interpreter, literals, variables, operators, `input` and `print` | 17% | 6 | Block 1 and [How Python works](21-how-python-works.md) |
| 2 | Control flow: `if`, `while`, `for`, `range`, `break`, `continue` | 23% | 8 | Block 2 and [Loops in depth](25-loops-in-depth.md) |
| 3 | Collections: lists, tuples, sets, dictionaries and strings | 26% | 9 | Block 3 and block 3+ |
| 4 | Functions and exceptions | 20% | 7 | [Functions](09-functions.md), [Functions in depth](24-functions-in-depth.md) and [Exceptions](13-exceptions.md) |
| 5 | Files and modules: text files, CSV, `math` and `random` | 14% | 5 | [CSV, math and random](27-csv-math-random.md), [Modules](12-modules.md) and [Files](17-files.md) |

The details of the exam are those of the official syllabus published by the Python Institute (PCEP-30-03, revised on November 2, 2026). Always check the official page before you take it: the format may change.

## The mock exam

Every time you start, the mock exam picks 35 questions at random from the bank, keeping to the share for each section, and shuffles the order of the options. You can move between questions, flag them for review and submit whenever you like; if time runs out, it is submitted automatically.

At the end you will see your mark, how many you got right in each section and the explanation of each mistake, with the step-by-step run of the questions that have code. All the questions are original: they were written for this book and checked by running the code.

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcep","modo":"simulacro","titulo":"PCEP mock exam","etiqueta":"PCEP-30-03","n":35,"minutos":50,"aprobado":70,"idea":"Take the mock exam under the same conditions as the real one: no notes, no running code and all in one sitting."}}
```

:::{tip} How to get the most out of it
- Take your first mock exam **before** you review: it will tell you which sections are weak.
- Go over those sections with the questions at the end of each chapter, which are graded one by one.
- Take the mock exam again: each time you get different questions. When you get past 80% comfortably, you are ready.
:::
