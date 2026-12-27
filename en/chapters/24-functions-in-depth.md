---
title: Functions in depth
subtitle: Flexible parameters and the scope of each variable
kernelspec:
  name: python3
  display_name: Python 3
description: "Functions in depth: flexible parameters and the scope of each variable. Python step by step, with viewers and flowcharts."
---

## Starting point

When you order a coffee, you can just say “a coffee”, and you get it the usual way; or “a coffee, with oat milk and no sugar”, and then the things you mention change. The barista has some default options and you decide which ones to change, by naming them.

## The question

How do you write a function with options that have a default value? And one that accepts any number of arguments, like `print`? If a variable has the same name inside and outside a function, is it the same one?

## The idea

- A **parameter** is the name that appears in the definition: `def greeting(name):`.
- An **argument** is the value passed in the call: `greeting("Ana")`.

You can pass arguments **by position** (in the order of the parameters) or **by name** (`name="Ana"`, a *keyword argument*), and a parameter can have a **default value**, which is used if no argument comes in.

```python
def coffee(kind, milk="whole", sugar=True):
    ...

coffee("espresso")                    # default milk and sugar
coffee("macchiato", "oat")            # by position
coffee("latte", sugar=False)          # by name: it skips milk
```

:::{important} The rules about order
- In the **definition**, the parameters with a default value go after the ones without: `def f(a, b=2)` is fine; `def f(a=1, b)` is a syntax error.
- In the **call**, positional arguments go before keyword arguments: `f(1, b=3)` is fine; `f(b=3, 1)` is an error.
- The same parameter can't receive two values: `f(1, a=2)` gives `TypeError: got multiple values for argument 'a'`.
:::

## Building it

### 1 · Default values and keyword arguments

```{code-cell} python
def final_price(price, vat=21, discount=0):
    discounted = price - price * discount / 100
    return round(discounted * (1 + vat / 100), 2)

print(final_price(100))
print(final_price(100, 10))
print(final_price(100, discount=20))
print(final_price(discount=50, price=10))
```

And the typical errors when you get the call wrong:

```{code-cell} python
for call in ["final_price()", "final_price(100, 10, 5, 3)", "final_price(100, price=50)"]:
    try:
        eval(call)
    except TypeError as e:
        print(call, "→", e)
```

### 2 · Any number of arguments: `*args`

A parameter with `*` in front gathers all the separate arguments it receives into a **tuple**.

:::{tip} Predict
In the first call, what is `grades` inside the function? And in the second?
:::

```{code-cell} python
def average(*grades):
    total = 0
    for g in grades:
        total += g
    return total / len(grades)

print(average(6, 8, 10))
print(average(5))
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"An average for any number of grades","etiqueta":"*args · tuple","idea":"The * in *grades gathers all the separate arguments into a tuple: (6, 8, 10) in the first call and (5,) in the second. Inside, you go through grades like any other tuple.","columnas":["total"],"fila_en":"cada_linea"}}
```

### 3 · Any keyword arguments: `**kwargs`

Two asterisks gather into a **dictionary** the keyword arguments that don't match any parameter:

```{code-cell} python
def profile(name, **details):
    print("Profile of", name)
    for key, value in details.items():
        print(" ", key, "→", value)

profile("Ana", age=16, year="11th grade", group="B")
```

When they all come together, the order is always this one: the ordinary ones, the ones with a default value, `*args` and `**kwargs`.

```{code-cell} python
def everything(a, b=2, *args, **kwargs):
    print(a, b, args, kwargs)

everything(1)
everything(1, 5, 7, 8, x=3)
```

By convention they are called `args` and `kwargs`, but what matters is the asterisks. And the other way around: a `*` in the **call** spreads a list out into separate arguments: `average(*[6, 8, 10])` is the same as `average(6, 8, 10)`.

### 4 · To return or not to return

- `return` ends the function **at that very moment**: whatever comes after it doesn't run.
- `return a, b` returns several values in a tuple (you saw it in [Tuples and sets](23-tuples-and-sets.md)).
- A function without `return`, or with a `return` that has no value, returns `None`.

```{code-cell} python
def greet(name):
    print("Hello,", name)

result = greet("Ana")
print(result, result is None)
```

### 5 · The scope of variables

Each call to a function has its own **local namespace**: the variables created inside only exist inside, and they disappear when it ends. The ones outside are **global**. When a function uses a name, Python looks for it first among the local ones and, if it is not there, among the global ones.

:::{tip} Predict
At the end, what is the global `counter`? And `x`?
:::

```{code-cell} python
counter = 0

def add_one():
    global counter
    counter = counter + 1

def try_it():
    counter = 100
    return counter

add_one()
add_one()
x = try_it()
print(counter, x)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Two variables with the same name","etiqueta":"global · local · shadowing","idea":"add_one declares global counter, so it changes the one outside. try_it doesn't declare it: its counter = 100 creates a new local variable that hides the global one only while the function runs. Outside, counter is still 2.","columnas":["counter","x"],"fila_en":"cada_linea"}}
```

When a local variable has the same name as a global one, it **shadows** it: inside the function, that name refers to the local one.

:::{warning} Trap · reading and assigning the same variable
If a function **assigns to** a variable at any point, Python considers it local in the **whole** function. That is why this fails:

```python
total = 0
def add(x):
    total = total + x     # UnboundLocalError: the local total has no value yet
```

Either you declare `global total` or, much better, you pass the value as an argument and return the result.
:::

:::{important} Few globals
When a function changes global variables, the program gets hard to follow: to know what value `counter` has, you have to read every function that touches it. The advice is that each function receives what it needs through its parameters and hands over its result with `return`.
:::

## Connections

- `print(*values, sep=" ", end="\n")` is a function with `*args` and two keyword parameters with a default value: now you understand its signature.
- The function frames in the viewers are exactly the local namespaces.
- Later on, the closures in [Functions as values](16-functions-as-values.md) will add a level in between: the local variables of the function that encloses another one.

## What is still missing

In `average` we went through `grades` with a `for`. Loops have more tools than the ones we have used: skipping a pass, nesting them, stopping at a sentinel value…

## Exam-style questions

Questions like the ones on the PCEP exam, about what you have seen in this chapter. They are graded on the spot, and you can watch the ones with code run step by step. There is a full mock exam at the end of the book.

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcep","capitulo":"24","titulo":"Exam-style questions","etiqueta":"PCEP"}}
```

## Exercises

1. **Valid or not?** a) `def f(a, b=1, c):`; b) `f(1, c=3)` for `def f(a, b=1, c=2)`; c) `f(a=1, 2)`.
2. **What does it print?**

   ```python
   def f(a, b=10, *args):
       return a + b + len(args)

   print(f(1), f(1, 2), f(1, 2, 3, 4))
   ```

3. **A flexible sum.** Write `add_all(*numbers)` so that it returns the sum of all the numbers it receives, and `0` if it receives none.
4. **What does it print?**

   ```python
   x = 5

   def change():
       x = 10
       return x

   print(change(), x)
   ```

5. **No globals.** Rewrite the function `add_one` from section 5 so that it doesn't use `global`: it should receive the counter and return the new value.

The answers are at the end of the chapter.

## Answers

1. a) **No**: a parameter without a default value can't go after one that has it. b) **Yes**: `a = 1`, `b = 1` by default and `c = 3`. c) **No**: a positional argument can't go after a keyword one.
2. It prints **11 3 5**: `1 + 10 + 0`, `1 + 2 + 0` and `1 + 2 + 2`.
3. One solution:

   ```python
   def add_all(*numbers):
       total = 0
       for n in numbers:
           total += n
       return total
   ```

   `sum(numbers)` works too.
4. It prints **10 5**. The `x` inside is local and doesn't touch the global one.
5. One solution:

   ```python
   def add_one(counter):
       return counter + 1

   counter = 0
   counter = add_one(counter)
   counter = add_one(counter)
   print(counter)
   ```
