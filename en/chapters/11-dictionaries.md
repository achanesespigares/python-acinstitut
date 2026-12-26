---
title: Dictionaries
subtitle: Looking things up by name, not by position
kernelspec:
  name: python3
  display_name: Python 3
description: "Dictionaries: looking things up by name, not by position. Python step by step, with viewers and flowcharts."
---

## Starting point

In the contacts on your phone you don't search for “contact number 47”: you search for “Marta” and her phone number comes up. And in a paper dictionary you look up a word to read its definition. In both cases, what you have is a **name**, and what you want is **whatever goes with** that name.

## The question

Lists find things by their position: 0, 1, 2… How do we store data that we look up by name?

## The idea

A **dictionary** (`dict`) stores **key → value** pairs. You look up the key and you get the value:

```python
phones = {"Marta": "600111222", "Joan": "611333444"}
phones["Marta"]            # '600111222'
phones["Biel"] = "622555666"   # if the key doesn't exist, it is added
```

:::{important} The rules of dictionaries
- Each **key** appears only once. If you assign to a key that already exists, its value is **replaced**.
- Asking for a key that doesn't exist gives an error (`KeyError`). Before asking for it, you can check with `in`: `"Biel" in phones`.
- `for key in dictionary:` goes through the keys.
:::

## Building it

### 1 · Counting each letter

This is the question the chapter on strings ended with: how many times does each letter appear?

:::{tip} Predict
In “abracadabra”, which letter will come up most? How many keys will the dictionary have at the end?
:::

```{code-cell} python
text = "abracadabra"
count = {}
for letter in text:
    if letter in count:
        count[letter] = count[letter] + 1
    else:
        count[letter] = 1
print(count)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Counting each letter","etiqueta":"dict · frequencies","idea":"If the letter is already a key, 1 is added to its count. If not, it is added with the value 1. The dictionary grows with the letters as they turn up.","lista":"text","diccionario":"count","cabecera":3,"puntero":"letter","foco":"vuelta","columnas":["letter","count[letter]"],"fila_en":"fin_iteracion"}}
```

The dictionary starts out empty (`{}`) and ends up with **5 keys**: `a` appears 5 times, `b` and `r` 2 times each, and `c` and `d` just once. Look at the dictionary table in the viewer: the row that changes on each pass is highlighted.

This pattern, “if it's already there, add one; if not, start at one”, turns up in a great many programs: counting votes, words, visits…

### 2 · The class's grades

:::{tip} Predict
After the changes on lines 2 and 3, how many students pass?
:::

```{code-cell} python
grades = {"Ana": 7, "Biel": 4, "Carla": 9}
grades["Biel"] = 5
grades["Dani"] = 6
passed = 0
for name in grades:
    if grades[name] >= 5:
        passed = passed + 1
print(passed)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"The class's grades","etiqueta":"dict · changing and going through","idea":"grades['Biel'] = 5 replaces a value that already existed; grades['Dani'] = 6 adds a new key. Then the for goes through the keys and looks up each one's grade.","diccionario":"grades","cabecera":5,"puntero":"name","columnas":["name","grades[name]","passed"],"fila_en":"fin_iteracion"}}
```

The two assignments look the same, but they do different things: Biel's **changes** a value and Dani's **adds** a pair. In the end, all **4** pass.

### 3 · Useful methods

```{code-cell} python
grades = {"Ana": 7, "Biel": 5, "Carla": 9}
print(grades.keys())              # the keys
print(grades.values())            # the values
print(grades.get("Zoe", "no grade"))   # get gives no error if the key is not there
for name, grade in grades.items():    # keys and values at once
    print(name, "→", grade)
```

| If you want to… | Use |
|---|---|
| look something up by its position | a **list** |
| look something up by a name | a **dictionary** |
| know whether a key exists | `key in dictionary` |
| read without risking an error | `dictionary.get(key, default)` |

## Connections

- The letter counter brings together everything you have learned: going through a string, a conditional and a running total, now one per key.
- Lists and dictionaries combine: a list of dictionaries is almost a spreadsheet, with one row per student and one column per piece of data.

## What is still missing

What if you wanted to store several grades per student? A dictionary's value can be anything, a list included: `{"Ana": [7, 8, 6]}`. How would you then work out each student's average? That is where functions, loops, lists and dictionaries come together: you now have all the pieces.

## Exam-style questions

Questions like those in the PCEP exam on what you have seen in this chapter. They are marked on the spot, and the ones with code can be watched running step by step. There is a full mock exam at the end of the book.

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcep","capitulo":"11","titulo":"Exam-style questions","etiqueta":"PCEP"}}
```

## Exercises

1. **What does it print?**

   ```python
   d = {"a": 1, "b": 2}
   d["a"] = d["b"] + 10
   d["c"] = d["a"]
   print(d)
   ```

2. **Counting words.** Adapt the letter counter to count how many times each word appears in `"the cat and the dog and the fish"`. Hint: `text.split()` splits the text into a list of words.
3. **The best grade.** With `grades = {"Ana": 7, "Biel": 5, "Carla": 9}`, write a program that prints the name of the student with the highest grade. Hint: it is the reigning champion, but keeping the name.

The answers are at the end of the chapter.

## Answers

1. It prints `{'a': 12, 'b': 2, 'c': 12}`. First `d["a"]` becomes 2 + 10 = 12, and then the new key `"c"` copies that 12.
2. One solution:

   ```python
   text = "the cat and the dog and the fish"
   count = {}
   for word in text.split():
       if word in count:
           count[word] = count[word] + 1
       else:
           count[word] = 1
   print(count)
   ```

   It prints `{'the': 3, 'cat': 1, 'and': 2, 'dog': 1, 'fish': 1}`.
3. One solution:

   ```python
   grades = {"Ana": 7, "Biel": 5, "Carla": 9}
   best = None
   for name in grades:
       if best is None or grades[name] > grades[best]:
           best = name
   print(best)
   ```

   It prints `Carla`.
