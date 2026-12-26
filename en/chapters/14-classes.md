---
title: Classes and objects
subtitle: Making your own data types
kernelspec:
  name: python3
  display_name: Python 3
description: "Classes and objects: making your own data types. Python step by step, with viewers and flowcharts."
---

## Starting point

With one star-shaped cookie cutter you can make a hundred cookies. They all have the same shape, but each one is a different cookie: you put chocolate on one, sugar on another, and if you eat one, the rest are still there.

## The question

So far we have used the types that Python comes with: numbers, strings, lists, dictionaries. What if we want a type that doesn't exist, like a bank account, which has an owner and a balance and knows how to take deposits?

## The idea

A **class** is the cutter, the blueprint; an **object** (or **instance**) is each cookie. The class defines two things:

- the **attributes**: the data each object has (the owner, the balance);
- the **methods**: the functions each object knows how to carry out (deposit, withdraw).

```python
class Account:
    def __init__(self, owner, balance):     # runs when each object is created
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):              # a method
        self.balance = self.balance + amount
```

:::{important} `__init__` and `self`
- `__init__` is the method that runs automatically when you create an object: `Account("Ana", 100)`. Its job is to give the attributes their first values.
- `self` is **the particular object** we are working with. When you write `c.deposit(50)`, Python calls `deposit` with `self = c` and `amount = 50`. That is why `self.balance` is the balance of *that* account, and not of another one.
:::

## Building it

### 1 · A bank account

:::{tip} Predict
When `c.deposit(50)` runs, who is `self`? What will `c.balance` be at the end?
:::

```{code-cell} python
class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount

c = Account("Ana", 100)
c.deposit(50)
print(c.owner, c.balance)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"A bank account","etiqueta":"class · __init__ · self","idea":"Account('Ana', 100) makes a new object and calls __init__ to fill it in. Inside the methods, self is that same object: notice that self and c have the same number.","columnas":["c.owner","c.balance"],"fila_en":"cada_linea"}}
```

The viewer numbers each object: **Account #1**. Inside `deposit`, `self` is Account #1 too. It is not a copy: it is the same object under another name.

### 2 · Two accounts and an alias

:::{tip} Predict
After `c = a` and `c.deposit(30)`, how much does `a` have? And `b`?
:::

```{code-cell} python
class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount

a = Account("Ana", 100)
b = Account("Biel", 20)
c = a
c.deposit(30)
print(a.balance, b.balance)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Two accounts and an alias","etiqueta":"objects · labels","idea":"a and b are two different objects (#1 and #2). But c = a makes nothing: c is another label stuck on object #1. That is why depositing in c changes a.","columnas":["a.balance","b.balance","c.balance"],"fila_en":"cada_linea"}}
```

This answers the question left open in the chapter on variables: variables are not boxes that hold copies, they are **labels** stuck on objects. `c = a` sticks a second label on the same object. To get a different account you have to make one with `Account(...)`.

### 3 · Class attributes and `__str__`

An attribute defined directly in the class belongs **to the class**: all the objects share it. And the special method `__str__` decides what you see when you print an object:

```{code-cell} python
class Account:
    bank = "AC Bank"                    # class attribute: common to all

    def __init__(self, owner, balance):
        self.owner = owner              # instance attributes: each one has its own
        self.balance = balance

    def __str__(self):
        return f"{self.owner}: €{self.balance} ({Account.bank})"

a = Account("Ana", 130)
print(a)
print(a.__dict__)                       # the instance attributes of a
print(hasattr(a, "balance"), isinstance(a, Account))
```

### 4 · Inheritance

A class can **inherit** from another: it receives all its attributes and methods, and adds or changes the ones it needs. A savings account *is an* account, with something extra:

```{code-cell} python
class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount

class SavingsAccount(Account):          # inherits from Account
    def __init__(self, owner, balance, rate):
        super().__init__(owner, balance)    # reuses the __init__ of Account
        self.rate = rate

    def add_interest(self):
        self.deposit(self.balance * self.rate)   # uses an inherited method

sa = SavingsAccount("Carla", 1000, 0.02)
sa.add_interest()
print(sa.balance)
print(isinstance(sa, Account))          # True: a SavingsAccount is also an Account
```

`Account` is the **superclass** and `SavingsAccount` the **subclass**. `super()` calls the superclass's method: that way you don't have to repeat what `Account.__init__` already does.

:::{important} The four principles of object-oriented programming
- **Encapsulation**: each object keeps its data together with the methods that work with them.
- **Abstraction**: you use `c.deposit(50)` without worrying about how it is done inside.
- **Inheritance**: a new class reuses what another one already does.
- **Polymorphism**: objects of different classes can respond to the same method, each in its own way.
:::

## Connections

- You were already using objects without knowing it: a list is an object of the class `list`, and `append` is one of its methods. `grades.append(8)` is the same thing as `c.deposit(50)`.
- Exceptions are classes: `InvalidGrade(Exception)` in the previous chapter was inheritance.

## What is still missing

We have encapsulated the data, but nothing stops anyone from writing `c.balance = -1000000` from outside. How does an object protect its own data? Python has a convention for that: attributes that start with `_` or with `__`, and properties. That is the next level.

## Exam-style questions

Questions like those in the PCAP exam on what you have seen in this chapter. They are marked on the spot, and the ones with code can be watched running step by step. There is a full mock exam at the end of the book.

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcap","capitulo":"14","titulo":"Exam-style questions","etiqueta":"PCAP"}}
```

## Exercises

1. **Add a method** `withdraw(self, amount)` to `Account` that takes the amount off only if the balance is high enough, and raises a `ValueError` if it isn't.
2. **What does it print?**

   ```python
   class Counter:
       def __init__(self):
           self.n = 0
       def add_one(self):
           self.n = self.n + 1

   x = Counter()
   y = Counter()
   x.add_one()
   x.add_one()
   y.add_one()
   print(x.n, y.n)
   ```

3. **A rectangle.** Write a class `Rectangle` with attributes `base` and `height` and a method `area()`. Create one of 3 × 4 and print its area.

The answers are at the end of the chapter.

## Answers

1. One solution:

   ```python
   def withdraw(self, amount):
       if amount > self.balance:
           raise ValueError("insufficient balance")
       self.balance = self.balance - amount
   ```

2. It prints **2 1**. `x` and `y` are two different objects, each with its own `n`: adding to one doesn't touch the other.
3. One solution:

   ```python
   class Rectangle:
       def __init__(self, base, height):
           self.base = base
           self.height = height

       def area(self):
           return self.base * self.height

   r = Rectangle(3, 4)
   print(r.area())
   ```

   It prints `12`.
