---
title: Strings in depth
subtitle: What lies underneath each character
kernelspec:
  name: python3
  display_name: Python 3
description: "Strings in depth: what lies underneath each character. Python step by step, with viewers and flowcharts."
---

## Starting point

A computer doesn't know what a letter is: it only stores numbers. To store text you need an agreement that says which number each letter is, just as Morse code says which beeps each letter is.

## The question

Which number is each character? Why is `"Zebra" < "apple"` true? And why can't you change a letter in a string?

## The idea

- **ASCII** (1963) is the first famous agreement: 128 characters, from 0 to 127. `A` is 65, `a` is 97, `0` is 48 and the space is 32. It has no `ñ` and no accented letters.
- **Unicode** is today's agreement: it assigns a number, its **code point**, to almost every character in every language, emojis included. The first 128 are the same as in ASCII. `ñ` is 241 and `€` is 8364.
- **UTF-8** is the most widely used way of storing those numbers in bytes: the ASCII ones take up 1 byte, `ñ` takes up 2, `€` 3 and an emoji 4.

In Python, `ord` gives the code point of a character, and `chr` does the opposite:

```{code-cell} python
print(ord("A"), ord("a"), ord("ñ"), ord("€"))
print(chr(65), chr(241), chr(8364))
print("ñ".encode("utf-8"), len("ñ"), len("ñ".encode("utf-8")))
```

`len("ñ")` is 1 because it counts characters. In UTF-8 that character takes up 2 bytes.

That is why Python has two separate types: `str` is **text** (a sequence of Unicode characters) and `bytes` is **raw data** (a sequence of numbers from 0 to 255). You go from one to the other with `encode` and `decode`, and you always have to say which encoding to use:

```{code-cell} python
data = "piñata".encode("utf-8")
print(type(data).__name__, data, list(data))
print(data.decode("utf-8"))
```

## Building it

### 1 · Shifting letters: the Caesar cipher

Julius Caesar wrote his messages by moving each letter a few positions along the alphabet. With `ord` and `chr` it is just a matter of adding a number.

:::{tip} Predict
What does the `h` turn into? How many different strings does `encrypted` go through?
:::

```{code-cell} python
message = "hello"
encrypted = ""
for letter in message:
    code = ord(letter) + 3
    encrypted = encrypted + chr(code)
print(encrypted)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"The Caesar cipher","etiqueta":"ord · chr","idea":"Each letter is turned into its number, 3 is added and it is turned back into a letter: h (104) becomes k (107). encrypted is not modified: on each pass a new, longer string is made.","lista":"message","cabecera":3,"puntero":"letter","columnas":["letter","code","encrypted"],"fila_en":"fin_iteracion"}}
```

:::{important} Strings are immutable
A string can't be modified: `encrypted[0] = "X"` gives a `TypeError`. `encrypted = encrypted + chr(code)` doesn't change the old string; it makes a new one and sticks the label `encrypted` on it. All the methods that seem to change a string, like `upper()` or `replace()`, **return a new string** and leave the original untouched.
:::

```{code-cell} python
s = "hello"
try:
    s[0] = "H"
except TypeError as e:
    print("Error:", e)
t = s.replace("h", "H")
print(s, t)
print(s[1:3], s * 2, s + "!", s)     # slicing, repeating and joining: always new strings
print(sorted("hello"))               # sorted puts the characters in order and gives a list
```

### 2 · Comparing strings

Python compares two strings character by character, from left to right, the way a printed dictionary orders words: the first character that differs decides, and what decides is its **code point**.

:::{tip} Predict
At which position do `"cast"` and `"camp"` differ? Which one is smaller?
:::

```{code-cell} python
a = "cast"
b = "camp"
i = 0
while a[i] == b[i]:
    i = i + 1
print(a[i], b[i], ord(a[i]), ord(b[i]))
print(a < b)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Comparing letter by letter","etiqueta":"the order of strings","idea":"The loop moves on as long as the letters are the same. At position 2 comes the first difference: s (115) against m (109). Since 115 > 109, 'cast' goes after 'camp', and a < b is False.","lista":"a","cabecera":4,"puntero":"i","foco":"i","columnas":["i","a[i]","b[i]"],"fila_en":"comprobacion"}}
```

Consequences worth knowing:

| Comparison | Result | Why |
|---|---|---|
| `"Zebra" < "apple"` | `True` | all the capitals (65–90) come before the lowercase letters (97–122) |
| `"10" < "9"` | `True` | `"1"` is compared with `"9"`: it is text, not numbers |
| `"cast" < "casts"` | `True` | if one is the beginning of the other, the short one goes first |
| `"piñata" < "pizza"` | `False` | `ñ` (241) comes after all the letters without accents |

To sort without capitals making a difference, compare a lowercase version: `sorted(words, key=str.lower)`.

### 3 · Checking, searching and counting

The `is…` methods answer `True` or `False` about **all** the characters in the string (and give `False` for the empty string):

| Method | `True` if all are… | `"123"` | `"abc"` | `"a1"` | `" "` |
|---|---|---|---|---|---|
| `isdecimal()` | decimal digits from 0 to 9 | `True` | `False` | `False` | `False` |
| `isdigit()` | digits (also `²`, `³`…) | `True` | `False` | `False` | `False` |
| `isnumeric()` | numbers (also `½`, `Ⅻ`…) | `True` | `False` | `False` | `False` |
| `isalpha()` | letters | `False` | `True` | `False` | `False` |
| `isalnum()` | letters or digits | `True` | `True` | `True` | `False` |
| `isspace()` | spaces | `False` | `False` | `False` | `True` |
| `islower()` / `isupper()` | lowercase / uppercase | `False` | `True` / `False` | `True` / `False` | `False` |

The first three only differ with special characters: `"²".isdecimal()` is `False` but `"²".isdigit()` is `True`, and `"½"` is only `isnumeric()`. To check that a string can be converted to `int`, the safest is `isdecimal()`. And you can combine them with `and`, `or` and `not`: `s.isalnum() and not s.isdigit()` accepts only letters and digits, but not digits alone.

To search and count:

```{code-cell} python
phrase = "the cat in the hat"
print(phrase.find("the"), phrase.rfind("the"), phrase.find("zz"))
print(phrase.index("cat"), phrase.rindex("the"), phrase.count("t"), "cat" in phrase)
print(phrase.find("t", 5), phrase.find("t", 5, 9), phrase.count("t", 10))
print(phrase.startswith("the"), phrase.endswith("at"))
print(phrase.split(), "-".join(["a", "b", "c"]))
```

- `find` gives the first position, or `-1` if it is not there; `index` does the same but raises `ValueError` if it is not there. `rfind` and `rindex` are their versions starting from the end.
- They all accept an optional **start and end**: `phrase.find("t", 5, 9)` searches only between positions 5 and 8, as in a slice.
- `count` counts occurrences that don't overlap: `"aaaa".count("aa")` gives 2.
- `split` cuts a string up into a list; `join` does the opposite.

## Connections

- `bytearray(b'ABCD')` in the chapter on files was the code points 65, 66, 67 and 68.
- Sorting words is comparing strings: now you know why `"Zebra"` comes out before `"apple"`.
- The immutability of strings is the opposite of what happens with lists, which do change in place. That is why an alias of a list sees the changes and an alias of a string doesn't.

## What is still missing

You now write long programs with classes, files and functions. How do you know they work? And what do you do when they don't? Testing and debugging is the other half of programming.

## Exam-style questions

Questions like the ones on the PCAP exam, about what you have seen in this chapter. They are graded on the spot, and you can watch the ones with code run step by step. There is a full mock exam at the end of the book.

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcap","capitulo":"19","titulo":"Exam-style questions","etiqueta":"PCAP"}}
```

## Exercises

1. **Decrypting.** Write the program that undoes the Caesar cipher from section 1, starting from `encrypted = "khoor"`.
2. **What does it print?** `print(sorted(["panda", "Unicorn", "monkey"]))`.
3. **Digits only.** Write a function `is_zip_code(s)` that returns `True` if `s` has exactly 5 characters and all of them are digits.
4. **Counting words.** How many words are there in `"  the  sun   rises "`? Work it out with a string method.

The answers are at the end of the chapter.

## Answers

1. Subtract instead of adding:

   ```python
   encrypted = "khoor"
   original = ""
   for letter in encrypted:
       original = original + chr(ord(letter) - 3)
   print(original)
   ```

   It prints `hello`.
2. It prints **['Unicorn', 'monkey', 'panda']**: the capital `U` (85) comes before any lowercase letter.
3. One solution:

   ```python
   def is_zip_code(s):
       return len(s) == 5 and s.isdigit()
   ```

4. `len("  the  sun   rises ".split())` gives **3**: `split()` with no arguments splits at any run of spaces and drops the ones at the ends.
