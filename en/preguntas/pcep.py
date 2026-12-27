"""PCEP exam-style question bank (PCEP-30-03 syllabus). English version of preguntas/pcep.py.

Same questions, same ids and same correct answers as the Spanish bank. The fields of P(...) are
explained at the top of the Spanish file. herramientas/preguntas.py runs every question that has
code and checks that the marked answer is what Python does, and that no other option is.
"""

SECCIONES = {
    "1": "Computer programming and Python fundamentals",
    "2": "Control flow: conditionals and loops",
    "3": "Data collections",
    "4": "Functions and exceptions",
    "5": "Files and modules",
}
REPARTO = {"1": 6, "2": 8, "3": 9, "4": 7, "5": 5}     # 35 questions, like the exam

PREGUNTAS = []


def P(id, cap, sec, q, ops, ok, exp, code=None, v=None, err=None, mono=None, entradas=()):
    PREGUNTAS.append(dict(id=id, cap=cap, sec=str(sec), q=q, ops=ops, ok=ok, exp=exp, code=code,
                          v=v, err=err, mono=mono, entradas=list(entradas)))


# ---------------------------------------------------------------- section 1
P("21-1", "21", 1, "What does an **interpreter** do?",
  ["It translates and runs the program instruction by instruction",
   "It translates the whole program into an executable before starting it",
   "It checks the spelling of the comments",
   "It converts the Python code into C code to make it faster"], 0,
  "The interpreter translates and runs each instruction on the spot. What translates everything beforehand is the compiler.")
P("21-2", "21", 1, "The line `print(\"hello\"` (with the parenthesis left open) contains a … error.",
  ["lexical", "syntax", "semantic", "logic"], 1,
  "All the “words” exist, but the sentence is badly built: it is a **syntax** error. Python detects it before running anything.")
P("21-3", "21", 1, "What does this program print?", ["64", "512", "36", "9"], 1,
  "Powers are grouped from the right: `2 ** 3 ** 2` is `2 ** (3 ** 2)`, that is, `2 ** 9 = 512`.",
  code="print(2 ** 3 ** 2)", v="salida", mono=True)
P("21-4", "21", 1, "What does this program print?", ["4", "-4", "0.25", "It raises an error"], 1,
  "The unary `-` has lower precedence than `**`: `-2 ** 2` is `-(2 ** 2)`, which gives `-4`.",
  code="print(-2 ** 2)", v="salida")
P("21-5", "21", 1, "What does this program print?", ["9", "12.25", "12", "6"], 0,
  "`x //= 2` leaves `x = 7 // 2 = 3`, and `x **= 2` squares it: 9.",
  code="x = 7\nx //= 2\nx **= 2\nprint(x)", v="salida")
P("21-6", "21", 1, "Which one is **not** a valid variable name?", ["_total", "grade2", "2grade", "Grade"], 2,
  "A name can't start with a digit. `_total`, `grade2` and `Grade` are valid (and `Grade` is different from `grade`).", mono=True)
P("21-7", "21", 1, "The user types `4`. What does the program print?", ["8", "44", "4 4", "It raises an error"], 1,
  "`input()` always returns text: `a` is `'4'`, and multiplying a string by 2 repeats it: `'44'`.",
  code="a = input()\nprint(a * 2)", v="salida", entradas=["4"])
P("21-8", "21", 1, "What does this program print?", ["abcd", "a b c\nd", "ab\ncd", "a bc d"], 0,
  "With `sep=\"\"` nothing goes between `a` and `b`, and with `end=\"c\"` a `c` is written instead of the line break. The second `print` carries on along the same line.",
  code='print("a", "b", sep="", end="c")\nprint("d")', v="salida", mono=True)

P("04-1", "04", 1, "What does this program print?", ["5 3", "5 5", "3 3", "3 5"], 0,
  "`b = a` makes `b` equal to 3. Then `a` becomes 5, but that doesn't change `b`: a number is not modified, it is replaced.",
  code="a = 3\nb = a\na = 5\nprint(a, b)", v="salida")
P("04-2", "04", 1, "What does this program print?", ["2 1", "2 2", "1 1", "1 2"], 1,
  "It is the swap that fails: `a = b` loses the 1, and `b = a` copies the 2 that `a` already has.",
  code="a, b = 1, 2\na = b\nb = a\nprint(a, b)", v="salida")
P("04-3", "04", 1, "What does this program print?", ["22", "21", "20", "11"], 0,
  "First `x` goes from 10 to 11, and then it is doubled: 22. Each assignment uses the value `x` had at that moment.",
  code="x = 10\nx = x + 1\nx = x * 2\nprint(x)", v="salida")
P("04-4", "04", 1, "After `x = 5`, what describes `x` best?",
  ["A name (a label) that points to the value 5",
   "A box with a copy of the 5 that nobody else can use",
   "A constant that can no longer change",
   "A function that returns 5"], 0,
  "A variable is a name that points to a value. You can change what it points to with another assignment.")

P("05-1", "05", 1, "What does this program print?", ["<class 'int'>", "<class 'float'>", "<class 'str'>", "1"], 1,
  "The division `/` always gives a `float`, even when it is exact: `7 / 7` is `1.0`.",
  code="print(type(7 / 7))", v="salida", mono=True)
P("05-2", "05", 1, "What does this program print?", ["3 1 3.5", "3.5 1 3", "3 1 3", "4 1 3.5"], 0,
  "`//` gives the whole quotient (3), `%` the remainder (1) and `/` the division with decimals (3.5).",
  code="print(7 // 2, 7 % 2, 7 / 2)", v="salida")
P("05-3", "05", 1, "What does this program print?", ["8", "53", "'53'", "It raises an error"], 1,
  "Both are strings: `+` **joins** them. `print` writes the text without quotes.",
  code='print("5" + "3")', v="salida")
P("05-4", "05", 1, "What happens when you run this program?", ["It prints 53", "It prints 8", "It raises TypeError", "It raises ValueError"], 2,
  "You can't add a string and a number: Python doesn't guess whether you want to join or to add, and raises `TypeError`.",
  code='print("5" + 3)', v="error", err="TypeError")
P("05-5", "05", 1, "What does this program print?", ["15", "15.9", "16", "It raises an error"], 0,
  "`int(\"12\")` converts the text into 12, and `int(3.9)` **removes** the decimals (it doesn't round): 3. In total, 15.",
  code='print(int("12") + int(3.9))', v="salida")
P("05-6", "05", 1, "What does this program print?", ["True", "False", "It raises an error", "None"], 0,
  "`10 > 3` is `True`; `2 > 5` is `False`, and `not False` is `True`. `True and True` gives `True`.",
  code="print(10 > 3 and not 2 > 5)", v="salida")

# ---------------------------------------------------------------- section 2
P("06-1", "06", 2, "What does this program print?", ["A", "A\nB", "B", "C"], 0,
  "The first condition that holds wins: `7 > 5` is `True`, `A` is printed and the other branches are not looked at.",
  code='n = 7\nif n > 5:\n    print("A")\nelif n > 3:\n    print("B")\nelse:\n    print("C")', v="salida", mono=True)
P("06-2", "06", 2, "What does this program print?", ["B", "C", "B\nC", "A\nB"], 0,
  "They are two **independent** `if` statements. The first one doesn't hold and has no `else`; the second one holds and prints `B`.",
  code='n = 4\nif n > 5:\n    print("A")\nif n > 3:\n    print("B")\nelse:\n    print("C")', v="salida", mono=True)
P("06-3", "06", 2, "What does this program print?", ["pass", "excellent", "pass\nexcellent", "It prints nothing"], 0,
  "The branches are in the wrong order: `9 >= 5` already holds, so the `excellent` branch **can never be reached**, whatever the grade.",
  code='grade = 9\nif grade >= 5:\n    print("pass")\nelif grade >= 9:\n    print("excellent")', v="salida", mono=True)
P("06-4", "06", 2, "What does this program print?", ["yes", "no", "It raises an error", "It prints nothing"], 1,
  "As a condition, the number 0 counts as false (and any other number, as true).",
  code='x = 0\nif x:\n    print("yes")\nelse:\n    print("no")', v="salida")
P("06-5", "06", 2, "What does this program print?", ["X", "Y", "XY", "It raises an error"], 0,
  "`and` goes before `or`: first `b < 5 and a > 7`, which is `False`. Then `a > 3 or False`, which is `True`.",
  code='a = 5\nb = 10\nif a > 3 or b < 5 and a > 7:\n    print("X")\nelse:\n    print("Y")', v="salida")

P("07-1", "07", 2, "What does this program print?", ["[2, 5, 8]", "[2, 5, 8, 11]", "[2, 3, 4, 5, 6, 7, 8, 9]", "[3, 6, 9]"], 0,
  "`range(2, 10, 3)` starts at 2 and adds 3 as long as it does not reach 10: 2, 5, 8.",
  code="print(list(range(2, 10, 3)))", v="salida", mono=True)
P("07-2", "07", 2, "What does this program print?", ["12", "9", "10", "3"], 0,
  "`n` goes 0, 3, 6, 9 and 12. With 9 the condition still holds, so it adds once more: the loop ends with 12.",
  code="n = 0\nwhile n < 10:\n    n += 3\nprint(n)", v="salida")
P("07-3", "07", 2, "What does this program print?", ["10", "15", "4", "9"], 0,
  "`range(1, 5)` gives 1, 2, 3 and 4 (5 is left out). 1 + 2 + 3 + 4 = 10.",
  code="total = 0\nfor i in range(1, 5):\n    total += i\nprint(total)", v="salida")
P("07-4", "07", 2, "Which of these loops **never ends**?",
  ["i = 0\nwhile i < 3:\n    i += 1", "i = 0\nwhile i < 3:\n    print(i)",
   "for i in range(3):\n    print(i)", "i = 3\nwhile i > 0:\n    i -= 1"], 1,
  "In the second one, nothing inside the loop changes `i`: the condition `i < 3` is true forever.", mono=True)
P("07-5", "07", 2, "What does this program print?", ["[5, 3, 1]", "[5, 3, 1, -1]", "[]", "[4, 2, 0]"], 0,
  "With a negative step, `range` counts down from 5 and stops before it reaches 0.",
  code="print(list(range(5, 0, -2)))", v="salida", mono=True)

P("25-1", "25", 2, "What does this program print?", ["13", "024", "01234", "1"], 0,
  "With even numbers, `continue` skips the `print`. Only 1 and 3 are printed, with nothing between them because of `end=\"\"`.",
  code='for i in range(5):\n    if i % 2 == 0:\n        continue\n    print(i, end="")', v="salida")
P("25-2", "25", 2, "What does this program print?", ["12", "7", "3", "16"], 0,
  "The inner loop makes 4 passes **for each one** of the 3 passes of the outer loop: 3 × 4 = 12.",
  code="c = 0\nfor i in range(3):\n    for j in range(4):\n        c += 1\nprint(c)", v="salida")
P("25-3", "25", 2, "What does this program print?", ["0 0\n1 0\n2 0", "0 0", "0 0\n0 1", "0 0\n0 1\n0 2"], 0,
  "`break` only leaves the **inner** loop. The outer one goes on: on each pass `j = 0` is printed and the inner loop is cut off at `j = 1`.",
  code="for i in range(3):\n    for j in range(3):\n        if j == 1:\n            break\n        print(i, j)", v="salida", mono=True)
P("25-4", "25", 2, "What is `pass` for?",
  ["To take the place of a block that is empty for now",
   "To jump to the next pass of the loop",
   "To leave the loop",
   "To pass an argument to a function"], 0,
  "`pass` does nothing. It exists because Python doesn't allow an empty block. To skip a pass you use `continue`, and to leave, `break`.")
P("25-5", "25", 2, "What does this program print?", ["6", "True", "3", "It raises an error"], 0,
  "The walrus operator `:=` stores `len(data)` in `n` (3) and at the same time compares it with 2. Since the condition holds, it prints `3 * 2`.",
  code="data = [4, 7, 1]\nif (n := len(data)) > 2:\n    print(n * 2)", v="salida")

P("08-1", "08", 2, "What does this program print?", ["8", "4", "6", "[4, 8, 6]"], 0,
  "It is the reigning champion: `largest` starts with the first grade and changes every time a larger one turns up.",
  code="grades = [4, 8, 6]\nlargest = grades[0]\nfor g in grades:\n    if g > largest:\n        largest = g\nprint(largest)", v="salida")
P("08-4", "08", 2, "What does this program print?", ["sam", "sun", "sunairmoon", "s"], 0,
  "On each pass, the first letter of the word, `w[0]`, is added to `res`.",
  code='res = ""\nfor w in ["sun", "air", "moon"]:\n    res += w[0]\nprint(res)', v="salida")

# ---------------------------------------------------------------- section 3
P("08-2", "08", 3, "What does this program print?", ["5 5", "5 1", "4 5", "It raises IndexError"], 0,
  "The list has 5 items, and the last one is at position `len(data) - 1 = 4`, which holds 5.",
  code="data = [3, 1, 4, 1, 5]\nprint(len(data), data[len(data) - 1])", v="salida")
P("08-3", "08", 3, "What happens when you run this program?", ["It prints 3", "It prints None", "It raises IndexError", "It raises KeyError"], 2,
  "With 3 items, the positions go from 0 to 2. Position 3 doesn't exist: `IndexError`.",
  code="data = [1, 2, 3]\nprint(data[3])", v="error", err="IndexError")
P("22-1", "22", 3, "What does this program print?", ["3", "4", "1", "It raises an error"], 1,
  "`b = a` doesn't copy: `a` and `b` are the **same** list. What is added through `b` can be seen through `a`.",
  code="a = [1, 2, 3]\nb = a\nb.append(4)\nprint(len(a))", v="salida")
P("22-2", "22", 3, "What does this program print?", ["[1, 2, 3]", "[9, 2, 3]", "[9]", "None"], 0,
  "`a[:]` makes a copy: changing `b` doesn't touch `a`.",
  code="a = [1, 2, 3]\nb = a[:]\nb[0] = 9\nprint(a)", v="salida", mono=True)
P("22-3", "22", 3, "What does this program print?", ["d ['b', 'd']", "d ['b', 'c', 'd']", "e ['b', 'd']", "c ['b', 'd']"], 0,
  "`x[-2]` is the second to last, `'d'`. `x[1:4:2]` goes from position 1 to 3, two at a time: `'b'` and `'d'`.",
  code='x = ["a", "b", "c", "d", "e"]\nprint(x[-2], x[1:4:2])', v="salida", mono=True)
P("22-4", "22", 3, "What does this program print?", ["[7, 3, 8]", "[5, 7, 3, 8]", "[7, 5, 3, 8]", "[3, 8]"], 0,
  "`insert(1, 7)` leaves `[5, 7, 3, 8]` and `del x[0]` removes the 5.",
  code="x = [5, 3, 8]\nx.insert(1, 7)\ndel x[0]\nprint(x)", v="salida", mono=True)
P("22-5", "22", 3, "What does this program print?", ["[1, 2, 3]", "None", "[3, 1, 2]", "It raises an error"], 1,
  "`sort()` sorts the list in place and returns `None`. To get a new sorted list you use `sorted(x)`.",
  code="x = [3, 1, 2]\ny = x.sort()\nprint(y)", v="salida")
P("22-6", "22", 3, "What does this program print?", ["7", "5", "3", "8"], 0,
  "`m[2][0]` is row 2, column 0: 5. `m[0][1]` is row 0, column 1: 2. They add up to 7.",
  code="m = [[1, 2], [3, 4], [5, 6]]\nprint(m[2][0] + m[0][1])", v="salida")
P("22-7", "22", 3, "What does this program print?", ["[[1, 0], [1, 0]]", "[[1, 0], [0, 0]]", "[[1, 1], [0, 0]]", "It raises an error"], 0,
  "`[[0] * 2] * 2` repeats **the same row** twice: they are two labels for a single list. When you change one, both change.",
  code="t = [[0] * 2] * 2\nt[0][0] = 1\nprint(t)", v="salida", mono=True)

P("23-1", "23", 3, "What does this program print?", ["int", "tuple", "list", "It raises an error"], 0,
  "`(5)` is just the number 5 in parentheses. A one-item tuple needs the comma: `(5,)`.",
  code="t = (5)\nprint(type(t).__name__)", v="salida")
P("23-2", "23", 3, "What happens when you run this program?", ["t becomes (9, 2, 3)", "It raises TypeError", "It raises IndexError", "Nothing happens: t stays the same"], 1,
  "Tuples are immutable: you can't change any position.",
  code="t = (1, 2, 3)\nt[0] = 9", v="error", err="TypeError")
P("23-3", "23", 3, "What does this program print?", ["3 2 1", "1 2 3", "3 2 3", "1 2 1"], 0,
  "The tuple is unpacked into `a`, `b`, `c`, and `a, c = c, a` swaps the two values in a single step.",
  code="a, b, c = (1, 2, 3)\na, c = c, a\nprint(a, b, c)", v="salida")
P("23-4", "23", 3, "What does this program print?", ["3", "5", "2", "It raises an error"], 0,
  "A set doesn't store repeats: 1, 2 and 3 are left.",
  code="s = {3, 1, 3, 2, 1}\nprint(len(s))", v="salida")
P("23-5", "23", 3, "What does `{}` create?", ["An empty dictionary", "An empty set", "An empty tuple", "An empty list"], 0,
  "`{}` is an empty dictionary. The empty set is written `set()`.")
P("23-6", "23", 3, "What does this program print?", ["[1, 2, 3]", "[1, 2, 2, 3]", "It raises KeyError", "[1, 2]"], 0,
  "Adding a 2 that is already there changes nothing. `discard(5)` gives no error even though 5 is not there (`remove(5)` would).",
  code="s = {1, 2}\ns.add(2)\ns.add(3)\ns.discard(5)\nprint(sorted(s))", v="salida", mono=True)

P("11-1", "11", 3, "What does this program print?", ["3 5", "3 1", "2 5", "4 5"], 0,
  "`d[\"a\"] = 5` changes the value of a key that already exists, and `d[\"c\"] = 3` adds a new one: there are now 3 pairs.",
  code='d = {"a": 1, "b": 2}\nd["a"] = 5\nd["c"] = 3\nprint(len(d), d["a"])', v="salida")
P("11-2", "11", 3, "What happens when you run this program?", ["It prints None", "It raises KeyError", "It raises IndexError", "It prints 0"], 1,
  "Using square brackets to read a key that doesn't exist raises `KeyError`. With `d.get(\"b\")` you would get `None`.",
  code='d = {"a": 1}\nprint(d["b"])', v="error", err="KeyError")
P("11-3", "11", 3, "What does this program print?", ["True False", "True True", "False True", "False False"], 0,
  "`in` with a dictionary looks at the **keys**, not the values: `\"x\"` is a key, but `1` is a value.",
  code='d = {"x": 1, "y": 2}\nprint("x" in d, 1 in d)', v="salida")
P("11-4", "11", 3, "What does this program print?", ["3", "ab", "[1, 2]", "It raises an error"], 0,
  "`items()` gives the key-value pairs; the loop adds up the values, 1 + 2.",
  code='d = {"a": 1, "b": 2}\ntotal = 0\nfor k, v in d.items():\n    total += v\nprint(total)', v="salida")
P("11-5", "11", 3, "What does this program print?", ["1", "0", "None", "It raises KeyError"], 0,
  "`get(key, default)` returns the default value if the key is not there: 0 + 1.",
  code='d = {"a": 1}\nprint(d.get("b", 0) + d.get("a", 0))', v="salida")
P("11-6", "11", 3, "What does this program print?", ["['b']", "['a']", "['a', 'b']", "[2]"], 0,
  "`del d[\"a\"]` removes the pair with the key `\"a\"`, and `keys()` gives the keys that are left.",
  code='d = {"a": 1, "b": 2}\ndel d["a"]\nprint(list(d.keys()))', v="salida", mono=True)

P("10-1", "10", 3, "What does this program print?", ["m ogr", "m ogra", "r ogr", "m rog"], 0,
  "`s[-1]` is the last letter. `s[2:5]` goes from position 2 to 4: `o`, `g`, `r`.",
  code='s = "program"\nprint(s[-1], s[2:5])', v="salida", mono=True)
P("10-2", "10", 3, "What does this program print?", ["OLLEH", "HELLO", "olleh", "Olleh"], 0,
  "`[::-1]` turns the string around and `upper()` puts it in uppercase.",
  code='print("hello"[::-1].upper())', v="salida")
P("10-3", "10", 3, "What does this program print?", ["3 2", "3 3", "2 2", "3 1"], 0,
  "The letter `a` appears three times in `banana`. `find` gives the **first** position of `n`, which is 2.",
  code='s = "banana"\nprint(s.count("a"), s.find("n"))', v="salida")
P("10-4", "10", 3, "What happens when you run this program?", ["s becomes 'Hello'", "It raises TypeError", "It raises IndexError", "It raises ValueError"], 1,
  "Strings are immutable: you can't change a character. You would have to make another one: `s = \"H\" + s[1:]`.",
  code="s = 'hello'\ns[0] = 'H'", v="error", err="TypeError")

P("26-1", "26", 3, "What does this program print?", ["4", "5", "6", "3"], 0,
  "`\\n` and `\\\\` are escape sequences: each one is **a single** character. The string has `a`, a line break, `b` and one backslash.",
  code='print(len("a\\nb\\\\"))', v="salida")
P("26-2", "26", 3, "What does this program print?", ["hELLO wORLD", "HELLO WORLD", "  hELLO wORLD ", "Hello world"], 0,
  "`strip()` takes the spaces off the ends and `swapcase()` swaps uppercase and lowercase.",
  code='print("  Hello World ".strip().swapcase())', v="salida", mono=True)
P("26-3", "26", 3, "What does this program print?", ["3.14|007", "3.1|7", "3.14|7", "3.14|700"], 0,
  "`:.2f` leaves two decimals and `:03` fills with zeros up to 3 digits.",
  code='x = 3.14159\nprint(f"{x:.2f}|{7:03}")', v="salida", mono=True)
P("26-4", "26", 3, "What does this program print?", ["a-b-c", "-abc-", "abc", "['a', 'b', 'c']"], 0,
  "`join` goes through the string character by character and puts the separator between each pair.",
  code='print("-".join("abc"))', v="salida", mono=True)
P("26-5", "26", 3, "What does this program print?", ["Ana is 16 years old", "%s is %d years old", "Ana is 16.0 years old", "It raises TypeError"], 0,
  "In the old format with `%`, `%s` is replaced with a string and `%d` with an integer.",
  code='print("%s is %d years old" % ("Ana", 16))', v="salida")
P("26-6", "26", 3, "What does this program print?", ["Is", "is", "Python", "['Is']"], 0,
  "`title()` puts the first letter of each word in uppercase, and `split()[1]` takes the second word.",
  code='print("python is easy".title().split()[1])', v="salida")

# ---------------------------------------------------------------- section 4
P("09-1", "09", 4, "What does this program print?", ["8", "6", "62", "It raises an error"], 0,
  "`f(3)` returns 6 and `f(1)` returns 2: 6 + 2 = 8.",
  code="def f(x):\n    return x * 2\n\nprint(f(3) + f(1))", v="salida")
P("09-2", "09", 4, "What does this program print?", ["hello\nNone", "hello", "None", "hello\nhello"], 0,
  "The function **prints** `hello`, but has no `return`: it returns `None`, which is what gets stored in `r`.",
  code='def f():\n    print("hello")\n\nr = f()\nprint(r)', v="salida", mono=True)
P("09-3", "09", 4, "What does this program print?", ["pos no", "pos pos", "no no", "pos\nno"], 0,
  "`return` ends the function at once. With 5 it returns `\"pos\"`; with 0 it doesn't go into the `if` and gets to the second `return`.",
  code='def f(n):\n    if n > 0:\n        return "pos"\n    return "no"\n\nprint(f(5), f(0))', v="salida", mono=True)
P("09-4", "09", 4, "In `def area(base, height):` and the call `area(3, 4)`, what are `3` and `4`?",
  ["Arguments", "Parameters", "Global variables", "Keywords"], 0,
  "The **parameters** are the names in the definition (`base`, `height`); the **arguments**, the values in the call.")

P("24-1", "24", 4, "What does this program print?", ["21", "13", "30", "It raises an error"], 0,
  "`a = 1`, `b` keeps its default value (2) and `c = 10` by name: `1 + 2 * 10 = 21`.",
  code="def f(a, b=2, c=3):\n    return a + b * c\n\nprint(f(1, c=10))", v="salida")
P("24-2", "24", 4, "What happens when you run this program?", ["It prints 4", "It prints -4", "It raises SyntaxError", "It raises TypeError"], 2,
  "A positional argument can't go **after** a keyword one. It is a syntax error: the program doesn't even start.",
  code="def f(a, b):\n    return a - b\n\nprint(f(b=1, 5))", v="error", err="SyntaxError")
P("24-3", "24", 4, "What does this program print?", ["(3, 9)", "[3, 9]", "3 9", "9"], 0,
  "`*args` gathers the three arguments into a tuple. The function returns two values, which travel together in another tuple.",
  code="def f(*args):\n    return len(args), sum(args)\n\nprint(f(2, 3, 4))", v="salida", mono=True)
P("24-4", "24", 4, "What does this program print?", ["['a', 'b']", "[1, 2]", "['b', 'a']", "{'a': 2, 'b': 1}"], 0,
  "`**k` gathers the keyword arguments into a dictionary. `sorted` of a dictionary sorts its **keys**.",
  code="def f(**k):\n    return sorted(k)\n\nprint(f(b=1, a=2))", v="salida", mono=True)
P("24-5", "24", 4, "What does this program print?", ["5 1", "5 5", "1 1", "1 5"], 0,
  "The `x = 5` inside creates a **local** variable that hides the global one. The global one is still 1.",
  code="x = 1\n\ndef f():\n    x = 5\n    return x\n\nprint(f(), x)", v="salida")
P("24-6", "24", 4, "What does this program print?", ["4", "2", "0", "It raises UnboundLocalError"], 0,
  "With `global c`, the function changes the variable outside. Two calls add 2 each.",
  code="c = 0\n\ndef go_up():\n    global c\n    c += 2\n\ngo_up()\ngo_up()\nprint(c)", v="salida")
P("24-7", "24", 4, "What happens when you run this program?",
  ["t becomes 1", "It raises UnboundLocalError", "It raises NameError", "Nothing happens: t is still 0"], 1,
  "Since the function **assigns** `t`, Python considers it local in the whole function. When it is read in `t + 1`, it has no value yet.",
  code="t = 0\n\ndef f():\n    t = t + 1\n\nf()", v="error", err="UnboundLocalError")

P("13-1", "13", 4, "What does this program print?", ["B", "A\nB", "A", "It raises ValueError"], 0,
  "`int(\"three\")` fails: the rest of the `try` (the `print(\"A\")`) no longer runs and the program jumps to the `except`.",
  code='try:\n    x = int("three")\n    print("A")\nexcept ValueError:\n    print("B")', v="salida", mono=True)
P("13-2", "13", 4, "What does this program print?", ["Z", "V", "V\nZ", "It raises ZeroDivisionError"], 0,
  "Python tries the `except` clauses in order and goes into the first one whose type matches: the one for `ZeroDivisionError`.",
  code='try:\n    print(1 / 0)\nexcept ValueError:\n    print("V")\nexcept ZeroDivisionError:\n    print("Z")', v="salida", mono=True)
P("13-3", "13", 4, "What does this program print?", ["outside", "None", "It raises IndexError", "2"], 0,
  "One `except` can handle several types at once, written in a tuple. `IndexError` is one of them.",
  code='data = [1, 2]\ntry:\n    print(data[5])\nexcept (IndexError, KeyError):\n    print("outside")', v="salida")
P("13-4", "13", 4, "What happens when you run this program?", ["It raises ValueError", "It raises TypeError", "It prints 3", "It prints 3.5"], 0,
  "`int` accepts the text of a whole number, but `\"3.5\"` isn't one: `ValueError`. `int(float(\"3.5\"))` would work, and gives 3.",
  code='print(int("3.5"))', v="error", err="ValueError")
P("13-5", "13", 4, "Which exception comes up when you use a variable that doesn't exist?", ["NameError", "KeyError", "ValueError", "IndexError"], 0,
  "A name Python doesn't know produces a `NameError`. `KeyError` is for dictionary keys and `IndexError` for positions.", mono=True)

# ---------------------------------------------------------------- section 5
P("17-1", "17", 5, "Which mode opens a file to **add at the end** without deleting what was there?", ['"a"', '"w"', '"r"', '"x"'], 0,
  "`\"a\"` (*append*) writes after what is there. `\"w\"` empties the file when it opens it, `\"r\"` is for reading and `\"x\"` fails if the file already exists.", mono=True)
P("17-2", "17", 5, "What does this program print?", ["two", "one\ntwo", "one", "It raises FileExistsError"], 0,
  "Every time it is opened in mode `\"w\"`, the file is emptied: the second write deletes the first.",
  code='with open("f.txt", "w") as f:\n    f.write("one\\n")\nwith open("f.txt", "w") as f:\n    f.write("two\\n")\nwith open("f.txt") as f:\n    print(f.read().strip())', v="salida", mono=True)
P("17-3", "17", 5, "What happens if `missing.txt` doesn't exist?", ["It raises FileNotFoundError", "It creates the empty file", "It prints an empty line", "It raises PermissionError"], 0,
  "The default mode is `\"r\"`, reading, and you can't read a file that doesn't exist.",
  code='with open("missing.txt") as f:\n    print(f.read())', v="error", err="FileNotFoundError")
P("17-4", "17", 5, "What does this program print?", ["3", "6", "1", "4"], 0,
  "`readlines()` returns a list with one string per line: `['a\\n', 'b\\n', 'c\\n']`.",
  code='with open("n.txt", "w") as f:\n    f.write("a\\nb\\nc\\n")\nwith open("n.txt") as f:\n    print(len(f.readlines()))', v="salida")

P("27-1", "27", 5, "What does this program print?", ["-2 -3 -2", "-3 -2 -2", "-2 -3 -3", "-3 -3 -2"], 0,
  "`ceil` rounds up (-2), `floor` down (-3) and `trunc` removes the decimals (-2).",
  code="import math\nprint(math.ceil(-2.5), math.floor(-2.5), math.trunc(-2.5))", v="salida")
P("27-2", "27", 5, "What does this program print?", ["6.0", "6", "7.0", "6.9"], 0,
  "`math.sqrt` always gives a `float` (4.0), and `floor(2.9)` gives the integer 2. A `float` plus an `int` gives a `float`.",
  code="import math\nprint(math.sqrt(16) + math.floor(2.9))", v="salida")
P("27-3", "27", 5, "What does `random.seed(5)` do?",
  ["It sets the starting point: with the same seed you get the same numbers",
   "It returns a random number between 0 and 5",
   "It shuffles a list 5 times",
   "It makes all the random numbers equal to 5"], 0,
  "The numbers from `random` come out of a formula, starting from a seed. Same seed, same sequence: the program is reproducible.")
P("27-4", "27", 5, "Which expression picks **3 different items** from a list at random?",
  ["random.sample(items, 3)", "random.choice(items, 3)", "random.shuffle(items, 3)", "random.randint(items, 3)"], 0,
  "`sample(sequence, k)` picks `k` items without repeating. `choice` picks just one and `shuffle` shuffles the list in place.", mono=True)
P("27-5", "27", 5, "What does this program print?", ["['Ana', '7']", "['Ana', 7]", "Ana,7", "('Ana', '7')"], 0,
  "`csv.reader` returns each row as a **list of strings**: the 7 comes back as `'7'`.",
  code='import csv\nwith open("t.csv", "w", newline="") as f:\n    csv.writer(f).writerow(["Ana", 7])\nwith open("t.csv", newline="") as f:\n    row = next(csv.reader(f))\nprint(row)', v="salida", mono=True)
P("27-6", "27", 5, "Which values can `random.randint(1, 6)` give?",
  ["The whole numbers from 1 to 6, both included", "The whole numbers from 1 to 5", "Any decimal between 1 and 6", "The whole numbers from 0 to 6"], 0,
  "`randint(a, b)` includes both ends, unlike `range` and `randrange`.")
P("27-7", "27", 5, "What does this program print?", ["True", "False", "It depends on each run", "It raises an error"], 0,
  "With the same seed, the sequence starts again from the same point: the two numbers are equal.",
  code="import random\nrandom.seed(1)\na = random.random()\nrandom.seed(1)\nb = random.random()\nprint(a == b)", v="salida")

P("12-1", "12", 5, "What happens when you run this program?", ["It prints 3.0", "It raises NameError", "It raises ImportError", "It prints 3"], 1,
  "With `import math`, the function is called `math.sqrt`. The bare name `sqrt` doesn't exist in the program.",
  code="import math\nprint(sqrt(9))", v="error", err="NameError")
P("12-2", "12", 5, "What does this program print?", ["3.14", "3.1416", "It raises NameError", "3"], 0,
  "`from math import sqrt, pi` brings in those two names, which are used without a prefix. `round(pi, 2)` is 3.14.",
  code="from math import sqrt, pi\nprint(round(pi, 2))", v="salida")
P("12-3", "12", 5, "What does this program print?", ["7", "8", "7.8", "It raises NameError"], 0,
  "`import math as m` imports the module under the alias `m`. `floor` rounds down.",
  code="import math as m\nprint(m.floor(7.8))", v="salida")
