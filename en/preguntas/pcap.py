r"""PCAP exam-style question bank (PCAP-31-04 syllabus). English version of preguntas/pcap.py.

Same questions, same ids and same correct answers as the Spanish bank. The fields of P(...) are
explained at the top of preguntas/pcep.py. herramientas/preguntas.py runs every question that has
code and checks that the marked answer is what Python does.
"""

SECCIONES = {
    "1": "Modules and packages",
    "2": "Exceptions",
    "3": "Strings",
    "4": "Object-oriented programming",
    "5": "Advanced constructs and I/O",
    "6": "Testing, debugging, teamwork and AI",
}
REPARTO = {"1": 5, "2": 5, "3": 4, "4": 12, "5": 10, "6": 6}     # 42 questions, like the exam

PREGUNTAS = []


def P(id, cap, sec, q, ops, ok, exp, code=None, v=None, err=None, mono=None, entradas=()):
    PREGUNTAS.append(dict(id=id, cap=cap, sec=str(sec), q=q, ops=ops, ok=ok, exp=exp, code=code,
                          v=v, err=err, mono=mono, entradas=list(entradas)))


# ---------------------------------------------------------------- 1 · modules and packages
P("P12-1", "12", 1, "What does this program print?", ["math", "__main__", "math.py", "<module 'math'>"], 0,
  "Every module has its variable `__name__` with its own name. It is only `\"__main__\"` in the file that is run directly.",
  code="import math\nprint(math.__name__)", v="salida", mono=True)
P("P12-2", "12", 1, "When you run the file `geometry.py` directly, what is `__name__` inside it?",
  ['"__main__"', '"geometry"', '"geometry.py"', "None"], 0,
  "In the file you launch it is `\"__main__\"`. If another program imports it, it will be `\"geometry\"`: that is why the trick `if __name__ == \"__main__\":` works.", mono=True)
P("P12-3", "12", 1, "What turns a folder into a **regular package** in Python?",
  ["Containing an __init__.py file", "Containing a main.py file", "Having the same name as one of its modules", "Being inside the folder where Python is installed"], 0,
  "The file `__init__.py` marks the folder as a regular package and runs when the package is imported.")
P("P12-4", "12", 1, "Where does Python look for a module when you `import` it?",
  ["In the folders in the list sys.path, in order", "Only in the program's folder",
   "On the Internet, in the PyPI repository", "In the user's documents folder"], 0,
  "`sys.path` starts with the program's folder and goes on with the standard library and the installed packages. Python uses the first module it finds with that name.")
P("P12-5", "12", 1, "What does this program print?", ["True True", "False True", "True False", "It raises NameError"], 0,
  "The alias `m` is the module `math`. `hasattr` and `dir` let you look inside it: that is introspection.",
  code='import math as m\nprint(hasattr(m, "sqrt"), "sqrt" in dir(m))', v="salida")
P("P12-6", "12", 1, "What does this program print?", ["5", "4", "6", "It raises NameError"], 0,
  "`from math import *` brings in all the module's public names, which are used without a prefix: `floor(2.7) = 2` and `ceil(2.2) = 3`.",
  code="from math import *\nprint(floor(2.7) + ceil(2.2))", v="salida")
P("P12-7", "12", 1, "Which command installs the package `requests`?",
  ["pip install requests", "python install requests", "import requests --install", "pip get requests"], 0,
  "External packages are installed from the terminal with `pip install`, not from inside a program.", mono=True)
P("P12-8", "12", 1, "What is a `requirements.txt` file for?",
  ["For writing down the project's dependencies, so they can be installed with pip install -r requirements.txt",
   "For storing the project's unit tests",
   "For declaring the program's global variables",
   "For making Python run the program faster"], 0,
  "It documents which packages (and which versions) the project needs, so that anyone can reproduce the environment. It is usually generated with `pip freeze > requirements.txt`.")
P("P12-9", "12", 1, "The package `tools` contains the module `texts.py`, with the function `clean`. Which import lets you write `clean(s)` directly?",
  ["from tools.texts import clean", "import tools.texts", "import clean from tools.texts", "from tools import clean.texts"], 0,
  "`from package.module import name` brings in that name. With `import tools.texts` you would have to write `tools.texts.clean(s)`.", mono=True)
P("P12-10", "12", 1, "What does Python store in the `__pycache__` folder?",
  ["The imported modules, already compiled to bytecode", "Backup copies of the .py files",
   "The data the program saves between runs", "The packages installed with pip"], 0,
  "The first time it imports a module, Python compiles it to bytecode and stores it there, so that it loads faster next time.")

P("P12-11", "12", 1, "What does this program print?", ["ModuleNotFoundError", "ImportError", "NameError", "It prints nothing"], 0,
  "`except ImportError` also handles its subclasses, and `ModuleNotFoundError` is one of them. `type(e)` gives the object's real type: `ModuleNotFoundError`.",
  code='try:\n    import numpi\nexcept ImportError as e:\n    print(type(e).__name__)', v="salida", mono=True)
P("P12-12", "12", 1, "What does this program print?", ["2j", "2.0", "It raises ValueError", "-2"], 0,
  "The second `from … import sqrt` hides the first: `sqrt` is now the one from `cmath`, which works with complex numbers and returns `2j`. With `import math` and `import cmath` there would be no clash.",
  code='from math import sqrt\nfrom cmath import sqrt\nprint(sqrt(-4))', v="salida", mono=True)
P("P12-13", "12", 1, "The file `shop/payments/checkout.py` defines `total()`, and the folders `shop` and `payments` have their `__init__.py`. Which statement lets you call the function by writing just `total([2, 3])`?",
  ["from shop.payments.checkout import total", "import shop.payments.checkout", "import total from shop.payments.checkout", "from shop.payments import total"], 0,
  "`from package.subpackage.module import name` brings the name into the program. With `import shop.payments.checkout` you would have to write the whole path; the third one is not Python, and the fourth looks for `total` in `payments/__init__.py`, where it isn't.", mono=True)
P("P12-14", "12", 1, "`a.py` starts with `from b import f` and `b.py` starts with `from a import g`. What happens when you run `a.py`?",
  ["Python raises an ImportError because of the circular import", "It works: Python sorts out the order by itself", "It hangs forever", "It raises SyntaxError"], 0,
  "It is a circular import: each module needs the other before it has finished loading, and one of the two is only half loaded when it is asked for a name. The remedy is to move what they share into a third module.")

# ---------------------------------------------------------------- 2 · exceptions
P("P13-1", "13", 2, "What does this program print?", ["A\nC", "A\nB\nC", "A", "B\nC"], 0,
  "There is an error: the `except` runs (A), but not the `else`, which only runs if there was no error. The `finally` always runs (C).",
  code='try:\n    x = 1 / 0\nexcept ZeroDivisionError:\n    print("A")\nelse:\n    print("B")\nfinally:\n    print("C")', v="salida", mono=True)
P("P13-2", "13", 2, "What does this program print?", ["B\nC", "A\nC", "C", "A\nB\nC"], 0,
  "With no error, the `except` doesn't run, the `else` does (B) and so does the `finally` (C).",
  code='try:\n    x = 1\nexcept ValueError:\n    print("A")\nelse:\n    print("B")\nfinally:\n    print("C")', v="salida", mono=True)
P("P13-3", "13", 2, "What does this program print?", ["ValueError ('bad',)", "Exception ('bad',)", "ValueError bad", "ValueError ['bad']"], 0,
  "`as e` stores the exception object, which is still a `ValueError` even though `except Exception` catches it. `e.args` is the tuple of arguments.",
  code='try:\n    raise ValueError("bad")\nexcept Exception as e:\n    print(type(e).__name__, e.args)', v="salida", mono=True)
P("P13-4", "13", 2, "What does this program print?", ["L", "I", "L\nI", "It raises IndexError"], 0,
  "`IndexError` is a subclass of `LookupError`, so the first `except` already catches it and the second one is never checked.",
  code='try:\n    [1, 2][3]\nexcept LookupError:\n    print("L")\nexcept IndexError:\n    print("I")', v="salida", mono=True)
P("P13-5", "13", 2, "What does this program print?", ["True False", "True True", "False False", "False True"], 0,
  "`ZeroDivisionError` comes below `ArithmeticError`; `ValueError` doesn't, it comes directly below `Exception`.",
  code="print(issubclass(ZeroDivisionError, ArithmeticError), issubclass(ValueError, ArithmeticError))", v="salida")
P("P13-6", "13", 2, "What does this program print?", ["g", "It raises ZeroDivisionError", "None", "1"], 0,
  "The error starts in `f`, which doesn't handle it: it propagates to `g`, which catches it and returns `\"g\"`.",
  code='def f():\n    return 1 / 0\n\ndef g():\n    try:\n        return f()\n    except ZeroDivisionError:\n        return "g"\n\nprint(g())', v="salida")
P("P13-7", "13", 2, "What does this program print?", ["inside\noutside", "inside", "outside", "It raises ValueError"], 0,
  "A bare `raise` inside an `except` raises the same exception again, and the outer `try` catches it.",
  code='try:\n    try:\n        int("x")\n    except ValueError:\n        print("inside")\n        raise\nexcept ValueError:\n    print("outside")', v="salida", mono=True)
P("P13-8", "13", 2, "What does this program print?", ["finally\ntry", "try\nfinally", "try", "finally"], 0,
  "The `finally` runs **before** the function returns its value, even if there is a `return` inside the `try`.",
  code='def f():\n    try:\n        return "try"\n    finally:\n        print("finally")\n\nprint(f())', v="salida", mono=True)
P("P13-9", "13", 2, "Which class should you inherit from when you create your own exceptions?",
  ["Exception", "BaseException", "Error", "object"], 0,
  "`BaseException` is the root, but `KeyboardInterrupt` and `SystemExit`, which are not errors in the program, come below it too. Your own exceptions inherit from `Exception` or from one of its subclasses.", mono=True)
P("P13-10", "13", 2, "What does this program print?", ["V 12", "It raises InvalidGrade", "12", "V InvalidGrade"], 0,
  "`InvalidGrade` inherits from `ValueError`, so `except ValueError` catches it too. Printing `e` shows its message.",
  code='class InvalidGrade(ValueError):\n    pass\n\ntry:\n    raise InvalidGrade("12")\nexcept ValueError as e:\n    print("V", e)', v="salida")

P("P13-11", "13", 2, "What does this program print?", ["Z", "V", "Z\nV", "It raises ZeroDivisionError"], 0,
  "An `except` with a tuple handles any of its types. `1 / 0` raises `ZeroDivisionError`, which is in the tuple of the first one: it prints Z and the second one is never checked.",
  code='try:\n    1 / 0\nexcept (ValueError, ZeroDivisionError):\n    print("Z")\nexcept Exception:\n    print("V")', v="salida", mono=True)
P("P13-12", "13", 2, "What does this program print?", ["False True", "True True", "True False", "False False"], 0,
  "`KeyboardInterrupt` (Ctrl+C) is not an error in the program: it comes directly below `BaseException`, not below `Exception`. That is why `except Exception` doesn't keep you from stopping the program with Ctrl+C.",
  code='print(issubclass(KeyboardInterrupt, Exception), issubclass(KeyboardInterrupt, BaseException))', v="salida", mono=True)
P("P13-13", "13", 2, "What does this program print?", ["A\nB", "A", "B", "A\nIt raises ValueError"], 0,
  "Inside `f`, the `except` prints A and the bare `raise` raises the same `ValueError` again. It leaves `f` and is handled by the `except` outside, which prints B.",
  code='def f():\n    try:\n        int("x")\n    except ValueError:\n        print("A")\n        raise\n\ntry:\n    f()\nexcept ValueError:\n    print("B")', v="salida", mono=True)

# ---------------------------------------------------------------- 3 · strings
P("P19-1", "19", 3, "What does this program print?", ["32 d", "-32 d", "32 c", "1 d"], 0,
  "Lowercase letters are 32 code points after uppercase ones (`a` = 97, `A` = 65). `chr(ord(\"c\") + 1)` is the next letter.",
  code='print(ord("a") - ord("A"), chr(ord("c") + 1))', v="salida")
P("P19-2", "19", 3, "What does this program print?", ["True True", "False False", "True False", "False True"], 0,
  "Code points are compared: `Z` (90) goes before `a` (97), and in `\"10\" < \"9\"` what decides is `\"1\" < \"9\"`. They are text, not numbers.",
  code='print("Zebra" < "apple", "10" < "9")', v="salida")
P("P19-3", "19", 3, "What does this program print?", [r"b'pi\xc3\xb1ata' 7", "b'piñata' 6", r"b'pi\xf1ata' 6", "'piñata' 7"], 0,
  "In UTF-8, `ñ` takes up two bytes (`c3 b1`). That is why the string has 6 characters but 7 bytes.",
  code='print("piñata".encode("utf-8"), len("piñata".encode("utf-8")))', v="salida", mono=True)
P("P19-4", "19", 3, "What does this program print?", ["hello", "hello!", "!", "It raises TypeError"], 0,
  "Strings are immutable: `s += \"!\"` makes a new string and sticks the label `s` on it. `t` still points to the old one.",
  code='s = "hello"\nt = s\ns += "!"\nprint(t)', v="salida")
P("P19-5", "19", 3, "What does this program print?", ["True False True", "True True True", "False False True", "True False False"], 0,
  "The superscript `²` is a digit, but not a decimal digit (0-9). `\"12a\"` has only letters and digits.",
  code='print("²".isdigit(), "²".isdecimal(), "12a".isalnum())', v="salida")
P("P19-6", "19", 3, "What does this program print?", ["11 16 3", "0 16 3", "11 11 3", "11 16 2"], 0,
  "`find(\"the\", 1)` starts searching at position 1, so it skips the `the` at the beginning and finds the one at position 11. `rfind` gives the last one, inside `other` (16), and `count` counts all three.",
  code='s = "the cat in the other hat"\nprint(s.find("the", 1), s.rfind("the"), s.count("the"))', v="salida")
P("P19-7", "19", 3, "What happens when you run this program?", ["It prints -1", "It raises ValueError", "It prints None", "It raises IndexError"], 1,
  "`index` raises `ValueError` if it doesn't find the substring. `find` would return `-1`.",
  code='print("python".index("z"))', v="error", err="ValueError")
P("P19-8", "19", 3, "What does this program print?", ["['A', 'b', 'c']", "['b', 'A', 'c']", "['A', 'c', 'b']", "Abc"], 0,
  "`sorted` applied to a string gives the list of its characters sorted by code point: the uppercase `A` (65) goes first.",
  code='print(sorted("bAc"))', v="salida", mono=True)
P("P19-9", "19", 3, "What does this program print?", ["abcabccba", "abccba", "abcabcabc", "cbacbaabc"], 0,
  "`s * 2` repeats the string and `s[::-1]` turns it around. Each operation makes a new string.",
  code='s = "abc"\nprint(s * 2 + s[::-1])', v="salida")
P("P19-10", "19", 3, "Which of these expressions are `True`?",
  ["'abc'.isalpha()", "'abc1'.isalpha()", "' '.isspace()", "''.isdigit()"], [0, 2],
  "`'abc1'` has a digit, so it isn't letters only. The `is…()` methods return `False` for the empty string.", mono=True)

# ---------------------------------------------------------------- 4 · object orientation
P("P14-1", "14", 4, "What does this program print?", ["True False", "True True", "False False", "False True"], 0,
  "The two objects have the same value in `x`, but they are two different objects: `==` compares values and `is`, identity.",
  code="class A:\n    def __init__(self, x):\n        self.x = x\n\na = A(3)\nb = A(3)\nprint(a.x == b.x, a is b)", v="salida")
P("P14-2", "14", 4, "What does this program print?", ["2", "1", "0", "It raises AttributeError"], 0,
  "`go_up` returns `self`, the object itself, so you can chain another call onto it.",
  code="class C:\n    def __init__(self):\n        self.n = 0\n    def go_up(self):\n        self.n += 1\n        return self\n\nc = C()\nc.go_up().go_up()\nprint(c.n)", v="salida")
P("P14-3", "14", 4, "What does this program print?", ["{'age': 5}", "{}", "{'P': {'age': 5}}", "It raises AttributeError"], 0,
  "You can add attributes to an object from outside; `__dict__` shows the instance attributes.",
  code="class P:\n    pass\n\np = P()\np.age = 5\nprint(p.__dict__)", v="salida", mono=True)
P("P14-4", "14", 4, "What happens when you run this program?", ["It prints 1", "It raises TypeError", "It raises NameError", "It prints None"], 1,
  "When you call a method, Python passes the object as the first argument. Since `f` has no `self`, it receives an argument it wasn't expecting.",
  code="class A:\n    def f():\n        return 1\n\nprint(A().f())", v="error", err="TypeError")
P("P14-5", "14", 4, "What does this program print?", ["Balance: 5", "<__main__.Account object>", "5", "Account(5)"], 0,
  "`print` uses the object's `__str__` method to find out what to write.",
  code='class Account:\n    def __init__(self, b):\n        self.b = b\n    def __str__(self):\n        return f"Balance: {self.b}"\n\nprint(Account(5))', v="salida")
P("P14-6", "14", 4, "What does this program print?", ["A True", "A False", "It raises AttributeError", "B True"], 0,
  "`B` inherits the method `hello` from `A`, and an object of `B` is also an `A`.",
  code='class A:\n    def hello(self):\n        return "A"\n\nclass B(A):\n    pass\n\nprint(B().hello(), isinstance(B(), A))', v="salida")
P("P14-7", "14", 4, "What does this program print?", ["11", "10", "1", "It raises AttributeError"], 0,
  "`super().__init__()` runs the `__init__` of `A` (which sets `v = 1`) and then `B` adds 10 to it.",
  code="class A:\n    def __init__(self):\n        self.v = 1\n\nclass B(A):\n    def __init__(self):\n        super().__init__()\n        self.v += 10\n\nprint(B().v)", v="salida")
P("P14-8", "14", 4, "Which principle means keeping an object's data together with the methods that work on it, and protecting the internal details?",
  ["Encapsulation", "Inheritance", "Polymorphism", "Recursion"], 0,
  "That is encapsulation. Inheritance reuses one class in another, and polymorphism lets different objects respond to the same method.")

P("P18-1", "18", 4, "What does this program print?", ["5 0 0", "5 5 5", "5 5 0", "0 0 0"], 0,
  "`a.n = 5` creates an instance attribute in `a` that **hides** the class attribute for `a` only. `b` and the class still have 0.",
  code="class X:\n    n = 0\n\na = X()\nb = X()\na.n = 5\nprint(a.n, b.n, X.n)", v="salida")
P("P18-2", "18", 4, "What does this program print?", ["2", "1", "0", "It raises AttributeError"], 0,
  "`X.n` is a class attribute, just one, shared by all the objects. Each new object adds one to it.",
  code="class X:\n    n = 0\n    def __init__(self):\n        X.n += 1\n\nX()\nX()\nprint(X.n)", v="salida")
P("P18-3", "18", 4, "What does this program print?", ["[1, 2]", "[1]", "[2]", "[]"], 0,
  "`items` is a **class** attribute and is mutable: `self.items.append` modifies the list shared by all the objects.",
  code="class X:\n    items = []\n    def __init__(self, v):\n        self.items.append(v)\n\na = X(1)\nb = X(2)\nprint(a.items)", v="salida", mono=True)
P("P18-4", "18", 4, "What does this program print?", ["{'_C__s': 1}", "{'__s': 1}", "{'s': 1}", "{}"], 0,
  "An attribute that starts with two underscores is stored with the name of the class in front: this is name mangling.",
  code="class C:\n    def __init__(self):\n        self.__s = 1\n\nprint(C().__dict__)", v="salida", mono=True)
P("P18-5", "18", 4, "What happens when you run this program?", ["It prints 1", "It raises AttributeError", "It prints None", "It raises NameError"], 1,
  "Outside the class, `__s` doesn't exist under that name: it is called `_C__s`.",
  code="class C:\n    def __init__(self):\n        self.__s = 1\n\nprint(C().__s)", v="error", err="AttributeError")
P("P18-6", "18", 4, "What does this program print?", ["BA", "B", "A", "AB"], 0,
  "`B.f` overrides `A.f`, but it calls the parent's version with `super().f()` and adds its own part in front.",
  code='class A:\n    def f(self):\n        return "A"\n\nclass B(A):\n    def f(self):\n        return "B" + super().f()\n\nprint(B().f())', v="salida")
P("P18-7", "18", 4, "What does this program print?", ["C", "A", "B", "It raises AttributeError"], 0,
  "The MRO of `D` is `D, B, C, A`. `B` has no `f`, so Python keeps looking and finds it in `C` before it gets to `A`.",
  code='class A:\n    def f(self):\n        return "A"\n\nclass B(A):\n    pass\n\nclass C(A):\n    def f(self):\n        return "C"\n\nclass D(B, C):\n    pass\n\nprint(D().f())', v="salida")
P("P18-8", "18", 4, "What does this program print?", ["['C', 'B', 'A', 'object']", "['C', 'B', 'A']", "['object', 'A', 'B', 'C']", "['C']"], 0,
  "The MRO goes from the class to its parents and always ends in `object`, the parent of every class.",
  code="class A:\n    pass\n\nclass B(A):\n    pass\n\nclass C(B):\n    pass\n\nprint([k.__name__ for k in C.__mro__])", v="salida", mono=True)
P("P18-9", "18", 4, "What does this program print?", ["True False A", "True True A", "False False B", "True False object"], 0,
  "`B` is a subclass of `A`, but an object of `A` is not a `B`. `__bases__` gives the direct parents: `(A,)`.",
  code="class A:\n    pass\n\nclass B(A):\n    pass\n\nprint(issubclass(B, A), isinstance(A(), B), B.__bases__[0].__name__)", v="salida")
P("P18-10", "18", 4, "What does this program print?", ["1 0 False", "1 None False", "1 0 True", "It raises AttributeError"], 0,
  "`getattr(obj, name, default)` returns the default value if the attribute doesn't exist, without raising an error.",
  code='class P:\n    def __init__(self):\n        self.x = 1\n\np = P()\nprint(getattr(p, "x"), getattr(p, "y", 0), hasattr(p, "y"))', v="salida")
P("P18-11", "18", 4, "What does this program print?", ["woof meow", "meow woof", "woof", "It raises AttributeError"], 0,
  "This is polymorphism: objects of different classes respond to the same method `speak`, each in its own way.",
  code='class Cat:\n    def speak(self):\n        return "meow"\n\nclass Dog:\n    def speak(self):\n        return "woof"\n\nprint(*[a.speak() for a in [Dog(), Cat()]])', v="salida")
P("P18-12", "18", 4, "What does this program print?", ["True False", "True True", "False False", "False True"], 0,
  "The two lists have the same value (`==`), but they are two different objects (`is`).",
  code="x = [1]\ny = [1]\nprint(x == y, x is y)", v="salida")
P("P18-13", "18", 4, "What does this program print?", ["[1]", "[]", "None", "It raises AttributeError"], 0,
  "The default value `[]` is created only once, when the function is defined, and all the objects created without an argument share it.",
  code="class Box:\n    def __init__(self, things=[]):\n        self.things = things\n\na = Box()\nb = Box()\na.things.append(1)\nprint(b.things)", v="salida", mono=True)
P("P18-14", "18", 4, "What does this program print?", ["negative", "ValueError", "-1", "It raises ValueError"], 0,
  "`__init__` checks the value and raises `ValueError` if it is impossible; the `except` catches it and prints its message.",
  code='class Age:\n    def __init__(self, n):\n        if n < 0:\n            raise ValueError("negative")\n        self.n = n\n\ntry:\n    Age(-1)\nexcept ValueError as e:\n    print(e)', v="salida")
P("P18-15", "18", 4, "What happens when you run this program?", ["It prints 5", "It raises TypeError", "It prints <__main__.A object>", "It prints None"], 1,
  "`__str__` has to return a string. If it returns a number, `print` raises `TypeError: __str__ returned non-string`.",
  code="class A:\n    def __str__(self):\n        return 5\n\nprint(A())", v="error", err="TypeError")
P("P18-16", "18", 4, "What does this program print?", ["Dog __main__", "Dog Dog", "__main__ Dog", "<class 'Dog'> __main__"], 0,
  "`__name__` is the name of the class and `__module__`, that of the module where it was defined: the main program.",
  code="class Dog:\n    pass\n\nprint(Dog.__name__, Dog.__module__)", v="salida")
P("P18-17", "18", 4, "Which of these statements about name mangling are true?",
  ["self.__x is stored as _Class__x", "It makes it impossible to read the attribute from outside",
   "It helps avoid name clashes with subclasses", "It also changes the name of methods like __init__"], [0, 2],
  "You can still read it from outside as `_Class__x`: it is not real privacy. Names with two underscores at the **end** as well, like `__init__`, are not mangled.")

# ---------------------------------------------------------------- 5 · advanced constructs and I/O
P("P15-1", "15", 5, "What does this program print?", ["[2, 6]", "[0, 4, 8]", "[1, 3]", "[2, 4, 6, 8]"], 0,
  "`x % 2` is 1 (true) with the odd numbers, 1 and 3, which are doubled.",
  code="print([x * 2 for x in range(5) if x % 2])", v="salida", mono=True)
P("P15-2", "15", 5, "What does this program print?", ["[[0, 0, 0], [0, 1, 2]]", "[[0, 0], [0, 1], [0, 2]]", "[0, 0, 0, 0, 1, 2]", "[[0, 1, 2], [0, 0, 0]]"], 0,
  "The outer comprehension makes one row for each `i`; the inner one, the values `i * j` of that row.",
  code="print([[i * j for j in range(3)] for i in range(2)])", v="salida", mono=True)
P("P15-3", "15", 5, "What does this program print?", ["[1, 2, 3]", "[[1, 2], [3]]", "[3, 1, 2]", "It raises NameError"], 0,
  "With two `for` parts, the first is the outer one: it goes through the groups, and the second, through the numbers in each group. That is how you flatten a list of lists.",
  code="print([n for g in [[1, 2], [3]] for n in g])", v="salida", mono=True)
P("P15-4", "15", 5, "What does this program print?", ["{'sun': 3, 'air': 3}", "[3, 3]", "{3: 'air'}", "{'sun', 'air'}"], 0,
  "With curly braces and `key: value`, the comprehension makes a dictionary.",
  code='print({w: len(w) for w in ["sun", "air"]})', v="salida", mono=True)
P("P15-5", "15", 5, "What does this program print?", ["['odd', 'even']", "['even', 'odd']", "['even']", "It raises SyntaxError"], 0,
  "The conditional expression goes before the `for` and chooses a value for each item: it doesn't filter.",
  code='print(["even" if n % 2 == 0 else "odd" for n in [1, 2]])', v="salida", mono=True)
P("P15-6", "15", 5, "What does this program print?", ["none", "even", "even\nnone", "It prints nothing"], 0,
  "The loop ends without a `break`, because there is no even number, so its `else` runs.",
  code='for n in [3, 5, 7]:\n    if n % 2 == 0:\n        print("even")\n        break\nelse:\n    print("none")', v="salida", mono=True)
P("P15-7", "15", 5, "What does this program print?", ["3", "end\n3", "end\n5", "5"], 0,
  "The `while` ends with a `break` when `i` is 3, so its `else` doesn't run.",
  code='i = 0\nwhile i < 5:\n    i += 1\n    if i == 3:\n        break\nelse:\n    print("end")\nprint(i)', v="salida", mono=True)
P("P15-8", "15", 5, "What does this program print?", ["diagonal 2", "other", "origin", "diagonal 2\nother"], 0,
  "`(0, 0)` doesn't match. `(x, y)` matches any pair and captures its values, and the guard `if x == y` holds.",
  code='point = (2, 2)\nmatch point:\n    case (0, 0):\n        print("origin")\n    case (x, y) if x == y:\n        print("diagonal", x)\n    case _:\n        print("other")', v="salida", mono=True)
P("P15-9", "15", 5, "What does this program print?", ["quit", "?", "quit\n?", "It raises SyntaxError"], 0,
  "With `|`, the pattern matches any of the alternatives.",
  code='command = "q"\nmatch command:\n    case "x" | "q":\n        print("quit")\n    case _:\n        print("?")', v="salida")

P("P16-1", "16", 5, "What does this program print?", ["9 8", "9 9", "6 8", "It raises TypeError"], 0,
  "A lambda can have default values: `f(3)` is `3 ** 2` and `f(2, 3)` is `2 ** 3`.",
  code="f = lambda x, y=2: x ** y\nprint(f(3), f(2, 3))", v="salida")
P("P16-2", "16", 5, "What does this program print?", ["['A', 'B']", "<map object>", "['a', 'b']", "AB"], 0,
  "`map` applies the function to each item; `list` gathers the results.",
  code='print(list(map(lambda s: s.upper(), ["a", "b"])))', v="salida", mono=True)
P("P16-3", "16", 5, "What does this program print?", ["[5, 8]", "[True, False, True, False]", "[1, 2]", "[5, 2, 8]"], 0,
  "`filter` keeps the items for which the function returns `True`.",
  code="print(list(filter(lambda n: n > 2, [1, 5, 2, 8])))", v="salida", mono=True)
P("P16-4", "16", 5, "What does this program print?", ["[1, 2] []", "[1, 2] [1, 2]", "[1, 2]", "It raises StopIteration"], 0,
  "`map` returns an iterator, which gets used up as you go through it: the second time it hands over nothing more.",
  code="m = map(abs, [-1, 2])\nprint(list(m), list(m))", v="salida", mono=True)
P("P16-5", "16", 5, "What does this program print?", ["8", "9", "6", "It raises NameError"], 0,
  "`power(3)` returns a function that **remembers** `e = 3` even though `power` has already finished: it is a closure.",
  code="def power(e):\n    return lambda b: b ** e\n\ncube = power(3)\nprint(cube(2))", v="salida")
P("P16-6", "16", 5, "What does this program print?", ["['ccc', 'bb', 'a']", "['a', 'bb', 'ccc']", "['ccc', 'a', 'bb']", "[3, 2, 1]"], 0,
  "`key=len` sorts by length and `reverse=True` puts the longest first.",
  code='print(sorted(["bb", "a", "ccc"], key=len, reverse=True))', v="salida", mono=True)
P("P16-7", "16", 5, "What does this program print?", ["20 f", "20 g", "f 20", "It raises TypeError"], 0,
  "`g = f` doesn't copy the function: it is another label for the same function object, which is still called `f`.",
  code="def f(x):\n    return x * 10\n\ng = f\nprint(g(2), g.__name__)", v="salida")
P("P16-8", "16", 5, "When is a function with `def` better than a lambda?",
  ["When the logic doesn't fit in one expression or is going to be used in several places", "Whenever it has parameters",
   "Never: lambdas are always clearer", "When it is passed as the key to sorted"], 0,
  "A lambda is a single expression, meant to be used just once. If the logic grows or is reused, a function with a name is easier to read and to test.")

P("P17-1", "17", 5, "Which mode opens a file for **reading bytes**?", ['"rb"', '"rt"', '"w+"', '"a"'], 0,
  "The `b` means binary mode; the `t` (or nothing) is text mode. `\"w+\"` reads and writes, but as text, and empties the file.", mono=True)
P("P17-2", "17", 5, "What does this program print?", ["bytearray(b'Abc')", "bytearray(b'abc')", "bytearray(b'65bc')", "It raises TypeError"], 0,
  "A `bytearray` can be modified one box at a time; each box is a number from 0 to 255, and 65 is `A`.",
  code='data = bytearray(b"abc")\ndata[0] = 65\nprint(data)', v="salida", mono=True)
P("P17-3", "17", 5, "What does this program print?", ["3 255", "3 -1", "6 255", "3 b'\\xff'"], 0,
  "Three bytes are written. Reading in mode `\"rb\"` gives you `bytes`, and each position in a `bytes` object is an integer.",
  code='with open("x.bin", "wb") as f:\n    f.write(bytes([1, 2, 255]))\nwith open("x.bin", "rb") as f:\n    b = f.read()\nprint(len(b), b[2])', v="salida", mono=True)
P("P17-4", "17", 5, "What does this program print?", ["grades.txt .txt 2026", "grades .txt data", "grades.txt txt 2026", "grades.txt .txt data/2026"], 0,
  "The operator `/` joins pieces of a path. `name` is the name with its extension, `suffix` the extension with its dot and `parent` the folder that contains it.",
  code='from pathlib import Path\np = Path("data") / "2026" / "grades.txt"\nprint(p.name, p.suffix, p.parent.name)', v="salida", mono=True)
P("P17-5", "17", 5, "What happens when you run this program?", ["It raises FileExistsError", "It empties the file", "Nothing happens", "It raises PermissionError"], 0,
  "Mode `\"x\"` creates the file and fails if it already exists: the second `open` raises `FileExistsError`.",
  code='with open("n.txt", "x") as f:\n    pass\nwith open("n.txt", "x") as f:\n    pass', v="error", err="FileExistsError")
P("P17-6", "17", 5, "Which stream do error messages and tracebacks come out of?", ["sys.stderr", "sys.stdout", "sys.stdin", "sys.path"], 0,
  "`sys.stderr` is the error output; `sys.stdout`, the normal one, and `sys.stdin`, the input. `sys.path` is not a stream.", mono=True)
P("P17-7", "17", 5, "What does this program print?", ["['hello', 'goodbye']", "['hello\\n', 'goodbye\\n']", "hello goodbye", "['hello', 'goodbye', '']"], 0,
  "`write_text` and `read_text` write and read the whole file; `splitlines()` splits it into lines without the final line break.",
  code='from pathlib import Path\nPath("s.txt").write_text("hello\\ngoodbye\\n", encoding="utf-8")\nprint(Path("s.txt").read_text(encoding="utf-8").splitlines())', v="salida", mono=True)

# ---------------------------------------------------------------- 6 · testing, debugging, teamwork and AI
P("P20-1", "20", 6, "Working out `average = total / 2` when there were 3 grades is a … error.", ["logic", "syntax", "runtime", "lexical"], 0,
  "The program works and gives no warning, but the result is wrong: it is a logic error. Only tests can catch it.")
P("P20-2", "20", 6, "What does this program print?", ["ok", "It raises AssertionError", "negative", "True"], 0,
  "The condition in the `assert` holds, so it does nothing and the program carries on.",
  code='x = 5\nassert x > 0, "negative"\nprint("ok")', v="salida")
P("P20-3", "20", 6, "What happens when you run this program?", ["It raises AssertionError", "It prints 6", "Nothing happens", "It raises ValueError"], 0,
  "`double(2)` returns 6, not 4: the check fails and the `assert` raises `AssertionError` with the message.",
  code='def double(x):\n    return x * 3\n\nassert double(2) == 4, "double is wrong"', v="error", err="AssertionError")
P("P20-4", "20", 6, "In a traceback, where do the type of error and its message appear?",
  ["On the last line", "On the first line", "On the middle line", "Nowhere: you have to work it out from the code"], 0,
  "You read a traceback from the bottom up: the last line says what the error was, and the ones above it, the path the program took to get there.")
P("P20-5", "20", 6, "In `unittest`, which methods of a `TestCase` are run as tests?",
  ["The ones that start with test", "All the methods in the class", "The ones that end in _test", "Only the main method"], 0,
  "`unittest` looks for the methods whose name starts with `test` and runs each one as an independent test.")
P("P20-6", "20", 6, "What does `with self.assertRaises(ValueError):` check in a test?",
  ["That the block raises ValueError", "That the block raises no error",
   "That the result of the block is equal to ValueError", "That ValueError exists in Python"], 0,
  "The test passes if the code in the block raises that exception, and fails if it doesn't. It is used to test invalid inputs.")
P("P20-7", "20", 6, "For a function that works out the average of a list, which of these is an **edge case**?",
  ["A list with a single item", "A list of five ordinary grades", "A list that is already sorted", "A list of whole numbers"], 0,
  "Edge cases are at the limit of what is allowed: a single item, the empty list, the largest value… The other options are typical cases.")
P("P20-8", "20", 6, "What is a **regression**?",
  ["Something that worked and stops working after a change", "A syntax error",
   "A test that takes a long time to run", "Going back to an earlier version of the code"], 0,
  "That is why tests are run again after every change: to catch what has been broken by accident.")
P("P20-9", "20", 6, "What is a **branch** for in Git?",
  ["For working on a change in parallel without touching the main line", "For deleting the project's history",
   "For copying the repository to another computer", "For running the tests automatically"], 0,
  "Each improvement is made on its own branch and is merged into the main one, normally with a reviewed pull request, when it is ready.")
P("P20-10", "20", 6, "When does a **conflict** come up when you merge two branches?",
  ["When both have changed the same lines in a file", "When both branches have commits",
   "When one branch has more files than the other", "When you use a pull request"], 0,
  "Git doesn't know which of the two changes to keep, and a person has to decide. You prevent conflicts with short-lived branches, by merging often and by talking with your team.")
P("P20-11", "20", 6, "What does **continuous integration** (CI) do?",
  ["It runs the tests automatically every time a change is uploaded", "It writes the tests for you",
   "It merges the branches with no need for a review", "It publishes the code without testing it"], 0,
  "Its result helps decide whether a change can be merged: if the tests fail, it isn't.")
P("P20-12", "20", 6, "An AI assistant proposes some code. What should you do before using it?",
  ["Run it and test it with your own cases", "Check that the modules and functions it uses really exist",
   "Use it as it is if the assistant assures you it has been tested", "Give it your passwords so that it can set it up"], [0, 1],
  "The person reviews, tests and is still responsible for the code. Assistants can make up plausible functions, and you never give them credentials.")
P("P20-13", "20", 6, "What should you never paste into an AI assistant?",
  ["API keys and other people's personal data", "The text of an exercise",
   "A Python error message", "A code example with made-up data"], 0,
  "Credentials, personal data and code you can't share must be protected. If you need an example, use made-up data.")
