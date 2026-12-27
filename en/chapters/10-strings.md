---
title: Strings
subtitle: Text is a row of boxes too
kernelspec:
  name: python3
  display_name: Python 3
description: "Strings: text is a row of boxes too. Python step by step, with viewers and flowcharts."
---

## Starting point

In a crossword, each word takes up a row of boxes, one letter in each. If you are told “the third letter is an R”, you know exactly where to look.

## The question

A list is a row of boxes with numbers in them. Does text work the same way? Can we go through a word letter by letter, or ask for the third one?

## The idea

A **string** (`str`) is a sequence of characters, and in almost everything it behaves like a list:

- Each character has its **position**, starting at 0: if `word = "radar"`, then `word[0]` is `"r"`.
- `len(word)` gives the number of characters.
- `for letter in word:` goes through it character by character.

:::{important} One important difference: strings can't be modified
Strings are **immutable**. `word[0] = "R"` gives an error. To “change” a text, you build a new one, for example with `+` or with methods like `upper()` or `replace()`, which return a new string and leave the original as it was.
:::

## Building it

### 1 · Counting vowels

:::{tip} Predict
There is something curious about the vowels in “education”. How many does the program count?
:::

```{code-cell} python
word = "education"
vowels = 0
for letter in word:
    if letter in "aeiou":
        vowels = vowels + 1
print(vowels)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Counting vowels","etiqueta":"for · in · counter","idea":"The for goes through the string character by character, just as it went through a list. The in operator asks whether the letter is inside the string of vowels.","lista":"word","cabecera":3,"puntero":"letter","foco":"vuelta","columnas":["letter","vowels"],"fila_en":"fin_iteracion"}}
```

It comes to **5**: “education” has all five vowels, one of each. The program only counts the characters that are in the string `"aeiou"`. Try `word = "café"` and run the cell again: the `é` doesn't count, because for Python it is a different character from `e`. If you want it to count, add it to the string: `"aeiouáéíóú"`.

### 2 · Turning a word around

:::{tip} Predict
How will `backwards` grow? Write down its values before you look.
:::

```{code-cell} python
word = "radar"
backwards = ""
for letter in word:
    backwards = letter + backwards
print(backwards, backwards == word)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Turning a word around","etiqueta":"concatenation · palindrome","idea":"Each new letter is joined on in front of what was already there, so the string is built backwards. If the word is the same backwards, it is a palindrome.","lista":"word","cabecera":3,"puntero":"letter","foco":"vuelta","columnas":["letter","backwards"],"fila_en":"fin_iteracion"}}
```

`backwards` starts out as the **empty string** `""`, the equivalent of starting a running total at 0. And since strings are never modified, a new, longer string is created on each pass.

### 3 · Pieces of a string: slices

With square brackets and a colon you can take a piece out of a string (or a list). This is a **slice**: `string[start:end]` goes from `start` up to just before `end`, like `range`.

```{code-cell} python
word = "programming"
print(word[0:3])    # pro
print(word[3:])     # gramming: from 3 to the end
print(word[-1])     # g: negative positions count from the end
print(word[::-1])   # gnimmargorp: the whole string, backwards
```

| Expression | Result | How to read it |
|---|---|---|
| `word[0:3]` | `'pro'` | positions 0, 1 and 2 |
| `word[3:]` | `'gramming'` | from 3 to the end |
| `word[-1]` | `'g'` | the last one |
| `word[::-1]` | `'gnimmargorp'` | all of it, back to front |

### 4 · Ready-made methods

Strings come with functions of their own, **methods**, which you call with a dot:

```{code-cell} python
phrase = "Hello, world"
print(phrase.upper())             # HELLO, WORLD
print(phrase.count("o"))          # 2
print(phrase.replace("world", "class"))
print(phrase.split(", "))         # ['Hello', 'world']
print(phrase)                     # the original has not changed
```

## Connections

- Everything you learned in [Going through lists](08-going-through-lists.md) works for strings: the `for`, the indexes, the counter and the running total.
- `input()` returns a string: now you know how to go through it, slice it and convert it.
- Counting characters is the first step toward counting **frequencies**, which is exactly what the dictionaries in the next chapter are for.

## What is still missing

We have counted vowels. What if we wanted to know how many times **each** letter appears? We would need one counter per letter, and we don't know in advance which ones will come up. We need a structure that links each letter to its count: a **dictionary**.

## Exam-style questions

Questions like the ones on the PCEP exam, about what you have seen in this chapter. They are graded on the spot, and you can watch the ones with code run step by step. There is a full mock exam at the end of the book.

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcep","capitulo":"10","titulo":"Exam-style questions","etiqueta":"PCEP"}}
```

## Exercises

1. **Predict** the result: `"python"[1:4]`, `"python"[-2]` and `len("good night")`.
2. **Capitals by hand.** Write a program that counts how many capital letters there are in `"Hello World Python"`. Hint: `letter.isupper()` tells you whether a letter is a capital.
3. **Palindrome?** Is `"Never odd or even"` a palindrome? What would you have to do to the phrase before comparing?

The answers are at the end of the chapter.

## Answers

1. `"python"[1:4]` → `'yth'` (positions 1, 2 and 3). `"python"[-2]` → `'o'` (the second to last). `len("good night")` → `10`, because the space is a character too.
2. One solution:

   ```python
   phrase = "Hello World Python"
   capitals = 0
   for letter in phrase:
       if letter.isupper():
           capitals = capitals + 1
   print(capitals)
   ```

   It prints `3`.
3. As it stands, no: the capitals and the spaces get in the way. You have to put it in lowercase and take out the spaces before comparing:

   ```python
   phrase = "Never odd or even"
   clean = phrase.lower().replace(" ", "")
   print(clean == clean[::-1])    # True
   ```
