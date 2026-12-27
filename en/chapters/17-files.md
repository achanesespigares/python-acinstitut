---
title: Files and streams
subtitle: Making data outlive the program
kernelspec:
  name: python3
  display_name: Python 3
description: "Files and streams: making data outlive the program. Python step by step, with viewers and flowcharts."
---

## Starting point

What you write on the board disappears when you wipe it; what you write in your notebook is still there tomorrow. The program's memory is the board: when the program ends, it gets wiped. A file on the disk is the notebook.

## The question

How does a program write data to a file, and how does it read it back another day? And what is the difference between a text file and a file of bytes?

## The idea

Python talks to files through **streams**: a channel through which data goes out or comes in, in order, like water through a pipe. You open it with `open`:

```python
f = open("grades.txt", "w")      # file name and mode
```

| Mode | Used for | If the file doesn't exist | If it does |
|---|---|---|---|
| `"r"` | reading (the default mode) | error `FileNotFoundError` | reads it |
| `"w"` | writing | creates it | **empties it** and writes from scratch |
| `"a"` | adding at the end | creates it | writes after what is there |
| `"x"` | creating | creates it | error `FileExistsError` |
| `"t"` added | text mode: `"rt"`, `"wt"`… (the default) | | reads and writes `str` |
| `"b"` added | binary mode: `"rb"`, `"wb"`… | | reads and writes bytes, not text |
| `"+"` added | reading and writing: `"r+"`, `"w+"`… | | |

The safest way is to open it using **`with`**: on leaving the block, Python closes it by itself, even if there is an error halfway through.

```python
with open("grades.txt", "w", encoding="utf-8") as f:
    f.write("7\n")
# here the file is already closed
```

:::{important} Always put `encoding="utf-8"` on text files
If you leave it out, Python uses the system's encoding, which is not the same on Windows as on Mac or Linux. With an `é` or a `€` in it, the same file could read differently on each computer.
:::

## Building it

### 1 · Writing and reading back

:::{tip} Predict
After the two `write` calls, will the text already be on the disk? What will `line` be on the first pass of the loop?
:::

```{code-cell} python
with open("grades.txt", "w") as f:
    f.write("7\n")
    f.write("9\n")
total = 0
with open("grades.txt") as f:
    for line in f:
        total = total + int(line)
print(total)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Writing and reading back","etiqueta":"open · with · buffer","idea":"Look at the Disk box. What is written doesn't reach the disk on each write: it waits in a buffer and is written out when the file is closed, at the end of the with. When reading, the for hands over the file line by line, each one with its line break.","cabecera":6,"puntero":"line","columnas":["total"],"fila_en":"cada_linea"}}
```

Two details that the viewer makes plain to see:

- **The buffer.** Writing to the disk is slow, so Python collects what is written and puts it all out at once when the file is closed (or with `f.flush()`). If a program ends without closing the file, it can lose the last things it wrote. With `with`, that doesn't happen.
- **The line break.** Each line you read ends in `"\n"`. `int("7\n")` works because `int` ignores spaces and line breaks at the ends, but to compare text it is best to clean it up with `line.strip()`.

In this book, the examples with files run in a temporary folder: you can see the files in the Disk box, but they are not saved on your computer.

### 2 · The ways to read

```{code-cell} python
with open("list.txt", "w", encoding="utf-8") as f:
    f.write("bread\nmilk\neggs\n")

with open("list.txt", encoding="utf-8") as f:
    print(repr(f.read()))          # all the text at once

with open("list.txt", encoding="utf-8") as f:
    print(repr(f.readline()))      # one line
    print(f.readlines())           # the ones that are left, in a list

with open("list.txt", encoding="utf-8") as f:
    print([l.strip() for l in f])  # going through it: the most common way
```

`f.read(5)` reads just 5 characters. When there is nothing left, `read()` and `readline()` return the empty string `""`.

### 3 · When opening fails

Opening a file that doesn't exist raises `FileNotFoundError`. All the input and output exceptions inherit from `OSError`, and their attribute `errno` gives the system's error code:

```{code-cell} python
import errno

try:
    with open("missing.txt") as f:
        print(f.read())
except FileNotFoundError as e:
    print("Not there:", e.filename)
    print(e.errno == errno.ENOENT, e.strerror)
```

| Exception | `errno` code | When |
|---|---|---|
| `FileNotFoundError` | `ENOENT` | the file doesn't exist |
| `PermissionError` | `EACCES` | you don't have permission |
| `IsADirectoryError` | `EISDIR` | it is a folder, not a file |
| `FileExistsError` | `EEXIST` | it already exists (mode `"x"`) |

### 4 · Binary streams and `bytearray`

A text file stores characters; a binary one stores **bytes**, numbers from 0 to 255. For bytes that you can change, there is `bytearray`, a list of bytes that can be modified one box at a time.

:::{tip} Predict
Which number will be in each box when the loop ends? How many bytes will the file take up?
:::

```{code-cell} python
data = bytearray(4)
for i in range(len(data)):
    data[i] = 65 + i
with open("data.bin", "wb") as f:
    f.write(data)
print(data)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Bytes by hand","etiqueta":"bytearray · mode wb","idea":"bytearray(4) creates four bytes set to 0. The loop fills them with 65, 66, 67 and 68. On the disk, the file takes up exactly 4 bytes, which the viewer shows in hexadecimal: 41 42 43 44.","lista":"data","cabecera":2,"puntero":"i","foco":"i","columnas":["i","data[i]"],"fila_en":"fin_iteracion"}}
```

Python writes `bytearray(b'ABCD')` because 65, 66, 67 and 68 are the codes for the letters A, B, C and D: you will see this in depth in the chapter on strings. To read a binary file you open it with `"rb"`, and `f.read()` returns `bytes`; `f.readinto(data)` puts it straight into a `bytearray` you already have.

### 5 · `pathlib`: paths as objects

The `pathlib` module treats file paths as objects with useful methods, and it works the same way on Windows, Mac and Linux:

```{code-cell} python
from pathlib import Path

p = Path("greeting.txt")
p.write_text("hello\n", encoding="utf-8")
print(p.exists(), p.name, p.suffix, p.stem)
print(p.read_text(encoding="utf-8"))
print(Path("data") / "2026" / "grades.txt")   # / joins pieces of a path

Path("bytes.bin").write_bytes(bytes([1, 2, 255]))
print(Path("bytes.bin").read_bytes())
```

A path can be:

- **relative**, like `Path("greeting.txt")`: it is relative to the folder the program is run from;
- **absolute**, like `/Users/tony/greeting.txt` or `C:\Users\tony\greeting.txt`: it starts at the root of the disk and doesn't depend on where you are.

`p.is_absolute()` tells you which, `p.resolve()` turns a relative path into an absolute one, and `Path(".").iterdir()` goes through what is in a folder:

```{code-cell} python
print(Path("greeting.txt").is_absolute(), Path("greeting.txt").resolve().is_absolute())
print(sorted(f.name for f in Path(".").iterdir() if f.suffix in (".txt", ".bin")))
```

### 6 · The three standard streams

Every program starts with three streams already open, in the `sys` module:

| Stream | What it is | Example |
|---|---|---|
| `sys.stdin` | the input, normally the keyboard | used by `input()` |
| `sys.stdout` | the normal output, the screen | used by `print()` |
| `sys.stderr` | the error output | tracebacks come out here |

```{code-cell} python
import sys

sys.stdout.write("This is like print, without the automatic line break\n")
print("And this comes out through the error channel", file=sys.stderr)
```

## Connections

- You go through an open file with `for` just like a list: it is one more thing that hands over values one at a time.
- `with` is a prepackaged `try … finally`: whatever happens inside, on the way out it gets closed.
- Reading a file of grades and saving the result in another one is the skeleton of a great many real programs.

## What is still missing

We already know how to make simple classes. But how does a class protect its data? What happens when a class inherits from two at once? It is time to go into classes in depth.

## Exam-style questions

Questions like the ones on the PCEP exam, about what you have seen in this chapter. They are graded on the spot, and you can watch the ones with code run step by step. There is a full mock exam at the end of the book.

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcep","capitulo":"17","titulo":"Exam-style questions","etiqueta":"PCEP"}}
```

And these are like the ones on the PCAP exam, which goes deeper:

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcap","capitulo":"17","titulo":"Exam-style questions","etiqueta":"PCAP"}}
```

## Exercises

1. **The diary.** Write a program that adds the line `"today I learned about files"` at the end of `diary.txt` every time it runs, without deleting what was there.
2. **Counting lines.** Write a program that counts how many non-empty lines there are in a file `list.txt`.
3. **What is in the file?**

   ```python
   with open("a.txt", "w") as f:
       f.write("one")
   with open("a.txt", "w") as f:
       f.write("two")
   ```

4. **Error-proof.** Change exercise 2 so that, if the file doesn't exist, it prints “I can't find list.txt” instead of stopping.

The answers are at the end of the chapter.

## Answers

1. With mode `"a"`:

   ```python
   with open("diary.txt", "a", encoding="utf-8") as f:
       f.write("today I learned about files\n")
   ```

2. One solution:

   ```python
   counter = 0
   with open("list.txt", encoding="utf-8") as f:
       for line in f:
           if line.strip() != "":
               counter = counter + 1
   print(counter)
   ```

3. Only the text **two**. Mode `"w"` empties the file when it opens it, so opening it a second time deletes the `one`. To keep it you would have to use `"a"`.
4. Wrap it in a `try`:

   ```python
   try:
       counter = 0
       with open("list.txt", encoding="utf-8") as f:
           for line in f:
               if line.strip() != "":
                   counter = counter + 1
       print(counter)
   except FileNotFoundError:
       print("I can't find list.txt")
   ```
