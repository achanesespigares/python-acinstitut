---
title: Strings and formatting
subtitle: Writing, cleaning up and presenting text
kernelspec:
  name: python3
  display_name: Python 3
description: "Strings and formatting: writing, cleaning up and presenting text. Python step by step, with viewers and flowcharts."
---

## Starting point

The data people type comes in untidy: “  aNA gaRCía  ”, with extra spaces and capitals at random. And the results a program gives have to look presentable: “Ana García: 7.5”, not “Ana García: 7.456666666”. Cleaning up what comes in and taking care of what goes out is half the work with text.

## The question

How do you write quotes, line breaks or tabs in a string? How do you fix text that was typed badly? And how do you put a number into a sentence with as many decimals as we want?

## The idea

You can write a string with single, double or triple quotes. Inside it, the **backslash** `\` announces a special character: it is an **escape sequence**.

| Escape | Means |
|---|---|
| `\n` | line break |
| `\t` | tab |
| `\\` | one backslash |
| `\'` and `\"` | a quote, without closing the string |

And all string methods **return a new string**: the original never changes, because it is immutable.

## Building it

### 1 · Quotes, escapes and several lines

```{code-cell} python
print('She said "hello" and left')   # double quotes inside single ones
print("It's fine")                   # an apostrophe inside double ones
print('It\'s fine')                  # or escaped
print("Column1\tColumn2\nrow1\trow2")
print("C:\\Users\\tony")
poem = """First line
second line
third line"""
print(poem)
print(len("a\nb"))                   # \n is ONE character
```

Triple quotes (`"""` or `'''`) let you write a string of several lines just as it is.

### 2 · Cleaning up text

:::{tip} Predict
How many characters does `raw` have? And `clean`? Does `raw` change at any point?
:::

```{code-cell} python
raw = "  aNA gaRCía  "
clean = raw.strip()
name = clean.title()
print(len(raw), len(clean), name)
print(raw.upper(), raw.lower(), raw.swapcase())
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Fixing a name","etiqueta":"strip · title · new strings","idea":"strip takes the spaces off the ends and title puts the first letter of each word in capitals. Each method makes a new string: raw stays as it was.","columnas":["raw","clean","name"],"fila_en":"cada_linea"}}
```

| Method | What it does | `"  hello WORLD "` → |
|---|---|---|
| `upper()` | everything in uppercase | `'  HELLO WORLD '` |
| `lower()` | everything in lowercase | `'  hello world '` |
| `capitalize()` | first letter in uppercase, the rest in lowercase | `'  hello world '` (it starts with a space) |
| `title()` | first letter of each word in uppercase | `'  Hello World '` |
| `swapcase()` | swaps uppercase and lowercase | `'  HELLO world '` |
| `strip()` | takes the spaces off both ends | `'hello WORLD'` |
| `lstrip()` / `rstrip()` | only on the left / only on the right | `'hello WORLD '` / `'  hello WORLD'` |
| `replace(a, b)` | changes every `a` to `b` | with `("O", "0")`: `'  hello W0RLD '` |

With `strip`, `lstrip` and `rstrip` you can take off other characters too: `"--hello--".strip("-")` gives `'hello'`.

### 3 · Splitting and joining

```{code-cell} python
phrase = "the sun rises in the east"
words = phrase.split()
print(words, len(words))
print("2026-11-18".split("-"))
print(" ".join(words[::-1]))
print(", ".join(["bread", "milk", "eggs"]))
```

`split()` with no arguments cuts at the spaces; with an argument, at that separator. `join` is its inverse: you call it **on the separator** and it receives the list.

### 4 · Formatting: f-strings

An **f-string** is a string with an `f` in front; whatever goes between curly braces `{}` is worked out and put into the text. After a `:`, you can give the format:

```{code-cell} python
name, grade, n = "Ana", 7.456, 42
print(f"{name} got a {grade}")
print(f"{name} got a {grade:.1f}")               # 1 decimal
print(f"Double: {grade * 2:.2f}")                 # expressions inside
print(f"[{n:5}] [{n:<5}] [{n:^5}] [{n:05}]")      # width, alignment and zeros
print(f"{0.256:.1%}  {1234567:,}")                 # percentage and thousands
```

| Format | Means | Example with `x = 7.456` |
|---|---|---|
| `{x:.2f}` | 2 decimals | `7.46` |
| `{x:8.2f}` | width 8, 2 decimals | `'    7.46'` |
| `{x:<8}` / `{x:>8}` / `{x:^8}` | align left / right / center | |
| `{n:05}` | fill with zeros up to 5 digits | `00042` |
| `{x:.1%}` | as a percentage | `745.6%` |

### 5 · Two other forms you will see: `format()` and `%`

Before f-strings there were two other forms, which still turn up in old code and in exams:

```{code-cell} python
name, grade = "Ana", 7.456
print("{} got a {:.1f}".format(name, grade))
print("{1} scored {0:.1f}".format(grade, name))    # by position
print("%s got a %.1f" % (name, grade))             # the old style, with %
```

In the `%` style, `%s` is a string, `%d` an integer and `%.1f` a number with one decimal place. For new code, use f-strings: they are the easiest to read.

## Connections

- The fact that methods return new strings is a consequence of immutability, which you will study in depth, along with Unicode and code points, in [Strings in depth](19-strings-in-depth.md).
- `split` turns a line of text into a list: it is the first step toward reading data from a file.
- The format `:.2f` is the one used in any report with money or grades.

## What is still missing

Splitting lines at the commas with `split(",")` works… until a piece of data has a comma inside it, like `"García, Ana"`. For tables stored in files there is a standard format and a module that takes care of it: CSV.

## Exam-style questions

Questions like the ones on the PCEP exam, about what you have seen in this chapter. They are graded on the spot, and you can watch the ones with code run step by step. There is a full mock exam at the end of the book.

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcep","capitulo":"26","titulo":"Exam-style questions","etiqueta":"PCEP"}}
```

## Exercises

1. **Escapes.** With a single `print` and a single string, write:

   ```text
   Path:	C:\data
   "Done"
   ```

   (between `Path:` and `C:` there is a tab).
2. **What does it print?** a) `"python".capitalize()`; b) `"Hello World".swapcase()`; c) `"  a b  ".strip().split()`.
3. **Initials.** Write a function that receives `"ana garcía lópez"` and returns `"AGL"`.
4. **Receipt.** With `product = "Coffee"` and `price = 1.5`, write an f-string that prints `Coffee....  1.50 €`: the name aligned to the left in 10 characters, filled with dots, a space, and the price with two decimals in a width of 5.
5. **Three ways.** Write `Biel: 9.0` in three ways: with an f-string, with `format()` and with `%`, starting from `n = "Biel"` and `x = 9`.

The answers are at the end of the chapter.

## Answers

1. `print("Path:\tC:\\data\n\"Done\"")`.
2. a) `'Python'`; b) `'hELLO wORLD'`; c) `['a', 'b']`.
3. One solution:

   ```python
   def initials(name):
       return "".join(w[0].upper() for w in name.split())

   print(initials("ana garcía lópez"))
   ```

4. `print(f"{product:.<10} {price:5.2f} €")`. The `.` before `<` is the fill character.
5. `f"{n}: {x:.1f}"`, `"{}: {:.1f}".format(n, x)` and `"%s: %.1f" % (n, x)`.
