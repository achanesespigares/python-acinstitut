---
title: Lab
subtitle: Write your own program and watch it think, step by step
description: "Lab: write your own program and watch it think, step by step. A Python book with viewers and flowcharts."
---

In the rest of the book, the viewers show programs that are already written. Here you write the program: press **Run and watch** and go through it step by step, just as in the chapters.

```{anywidget} ../widgets/traza.mjs
{"config": {"tipo": "laboratorio", "titulo": "Lab", "etiqueta": "your code, step by step"}}
```

## What you will see

- **Every line that runs**, with a sentence explaining what just happened.
- **The memory**: the variables with their values, and each function call with its own variables.
- **Lists as boxes**: if your program goes through a list with a `for`, the list is drawn and you see which box is being looked at on each pass.
- **Objects**, with their attributes, and the files the program creates, in a pretend folder.
- **The screen**, with what each `print` writes, and errors with Python's own message.
- **The trace table**, which fills itself in.

## To make it work well

:::{note} Before you start
- **The first time takes a few seconds**: the browser downloads Python. After that, each run is almost instant.
- **Your code never leaves your computer.** Python runs inside the browser, and the program is saved there for your next visit.
- **If you use `input()`**, write the answers in the box *If your program uses input()*, one per line.
- **In class, “Present”** shows the lab full screen and in large type. To leave, use the same button or the Esc key.
- **If something fails**, the lab explains in plain English what is wrong with the line, and at the end of the run it gives a hint for the error.
- **Short programs**: the lab stops at 1000 steps, so that a loop that never ends does not freeze the page. For long programs, Colab is a better choice.
- Only the Python standard library: `math`, `random`, `csv`… yes; external packages, no.
:::

## The full lab

This lab has a sibling: [“Mirar y ver · how your code thinks”](https://python.antonychanes.com/en/mirar-y-ver/). It is organized into eight areas (Variables, Decisions, Patterns, Functions, Collections, Algorithms, Physics and code, and Your code) and 22 stations. Each station has several versions of the same program, one of them with a typical trap, and an automatic check at the end.

Both run on the same Python, which the browser downloads only once, and they pass programs to each other:

- **Open in Mirar y ver ↗**, next to “Run and watch”, takes your program to Mirar y ver: there you see it as **boxes and arrows** (which name points to which object), you can **predict** each step before taking it, or draw a **chart** with its variables. Every viewer in the book has the same link underneath.
- **Open in the book's lab ↗**, in “Your code” in Mirar y ver, brings it back here, where classes, files, generators and exceptions with their `except` are shown in more detail.

Every viewer, including the one in this lab, has the **Flowchart** button (or the D key): it draws the program's flowchart below the code and, step by step, lights up the block that just ran, marks the next one with a dotted border and counts how many times each condition has gone out through Yes and through No.

## Ideas for practice

- Copy an exercise from any chapter, **predict** what it will do and check it here.
- Put in an error on purpose (an index that does not exist, a division by zero) and see at which step it shows up.
- Swap a `for` for a `while` that does the same thing and compare the two trace tables.
