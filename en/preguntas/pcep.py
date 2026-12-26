"""PCEP exam-style question bank (PCEP-30-03 syllabus). English version of preguntas/pcep.py.

Same questions, same ids and same correct answers as the Spanish bank. Pilot: chapter 07 only.
herramientas/preguntas.py runs every question that has code and checks the marked answer.
"""

SECCIONES = {
    "1": "Computer programming and Python fundamentals",
    "2": "Control flow: conditionals and loops",
    "3": "Data collections",
    "4": "Functions and exceptions",
    "5": "Files and modules",
}
REPARTO = {"1": 0, "2": 5, "3": 0, "4": 0, "5": 0}     # pilot: only chapter 07

PREGUNTAS = []


def P(id, cap, sec, q, ops, ok, exp, code=None, v=None, err=None, mono=None, entradas=()):
    PREGUNTAS.append(dict(id=id, cap=cap, sec=str(sec), q=q, ops=ops, ok=ok, exp=exp, code=code,
                          v=v, err=err, mono=mono, entradas=list(entradas)))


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
