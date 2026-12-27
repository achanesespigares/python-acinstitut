---
title: "Project 1 · Class grade manager"
subtitle: The closing project of module 1, from session 12 to 15
description: "Project 1 · Class grade manager: the closing project of module 1, from session 12 to 15. Python step by step, with viewers and flowcharts."
---

## The brief

A teacher keeps their group's grades in a file, `grades.csv`, and wants to stop doing the sums by hand. They need a console program that:

- **loads** the file when it starts, and begins with an empty list if it doesn't exist;
- shows a **menu** that repeats until the user chooses to quit;
- **lists** the whole group with their grades, the final grade and the mark;
- **adds** new students, asking for their grades without breaking if something odd is typed;
- **finds** a student by name, ignoring upper and lower case;
- gives a **summary** of the group: average, best grade and how many pass;
- **saves** the changes to the same file on quitting.

The final grade weights the two midterms at 30% each and the lab work at 40%. A missing grade (an empty field) counts as 0.

## The starting data

Each student copies this file into their Colab with `%%writefile grades.csv`:

```text
name,midterm1,midterm2,lab
Ana,7.5,8.0,9.0
Bruno,4.0,5.5,6.0
Carla,9.0,9.5,10.0
David,3.0,4.0,
Elena,6.0,5.0,7.5
```

## What you practice

| From the course | Where it appears in the project |
|---|---|
| Specification and algorithm | Milestone 1, before writing code |
| Variables, types and operators | The weighted average |
| Conditionals | The mark and the menu options |
| Loops, `break`, `continue` | The menu and asking for grades |
| Lists and dictionaries | Each student is a dictionary; the group, a list |
| Strings and formatting | The table lined up with f-strings |
| Functions | One function per task, with no `input` inside the calculations |
| Exceptions | Grades that are not numbers and a file that doesn't exist |
| CSV files | Loading and saving |

## The milestones

| Session | Milestone | What you hand in |
|---|---|---|
| 12 | **1 · Design** | The specification of each menu option (inputs, output, odd cases) and the algorithm for the final grade and the summary, in plain language. How a student is going to be stored in memory. |
| 13 | **2 · Functions** | `final_grade`, `mark`, `find` and `summary`, tested with a list of students written by hand in the code. |
| 14 | **3 · Complete program** | Loading and saving the CSV, the menu, and a way of asking for grades that doesn't break. |
| 15 | **4 · Presentation** | 5 minutes: a live demonstration, an explanation of how one function works inside and one error that was hard to find. |

## The minimum version and the extensions

To pass the project, the **minimum version** is enough: the five menu options working with the starting file.

Extensions, for those who have time to spare (each one adds points in the rubric):

- changing the grades of an existing student;
- deleting a student, asking for confirmation;
- listing sorted by final grade;
- exporting a second CSV with only the students who failed;
- choosing the file on starting.

## The rubric

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| **It works** | One of the required options fails | Everything works with good data | Everything works with bad data too |
| **Design** | No specification | Incomplete specification | Clear specification and algorithm, handed in on time |
| **Functions** | Everything in one block | There are functions, but they mix calculation and `input` | Each function does one thing and returns its result |
| **Errors** | It breaks with an odd value | It handles some cases | It handles invalid grades and a missing file |
| **Readability** | Meaningless names | Clear names | Clear names, useful comments, a well lined-up table |
| **Presentation** | It can't be followed | It is clear how to use it | It is clear how to use it and how one function works inside |
| **Extensions** | None | One | Two or more |

Project grade: the sum of the seven criteria, out of 14, converted to a scale of 10.

:::{tip} How to support the project
What helps most is that milestone 1 really is handed in before programming. Whoever writes the specification of the menu already has half the program: each row of their table will be an `elif`.
:::

---

## Reference solution

One possible solution, for the teacher only. It has some 160 lines and uses only what was seen in module 1. It has been tested with the starting file, with grades that are not numbers, with repeated names and with a file that doesn't exist.

```python
import csv

PATH = "grades.csv"
FIELDS = ["midterm1", "midterm2", "lab"]
WEIGHTS = [0.3, 0.3, 0.4]


# ---------- data ----------
def to_grade(text):
    """Converts a text into a grade, or returns None if it is empty or invalid."""
    try:
        grade = float(text)
    except ValueError:
        return None
    if 0 <= grade <= 10:
        return grade
    return None


def load(path):
    students = []
    try:
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            next(reader)                      # the header is not a student
            for row in reader:
                if not row:
                    continue                  # empty line
                student = {"name": row[0].strip()}
                for i in range(len(FIELDS)):
                    text = row[i + 1] if i + 1 < len(row) else ""
                    student[FIELDS[i]] = to_grade(text)
                students.append(student)
    except FileNotFoundError:
        print(f"I can't find {path}; starting with an empty list.")
    return students


def save(path, students):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["name"] + FIELDS)
        for s in students:
            row = [s["name"]]
            for field in FIELDS:
                row.append("" if s[field] is None else s[field])
            writer.writerow(row)


# ---------- calculations ----------
def final_grade(student):
    """Weighted average; a missing grade counts as 0."""
    total = 0
    for i in range(len(FIELDS)):
        grade = student[FIELDS[i]]
        if grade is not None:
            total += grade * WEIGHTS[i]
    return round(total, 2)


def mark(grade):
    if grade < 5:
        return "Fail"
    elif grade < 6:
        return "Sufficient"
    elif grade < 7:
        return "Fair"
    elif grade < 9:
        return "Good"
    return "Excellent"


def find(students, name):
    for s in students:
        if s["name"].lower() == name.lower():
            return s
    return None


def summary(students):
    if not students:
        return None
    finals = []
    best = students[0]
    passed = 0
    for s in students:
        fg = final_grade(s)
        finals.append(fg)
        if fg > final_grade(best):
            best = s
        if fg >= 5:
            passed += 1
    return {
        "average": round(sum(finals) / len(finals), 2),
        "best": best["name"],
        "passed": passed,
        "total": len(students),
    }


# ---------- screen ----------
def show_all(students):
    print(f"{'Student':<10}{'M1':>6}{'M2':>6}{'Lab':>6}{'Final':>7}  Mark")
    for s in students:
        grades = ""
        for field in FIELDS:
            grades += f"{'—' if s[field] is None else s[field]:>6}"
        fg = final_grade(s)
        print(f"{s['name']:<10}{grades}{fg:>7.2f}  {mark(fg)}")


def ask_grade(question):
    while True:
        text = input(question)
        if text == "":
            return None
        grade = to_grade(text)
        if grade is not None:
            return grade
        print("  Type a number between 0 and 10, or leave it blank.")


def menu():
    students = load(PATH)
    while True:
        print("\n1 List  2 Add  3 Find  4 Summary  5 Save and quit")
        option = input("Option: ").strip()
        if option == "1":
            show_all(students)
        elif option == "2":
            name = input("Name: ").strip()
            if name == "" or find(students, name):
                print("  Empty or repeated name.")
                continue
            student = {"name": name}
            for field in FIELDS:
                student[field] = ask_grade(f"  {field}: ")
            students.append(student)
        elif option == "3":
            s = find(students, input("Name: "))
            if s is None:
                print("  Not there.")
            else:
                fg = final_grade(s)
                print(f"  {s['name']}: {fg:.2f} ({mark(fg)})")
        elif option == "4":
            r = summary(students)
            if r is None:
                print("  There are no students.")
            else:
                print(f"  Group average {r['average']} · best {r['best']} · "
                      f"passed {r['passed']} of {r['total']}")
        elif option == "5":
            save(PATH, students)
            print("Saved. See you soon!")
            break
        else:
            print("  Invalid option.")


if __name__ == "__main__":
    menu()
```

### A test session

With the starting file, option 1 shows:

```text
Student       M1    M2   Lab  Final  Mark
Ana          7.5   8.0   9.0   8.25  Good
Bruno        4.0   5.5   6.0   5.25  Sufficient
Carla        9.0   9.5  10.0   9.55  Excellent
David        3.0   4.0     —   2.10  Fail
Elena        6.0   5.0   7.5   6.30  Fair
```

If you then add Fran with 8, `seven` (rejected), 7 and the lab work left blank, the summary is: group average 5.99, best Carla, 4 passed out of 6. On saving, Fran's line is `Fran,8.0,7.0,` with the lab field empty.

### Decisions worth discussing in class

- **`to_grade` returns `None` instead of raising an exception**: that way, loading the file and asking at the keyboard share the same rule.
- **The menu and `ask_grade` are the only places with `input`**: the calculation functions can be tested without typing anything, which is just what milestone 2 asks for.
- **`next(reader)` skips the header**: without that line, “name” would be loaded as a student.
- **`if __name__ == "__main__":`** lets you import the file to test its functions without starting the menu. You will understand it fully in session 16, but you can use it from now on.
