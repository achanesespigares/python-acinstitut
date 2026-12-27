---
title: Exceptions
subtitle: Having a plan B when something goes wrong
kernelspec:
  name: python3
  display_name: Python 3
description: "Exceptions: having a plan B when something goes wrong. Python step by step, with viewers and flowcharts."
---

## Starting point

You are on your way to take the subway and the station is closed for repairs. You don't freeze at the entrance: you take the bus. You had a plan B, even if you had never put it into words.

## The question

Some errors are not the program's fault: the user types “twelve” where we expected a number, or a value turns out to be 0 and we have to divide by it. So far the program stopped dead. How do we give it a plan B?

## The idea

When something fails while the program is running, Python **raises an exception**: a notice with a type and a message. If nothing handles it, the program stops. With `try` and `except` we handle it:

```python
try:
    # what may fail
except ValueError:
    # plan B if it fails with that type of error
```

:::{important} How `try` / `except` works
1. The `try` block runs line by line.
2. If a line raises an exception, **the rest of the `try` is abandoned**: those lines no longer run.
3. Python looks, in order, for the first `except` whose type matches the error, and runs its block.
4. If none matches, the error keeps going up, and if nothing handles it, the program stops.
:::

The most common exceptions:

| Exception | When it happens | Example |
|---|---|---|
| `ValueError` | the value is no good, even if the type is right | `int("twelve")` |
| `ZeroDivisionError` | dividing by 0 | `5 / 0` |
| `TypeError` | combining types that don't go together | `"5" + 3` |
| `IndexError` | a position that doesn't exist in a list | `[1, 2][5]` |
| `KeyError` | a key that doesn't exist in a dictionary | `{"a": 1}["b"]` |
| `NameError` | a variable that doesn't exist | `print(x)` without having created `x` |

## Building it

### 1 · The text that is not a number

:::{tip} Predict
Will line 4 run? What value will `double` end up with?
:::

```{code-cell} python
text = "twelve"
try:
    number = int(text)
    double = number * 2
except ValueError:
    double = 0
    print("Not a number")
print(double)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"The text that is not a number","etiqueta":"try · except","idea":"int('twelve') raises a ValueError. The rest of the try is abandoned: line 4 never runs. Python jumps to the except, which matches that type of error.","columnas":["text","number","double"],"fila_en":"cada_linea"}}
```

Look at the **Line** column in the trace table: after 3 comes 5. Line 4 has been skipped, and `number` never comes to exist.

### 2 · Carrying on inside a loop

:::{tip} Predict
One of the values is 0. Will the loop stop when it gets to it?
:::

```{code-cell} python
data = [10, 0, 5]
results = []
for d in data:
    try:
        results.append(100 // d)
    except ZeroDivisionError:
        results.append(None)
print(results)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Carrying on inside a loop","etiqueta":"except · loop","idea":"With d = 0, the division raises ZeroDivisionError. The except writes down None and the loop goes on with the next value: an error in one value doesn't bring down the whole program.","lista":"data","cabecera":3,"puntero":"d","foco":"vuelta","columnas":["d","results"],"fila_en":"fin_iteracion"}}
```

### 3 · Raising your own exceptions

A function can also **raise** an exception with `raise`, when it receives something it can't work with. The exception **propagates**: it leaves the function and is handled by whoever called it.

:::{tip} Predict
Does the function's `return` ever run? What will `r` be at the end?
:::

```{code-cell} python
def root(x):
    if x < 0:
        raise ValueError("negative number")
    return x ** 0.5

try:
    r = root(-4)
except ValueError as e:
    r = None
    print("Error:", e)
print(r)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Raising your own exceptions","etiqueta":"raise · propagation","idea":"raise raises a ValueError inside root. The function is cut short without reaching the return, its frame disappears and the error passes to the code that called it, where the except handles it.","columnas":["x","e","r"],"fila_en":"cada_linea"}}
```

With `except ValueError as e`, the variable `e` holds the **exception object**, and you can print its message. Its attribute `e.args` is the tuple with the arguments it was created with: here, `('negative number',)`.

### 4 · `else`, `finally` and the order of the `except` clauses

A full `try` can have four parts:

```{code-cell} python
def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("You can't divide by 0")
    else:
        print("Result:", result)       # only if there was NO error
    finally:
        print("End of the attempt")    # ALWAYS, error or no error

divide(10, 2)
divide(10, 0)
```

| Part | When it runs |
|---|---|
| `try` | always, up to the first line that fails |
| `except` | only if there was an error of that type |
| `else` | only if there was **no** error |
| `finally` | **always**, at the end, error or no error |

:::{warning} Trap · the order of the `except` clauses
Exceptions form a **hierarchy**: `ZeroDivisionError` is a kind of `ArithmeticError`, which is a kind of `Exception`. An `except` handles its own type **and all those below it**. That is why the most general one goes last: if you put `except Exception:` first, it catches every error and the specific `except` clauses below it never run. It is the same ordering mistake as with `if`/`elif`.
:::

### 5 · Your own exception classes

You can create your own types of error by inheriting from `Exception` (classes and inheritance come in the next chapter):

```{code-cell} python
class InvalidGrade(Exception):
    pass

def check(grade):
    if not 0 <= grade <= 10:
        raise InvalidGrade(f"{grade} is not between 0 and 10")
    return grade

try:
    check(12)
except InvalidGrade as e:
    print("Error:", e)
```

### 6 · Several types at once, the whole hierarchy and raising again

A single `except` can handle **several types** at once: you write them in a tuple.

```{code-cell} python
def convert(text, divisor):
    try:
        return int(text) / divisor
    except (ValueError, ZeroDivisionError) as e:
        print("Can't do it:", type(e).__name__)
        return None

print(convert("8", 2))
print(convert("eight", 2))
print(convert("8", 0))
```

It prints `4.0`, then `Can't do it: ValueError` and `None`, and finally `Can't do it: ZeroDivisionError` and `None`. The variable `e` holds the exception that came up, whichever of the two it was.

The very top of the hierarchy is not `Exception` but **`BaseException`**. Below it comes `Exception`, the parent of almost every error in a program, and also a few exceptions that are not errors in the program: `SystemExit` (raised by `sys.exit()`), `KeyboardInterrupt` (when you press Ctrl+C to stop a program) and `GeneratorExit`.

```text
BaseException
├── SystemExit
├── KeyboardInterrupt
├── GeneratorExit
└── Exception
    ├── ArithmeticError ── ZeroDivisionError
    ├── LookupError ────── IndexError, KeyError
    ├── ValueError, TypeError, NameError…
    └── ImportError ────── ModuleNotFoundError
```

That is why `except Exception:` catches the program's errors but lets Ctrl+C stop it, while an `except:` with no type, or `except BaseException:`, catches everything, even that. The advice is to always catch the most specific thing you can.

Sometimes you want to **make a note** of an error and let it keep going up so that the caller handles it. A bare `raise`, with nothing after it and inside an `except`, **raises** the same exception **again**:

```{code-cell} python
def read_grade(text):
    try:
        return float(text)
    except ValueError:
        print("Warning: odd value ->", text)
        raise

try:
    read_grade("seven")
except ValueError as e:
    print("Handled by the caller:", e)
```

The function gives a warning, `raise` raises the same `ValueError` again, the function is cut short and the error goes up to the `try` outside, which prints `Handled by the caller: could not convert string to float: 'seven'`.

## Connections

- `try`/`except` is a special conditional: instead of asking first, you try and react if it fails. In Python they say it is easier to ask for forgiveness than permission.
- Exceptions travel through the stack of frames from the chapter on functions: they go up from frame to frame until something handles them.

## What is still missing

`InvalidGrade` inherits from `Exception`. What exactly is a class, and what does inheriting mean? That is the doorway to object-oriented programming, the block that carries the most weight in the PCAP.

## Exam-style questions

Questions like the ones on the PCEP exam, about what you have seen in this chapter. They are graded on the spot, and you can watch the ones with code run step by step. There is a full mock exam at the end of the book.

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcep","capitulo":"13","titulo":"Exam-style questions","etiqueta":"PCEP"}}
```

And these are like the ones on the PCAP exam, which goes deeper:

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcap","capitulo":"13","titulo":"Exam-style questions","etiqueta":"PCAP"}}
```

## Exercises

1. **What does it print?**

   ```python
   try:
       print("A")
       x = [1, 2, 3][5]
       print("B")
   except IndexError:
       print("C")
   print("D")
   ```

2. **Asking for a number.** In much of Europe, decimals are written with a comma. Write a program that converts `text = "3,5"` to `float` and, if it fails, prints “Use a decimal point”.
3. **The order.** What does this program print? How would you fix it?

   ```python
   try:
       10 / 0
   except Exception:
       print("Something went wrong")
   except ZeroDivisionError:
       print("Division by 0")
   ```

The answers are at the end of the chapter.

## Answers

1. It prints **A**, **C** and **D**. The line with `[5]` raises `IndexError`, so `B` is not printed; the `except` prints `C`, and then the program goes on with `D`.
2. One solution:

   ```python
   text = "3,5"
   try:
       number = float(text)
   except ValueError:
       print("Use a decimal point")
   ```

   `float("3,5")` gives a `ValueError`: Python expects a point, as in `"3.5"`.
3. It prints **Something went wrong**: `ZeroDivisionError` comes below `Exception`, so the first `except` catches it and the second never runs. Fix it by putting `except ZeroDivisionError:` first and the general one after it.
