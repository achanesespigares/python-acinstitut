---
title: Specifying the problem
subtitle: What goes in, what comes out and how I check it
kernelspec:
  name: python3
  display_name: Python 3
description: "Specifying the problem: what goes in, what comes out and how I check it. Python step by step, with viewers and flowcharts."
---

## Starting point

You ask a friend to bring you some fruit from the market, and they come back with three kilos of kiwis. They did what you asked, but it wasn't what you wanted. It's not their fault: you didn't say which fruit, or how much, or what for.

## The question

A computer is an extremely obedient friend with no imagination at all: it does exactly what you tell it, no more and no less. What do you have to make clear **before** you write a single line of code?

## The idea

Creating a program has three phases: **analyzing**, **designing** and **implementing**. This chapter is about the first one: analyzing the problem until you have a **specification**.

A specification answers three questions:

| Question | What to write |
|---|---|
| **Input** | What data the program receives, of what type, and which values are allowed |
| **Output** | What result it must give, and of what type |
| **Examples** | Concrete cases with their expected result, edge cases included |

:::{important} The examples are the most valuable part
A sentence can be understood in several ways; an example can't. If you write “average of [5, 7] → 6” before you program, you already know how to check later whether the program works. The examples in a specification become the program's **tests**.
:::

## Building it

### 1 · The average of the grades

The request says: “Work out a student's average grade”. It sounds clear, but as soon as you try to specify it, questions come up.

:::{tip} Predict
Before you read the specification: what questions would you ask the person making the request?
:::

:::{card} Specification · Average of the grades
**Input:** a list of grades. Each grade is a number between 0 and 10. The list has **at least one** grade.

**Output:** a number (`float`): the sum of the grades divided by how many there are.

**Examples:**

| Input | Expected output | Why this example |
|---|---|---|
| `[5, 7]` | `6.0` | normal case |
| `[10]` | `10.0` | a single grade |
| `[4, 5, 5]` | `4.666…` | the average is not a whole number |
| `[]` | — | **edge case**: we rule it out in the input |
:::

The empty list is the most important example in the table: it forces you to make a decision. With no grades there is no average (we would be dividing by 0). The specification settles it by saying that the input has at least one grade. Another valid option would be to decide that, with an empty list, the program shows a message. What is not acceptable is not having thought about it.

### 2 · From examples to tests

This is a preview: you don't know how to write functions yet, but look at how the examples in the specification turn into automatic checks. If everything is right, each line prints `True`.

```{code-cell} python
def average(grades):
    return sum(grades) / len(grades)

print(average([5, 7]) == 6.0)
print(average([10]) == 10.0)
print(abs(average([4, 5, 5]) - 4.6667) < 0.001)
```

When you change the program later on, you run these lines again: if any of them gives `False`, you know right away that you have broken something.

### 3 · The price with a discount

Another request: “Work out the final price of a product after the discount”.

:::{card} Specification · Price with a discount
**Input:** the price (a number greater than or equal to 0, in euros) and the discount (a percentage between 0 and 100).

**Output:** the final price, rounded to the cent.

**Examples:**

| Price | Discount | Output | Why |
|---|---|---|---|
| 100 | 20 | 80.00 | normal case |
| 59.99 | 0 | 59.99 | no discount |
| 40 | 100 | 0.00 | edge case: free |
| 19.99 | 15 | 16.99 | forces us to round: 16.9915 |
:::

Look at the last example: without it, nobody would have remembered to say that the result is rounded.

## Connections

- The **functions** in block 3 are specifications turned into code: the parameters are the input and the `return` is the output.
- Edge cases (the empty list, the 100% discount) are the ones that uncover the most errors. In the chapter [Testing and debugging](20-testing-and-debugging.md) you will see a program that fails on exactly one of them.

## What is still missing

We now know **what** the program has to do. But a specification doesn't say **how** to do it. How do you describe the steps that lead from the input to the output? That is an algorithm, and it is the subject of the next chapter.

## Exercises

1. **Specify** this request: “Tell me whether a number is even”. Write the input, the output and at least three examples, one of them with 0.
2. **Find the gap.** What is missing from this specification? “Input: two numbers. Output: the first divided by the second.”
3. **Edge cases.** For the request “Work out the average grade after dropping the lowest grade”, write two edge cases and decide what should happen in each.

The answers are at the end of the chapter.

## Answers

1. **Input:** a whole number. **Output:** `True` if it is even and `False` if not. **Examples:** `4 → True`, `7 → False`, `0 → True` (0 is even: the remainder when you divide it by 2 is 0) and `-2 → True`.
2. It doesn't say what happens if the second number is **0**: you can't divide by 0. You have to rule it out in the input (“the second number is not 0”) or say what the program does in that case.
3. For example: **a single grade** (if you drop the lowest, none is left: you would have to require at least two grades, or return that grade without dropping anything) and **several grades tied for the lowest**, like `[3, 3, 8]` (you have to decide whether to drop just one or all of them; the usual choice is to drop one: average of `[3, 8]` = 5.5).
