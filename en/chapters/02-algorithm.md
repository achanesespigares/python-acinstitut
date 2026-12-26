---
title: Designing the algorithm
subtitle: Three pieces are enough for any program
kernelspec:
  name: python3
  display_name: Python 3
description: "Designing the algorithm: three pieces are enough for any program. Python step by step, with viewers and flowcharts."
---

## Starting point

A recipe says: “Put the water on to boil. When it boils, add the pasta. Stir now and then until it is al dente”. These are precise steps, in a certain order, with one decision and one repetition, and the recipe comes to an end. That is an algorithm, even if nobody in the kitchen calls it that.

## The question

The specification says **what** we have to achieve. How do we describe **the steps** to achieve it, so that anyone (a computer included) can follow them without hesitating?

## The idea

An **algorithm** is a finite sequence of precise steps that leads from the input to the output. And to write any algorithm, **three pieces** are enough:

| Piece | What it does | In the recipe | In Python |
|---|---|---|---|
| **Sequence** (assignment) | do one step after another, storing results | “put the water on” | `x = ...` |
| **Decision** (conditional) | choose according to a condition | “when it boils…” | `if` |
| **Repetition** (iteration) | repeat as long as something holds | “stir until…” | `while`, `for` |

:::{important} First in your own language, then in Python
An algorithm can be written in **pseudocode**: short, precise sentences, without the strict grammar of a programming language. Once the pseudocode works, translating it into Python is the easy part. In this chapter you will see the Python already written: you don't need to understand every detail yet, just read it as slightly stricter pseudocode.
:::

## Building it

### 1 · The largest of three numbers

**Specification:** input, three numbers `a`, `b` and `c`; output, the largest.

Pseudocode:

```text
largest ← a
if b > largest, then largest ← b
if c > largest, then largest ← c
return largest
```

This is the **reigning champion** strategy: the first one is the champion until someone beats it. The same algorithm as a flowchart:

```{mermaid}
flowchart TD
    A([Start]) --> B[largest ← a]
    B --> C{b > largest?}
    C -- yes --> D[largest ← b]
    C -- no --> E{c > largest?}
    D --> E
    E -- yes --> F[largest ← c]
    E -- no --> G([Return largest])
    F --> G
```

:::{tip} Predict
With `a = 4`, `b = 9` and `c = 7`, how many times does `largest` change?
:::

```{code-cell} python
a = 4
b = 9
c = 7
largest = a
if b > largest:
    largest = b
if c > largest:
    largest = c
print(largest)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"The largest of three numbers","etiqueta":"sequence + decision","idea":"largest starts out as a, the reigning champion. Each new number challenges it: if it is larger, it takes its place. At the end, largest is the maximum.","columnas":["largest"],"fila_en":"cada_linea"}}
```

### 2 · Euclid's algorithm

One of the oldest algorithms we know: the greatest common divisor of two numbers, described by Euclid more than two thousand years ago.

**Specification:** input, two positive integers `a` and `b`; output, their greatest common divisor.

The idea: the gcd of `a` and `b` is the same as the gcd of `b` and the remainder of dividing `a` by `b`. The numbers get smaller and smaller until the remainder is 0.

```text
while b ≠ 0:
    r ← remainder of dividing a by b
    a ← b
    b ← r
return a
```

It can also be read geometrically: it is like tiling an `a × b` rectangle with the largest square tiles possible. The side of the last square that fits with nothing left over is the gcd.

:::{tip} Predict
gcd(48, 18): how many times will the loop repeat? What will `a` be at the end?
:::

```{code-cell} python
a = 48
b = 18
while b != 0:
    r = a % b
    a = b
    b = r
print(a)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Euclid's algorithm","etiqueta":"sequence + repetition","idea":"Each pass replaces (a, b) with (b, remainder). The numbers go down: 48, 18 → 18, 12 → 12, 6 → 6, 0. When b reaches 0, a is the gcd.","cabecera":3,"puntero":"b","columnas":["a","b"],"fila_en":"comprobacion"}}
```

### 3 · Does it always end? Is it correct?

Designing an algorithm is more than writing down the steps. You have to be able to answer two questions:

- **Does it end?** In Euclid's algorithm, `b` is smaller on every pass (the remainder is less than the divisor) and never negative, so sooner or later it reaches 0.
- **Does it give the right result?** Each pass keeps the gcd the same: gcd(48, 18) = gcd(18, 12) = gcd(12, 6) = gcd(6, 0) = 6.

## Connections

- The three pieces are exactly what blocks 1 and 2 are about: assignment, conditionals and loops.
- The reigning champion will be back in [Going through lists](08-going-through-lists.md), to find the maximum of a whole list.

## What is still missing

We said that Euclid's algorithm “gives the right result”, and we checked it with the viewer. But how would you check, with just pencil and paper, that a program does what you say it does, before you run it? That is the technique in the next chapter: tracing by hand.

## Exercises

1. **Pseudocode.** Write the algorithm that decides whether a student passes: input, a grade; output, “pass” if it is at least 5 and “fail” if not.
2. **Euclid by hand.** Work out gcd(35, 21) following the pseudocode. Write the values of `a` and `b` on each pass.
3. **Three pieces.** In the algorithm “count how many even numbers there are between 1 and 20”, where is each of the three pieces?

The answers are at the end of the chapter.

## Answers

1. One solution:

   ```text
   if grade ≥ 5, then result ← "pass"
   otherwise, result ← "fail"
   return result
   ```

2. (35, 21) → (21, 14) → (14, 7) → (7, 0). The gcd is **7**.
3. **Sequence:** starting the counter at 0 and adding 1 to it when needed. **Decision:** checking whether each number is even. **Repetition:** going through the numbers from 1 to 20. Result: 10 even numbers.
