---
title: Classes in depth
subtitle: Shared attributes, hidden names, multiple inheritance and polymorphism
kernelspec:
  name: python3
  display_name: Python 3
description: "Classes in depth: shared attributes, hidden names, multiple inheritance and polymorphism. Python step by step, with viewers and flowcharts."
---

## Starting point

In a family, the last name belongs to everyone and the first name to each person. There are things you inherit from your parents, things each child does in their own way and things you keep in your own drawer. Classes work just the same.

## The question

Which data belongs to the class and which to each object? How does a class hide its internal data? If a class inherits from two others, and both have the same method, which one is used?

## The idea

When you write `obj.name`, Python looks for `name` in this order:

1. in the object itself (its instance attributes, the ones in `obj.__dict__`);
2. in its class;
3. in the classes it inherits from, in a fixed order called the **MRO** (*Method Resolution Order*).

It uses the first one it finds. Almost everything in this chapter is explained by that search.

## Building it

### 1 · Class attributes and instance attributes

An attribute created inside the class, outside its methods, belongs **to the class**: there is only one, shared by all the objects. The ones created with `self.something = …` belong to each object.

:::{tip} Predict
After creating two students, what is `Student.total`? And `a.total`, if `a` has no `total` attribute of its own?
:::

```{code-cell} python
class Student:
    total = 0
    def __init__(self, name):
        self.name = name
        Student.total = Student.total + 1

a = Student("Ana")
b = Student("Biel")
print(Student.total, a.total)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"One counter for the whole class","etiqueta":"class attribute","idea":"total lives in the class, not in each student: that is why it doesn't appear on the cards of a and b. a.total works because Python doesn't find it in the object and looks for it in its class.","columnas":["Student.total"],"fila_en":"cada_linea"}}
```

:::{warning} Trap · `self.total = self.total + 1`
If you wrote `self.total = self.total + 1` in `__init__`, the right-hand side would read the class's `total` (0), but the assignment would create a **new** attribute in the object. The class attribute would still be 0 and each student would have their own `total = 1`. To change the class attribute you have to name the class: `Student.total`.
:::

### 2 · Hidden names: name mangling

Python has no truly private attributes, but it has two conventions:

- `_balance`, with **one** underscore: “this is internal, don't touch it”. It is just a notice.
- `__balance`, with **two** underscores (and not two at the end): Python changes its name to `_Class__balance`. This is **name mangling**.

:::{tip} Predict
Under what name will the balance appear on the object's card?
:::

```{code-cell} python
class Account:
    def __init__(self, balance):
        self.__balance = balance

    def balance(self):
        return self.__balance

c = Account(100)
print(c.balance())
print(c.__dict__)
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"The hidden balance","etiqueta":"name mangling","idea":"Inside the class you write self.__balance, but the object stores it as _Account__balance. From inside the class it works just the same; from outside, c.__balance doesn't exist.","columnas":["c.balance()"],"fila_en":"cada_linea"}}
```

```{code-cell} python
try:
    print(c.__balance)
except AttributeError as e:
    print("Error:", e)
print(c._Account__balance)    # possible, but it means getting around the protection on purpose
```

### 3 · Inheritance, overriding and polymorphism

A subclass can **override** one of its parent's methods: define one with the same name that does something else. And then the same call, `a.speak()`, does something different depending on the object. That is **polymorphism**.

:::{tip} Predict
`Dog` doesn't define `__init__`. Which one runs when you create `Dog("Rex")`? What will `Animal("Critter")` say?
:::

```{code-cell} python
class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self):
        return "..."

class Dog(Animal):
    def speak(self):
        return "Woof!"

class Cat(Animal):
    def speak(self):
        return "Meow!"

animals = [Dog("Rex"), Cat("Misi"), Animal("Critter")]
for a in animals:
    print(a.name, a.speak())
```

```{anywidget} ../widgets/traza.mjs
{"config":{"titulo":"Each one speaks in its own way","etiqueta":"inheritance · polymorphism","idea":"Dog and Cat inherit the __init__ of Animal, but each one overrides speak. The for makes the same call, a.speak(), and Python chooses the method according to the object's class.","lista":"animals","cabecera":16,"puntero":"a","columnas":["a.name","a.speak()"],"fila_en":"fin_iteracion"}}
```

To call, from the subclass, the parent's method that you have overridden, use `super()`:

```{code-cell} python
class Puppy(Dog):
    def speak(self):
        return super().speak() + " (softly)"

print(Puppy("Toby").speak())
```

### 4 · Multiple inheritance and the MRO

A class can inherit from several: `class D(B, C):`. If two of them have the same method, Python follows the **MRO**, which you can look up:

```{code-cell} python
class A:
    def who(self):
        return "A"

class B(A):
    def who(self):
        return "B"

class C(A):
    def who(self):
        return "C"

class D(B, C):
    pass

print([k.__name__ for k in D.__mro__])
print(D().who())
```

The rule of thumb: **from left to right, and each class before its parents**. In `D(B, C)` Python looks at `D`, then `B`, then `C` and finally `A`, and last of all `object`, the parent of every class. This diamond shape is called **diamond inheritance**: `A` appears only once, at the end, even though two paths lead to it.

:::{important} The MRO also decides `super()`
`super()` doesn't mean “my parent”, but “the next class in the object's MRO”. In a diamond, the `super()` in `B` can lead to `C`, not to `A`. That way each class in the hierarchy runs only once.
:::

### 5 · Introspection: the object describes itself

Python lets you ask objects and classes about themselves:

| Expression | What it gives | Example with `p = Dog("Rex")` |
|---|---|---|
| `type(p)` or `p.__class__` | the object's class | `Dog` |
| `p.__class__.__name__` | the name of the class | `'Dog'` |
| `p.__dict__` | the object's attributes | `{'name': 'Rex'}` |
| `Dog.__bases__` | the direct parent classes | `(Animal,)` |
| `isinstance(p, Animal)` | is it an `Animal`, or does it inherit from it? | `True` |
| `issubclass(Dog, Animal)` | does the class inherit from that other one? | `True` |
| `hasattr(p, "name")` | does it have that attribute? | `True` |
| `getattr(p, "name")` | the attribute, by its name as text | `'Rex'` |
| `setattr(p, "age", 3)` | creates or changes an attribute by its name | |

```{code-cell} python
p = Dog("Rex")
print(type(p).__name__, Dog.__bases__, Dog.__module__)
print(isinstance(p, Animal), issubclass(Dog, Animal), issubclass(Dog, Cat))
setattr(p, "age", 3)
print(p.__dict__, getattr(p, "age"))
```

### 6 · Building objects with care

`__init__` is the object's front door: it should take in the data properly and turn away the impossible.

```{code-cell} python
class Account:
    def __init__(self, owner, balance=0, transactions=None):
        if balance < 0:
            raise ValueError("the initial balance can't be negative")
        self.owner = owner
        self.balance = balance
        self.transactions = [] if transactions is None else transactions

c = Account("Ana", balance=50)     # keyword argument: it explains itself
print(c.owner, c.balance, c.transactions)
try:
    Account("Biel", -10)
except ValueError as e:
    print("Error:", e)
```

- **Default values** (`balance=0`): the argument can be left out.
- **Keyword arguments** (`balance=50`): you can understand the call without looking at the definition.
- **Checking and raising** an exception if the data is impossible: better an error when the object is created than a broken object.

:::{warning} Trap · a list as a default value
`def __init__(self, transactions=[])` looks harmless, but the list is created **only once**, when the function is defined, and it is shared by all the objects that don't pass their own: what one writes down appears in the others. That is why you write `transactions=None` and create a new list inside, as above.
:::

### 7 · Identity and equality: `is` and `==`

- `a == b` asks whether they **have the same value**.
- `a is b` asks whether they are **the same object**, the same card with the same number.

```{code-cell} python
x = [1, 2]
y = [1, 2]
z = x
print(x == y, x is y, x is z)
print(x is not y)
```

In objects of your own classes, `==` compares identity as long as you don't define `__eq__`. And to check for `None` you always use `is`: `if value is None:`.

### 8 · `__str__`, `__repr__` and properties

- `__str__` decides what comes out with `print(obj)` and `str(obj)`: text for people.
- `__repr__` decides what comes out in the console and inside lists: text for programmers, ideally like the code that would create the object.
- With `@property`, a method is used as if it were an attribute, without parentheses. It is a way to give read-only access to a hidden piece of data.

:::{warning} Trap · the signature of `__str__`
`__str__` receives only `self` and **has to return a string**. If you add parameters to it, `print(obj)` raises a `TypeError` because Python calls it with no arguments; and it also raises one if it returns a number: `__str__ returned non-string`.
:::

```{code-cell} python
class Point:
    def __init__(self, x, y):
        self.__x, self.__y = x, y

    @property
    def x(self):
        return self.__x

    def __str__(self):
        return f"({self.__x}, {self.__y})"

    def __repr__(self):
        return f"Point({self.__x}, {self.__y})"

p = Point(2, 5)
print(p, [p], p.x)
```

## Connections

- The search object → class → MRO explains class attributes, inheritance, overriding and `super()` all at once.
- Name mangling avoids name clashes between a class and its subclasses. It is not a safe: it is a courtesy lock.
- Polymorphism is what lets one and the same `for` treat different objects alike, just as `print` treats numbers, strings and lists alike.

## What is still missing

Strings seemed simple: letters in a row. But what is a letter *really* to the computer? Why is `"Zebra" < "apple"` `True`? We have to look underneath the characters.

## Exam-style questions

Questions like the ones on the PCAP exam, about what you have seen in this chapter. They are graded on the spot, and you can watch the ones with code run step by step. There is a full mock exam at the end of the book.

```{anywidget} ../widgets/traza.mjs
{"config":{"tipo":"preguntas","banco":"pcap","capitulo":"18","titulo":"Exam-style questions","etiqueta":"PCAP"}}
```

## Exercises

1. **What does it print?**

   ```python
   class X:
       value = 1

   a = X()
   b = X()
   a.value = 5
   print(a.value, b.value, X.value)
   ```

2. **Mangling.** For `class Box:` with `self.__secret = 7` in its `__init__`, what is the attribute called in `Box().__dict__`?
3. **Polymorphism.** Add a class `Cow(Animal)` that says “Moo!” and put it in the `animals` list from section 3.
4. **MRO.** With the classes `A`, `B`, `C` from section 4, what does `print(D().who())` print if you change the definition to `class D(C, B):`?
5. **Introspection.** Write an expression that says whether an object `p` has an attribute called `"age"` without causing an error if it doesn't.

The answers are at the end of the chapter.

## Answers

1. It prints **5 1 1**. `a.value = 5` creates a new attribute in `a`, which hides the class attribute for `a` only. `b` and the class still have 1.
2. `{'_Box__secret': 7}`.
3. One solution:

   ```python
   class Cow(Animal):
       def speak(self):
           return "Moo!"

   animals = [Dog("Rex"), Cat("Misi"), Cow("Lola"), Animal("Critter")]
   ```

4. It prints **C**. The MRO becomes `D, C, B, A, object`, and `C` is the first one that has `who`.
5. `hasattr(p, "age")`. `getattr(p, "age", None)` works too: it returns `None` if it doesn't exist.
