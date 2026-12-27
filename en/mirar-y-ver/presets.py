"""Los programas de «Mirar y ver», con nombres y textos en inglés. Las claves son las del original (mirar-y-ver/fuente/presets.py)."""
P = {
'for': '''numbers = [3, 8, 2, 5]
total = 0
for x in numbers:
    total = total + x
print(total)''',
'indice': '''numbers = [3, 8, 2, 5]
total = 0
for i in range(len(numbers)):
    total = total + numbers[i]
print(total)''',
'while': '''numbers = [3, 8, 2, 5]
total = 0
i = 0
while i < len(numbers):
    total = total + numbers[i]
    i = i + 1
print(total)''',
'contar': '''numbers = [3, 8, 2, 5]
evens = 0
for x in numbers:
    if x % 2 == 0:
        evens = evens + 1
print(evens)''',
'trampa': '''numbers = [3, 8, 2, 5]
for x in numbers:
    total = 0
    total = total + x
print(total)''',
}
P.update({
'maximo': '''numbers = [3, 8, 2, 9, 5]
largest = numbers[0]
for x in numbers:
    if x > largest:
        largest = x
print(largest)''',
'posicion': '''numbers = [3, 8, 2, 9, 5]
pos = 0
for i in range(len(numbers)):
    if numbers[i] > numbers[pos]:
        pos = i
print(pos, numbers[pos])''',
'empates': '''numbers = [3, 9, 2, 9, 5]
pos = 0
for i in range(len(numbers)):
    if numbers[i] >= numbers[pos]:
        pos = i
print(pos, numbers[pos])''',
'trampa0': '''numbers = [-4, -1, -7, -3]
largest = 0
for x in numbers:
    if x > largest:
        largest = x
print(largest)''',
})
P.update({
'break': '''numbers = [3, 7, 8, 5, 6]
found = None
for x in numbers:
    if x % 2 == 0:
        found = x
        break
print(found)''',
'mientras': '''numbers = [3, 7, 8, 5, 6]
i = 0
while i < len(numbers) and numbers[i] % 2 != 0:
    i = i + 1
print(i)''',
'ninguno': '''numbers = [3, 7, 9, 5]
found = None
for x in numbers:
    if x % 2 == 0:
        found = x
        break
print(found)''',
'sinbreak': '''numbers = [3, 7, 8, 5, 6]
found = None
for x in numbers:
    if x % 2 == 0:
        found = x
print(found)''',
'ordenand': '''numbers = [3, 7, 9]
i = 0
while numbers[i] % 2 != 0 and i < len(numbers):
    i = i + 1
print(i)''',
})
P.update({
'asignar': '''a = 5
b = a
a = a + 1
print(a, b)''',
'texto': '''name = "Ana"
greeting = "Hello, " + name
name = "Luis"
print(greeting)''',
'doblar': '''n = 1
n = n * 2
n = n * 2
n = n * 2
print(n)''',
'ecuacion': '''x = 3
y = x + 1
x = 10
print(y)''',
'aux': '''a = 3
b = 8
temp = a
a = b
b = temp
print(a, b)''',
'tupla': '''a = 3
b = 8
a, b = b, a
print(a, b)''',
'pisar': '''a = 3
b = 8
a = b
b = a
print(a, b)''',
'alias': '''a = [1, 2, 3]
b = a
b.append(4)
print(a)''',
'nueva': '''a = [1, 2, 3]
b = a
b = b + [4]
print(a)''',
'copia': '''a = [1, 2, 3]
b = a.copy()
b.append(4)
print(a)''',
'masigual': '''a = [1, 2, 3]
b = a
b += [4]
print(a)''',
})
P.update({
'doble': '''def double(x):
    y = x * 2
    return y

n = double(4)
print(n)''',
'area': '''def area(base, height):
    return base * height / 2

a1 = area(6, 4)
a2 = area(3, 10)
print(a1 + a2)''',
'componer': '''def square(x):
    return x * x

def sum_of_squares(a, b):
    return square(a) + square(b)

print(sum_of_squares(3, 4))''',
'sinreturn': '''def double(x):
    print(x * 2)

n = double(4)
print(n + 1)''',
'sombra': '''x = 10

def f(x):
    x = x + 1
    return x

y = f(3)
print(x, y)''',
'mutparam': '''def add_item(l):
    l.append(99)

data = [1, 2]
add_item(data)
print(data)''',
'reasparam': '''def reset(l):
    l = []

data = [1, 2]
reset(data)
print(data)''',
'unbound': '''counter = 0

def add_one():
    counter = counter + 1

add_one()
print(counter)''',
'factorial': '''def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

print(factorial(4))''',
'cuenta': '''def countdown(n):
    if n == 0:
        print("liftoff!")
        return
    print(n)
    countdown(n - 1)
    print("back in", n)

countdown(3)''',
'sumarec': '''def total(l):
    if not l:
        return 0
    return l[0] + total(l[1:])

print(total([3, 8, 2]))''',
'sinbase': '''def factorial(n):
    return n * factorial(n - 1)

print(factorial(4))''',
})
P.update({
'nota': '''grade = 6.5
if grade >= 9:
    mark = "Excellent"
elif grade >= 7:
    mark = "Good"
elif grade >= 5:
    mark = "Pass"
else:
    mark = "Fail"
print(mark)''',
'paridad': '''n = 7
if n % 2 == 0:
    print(n, "is even")
else:
    print(n, "is odd")''',
'bisiesto': '''year = 1900
if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0):
    print(year, "is a leap year")
else:
    print(year, "is not a leap year")''',
'orden': '''grade = 9.5
if grade >= 5:
    mark = "Pass"
elif grade >= 7:
    mark = "Good"
elif grade >= 9:
    mark = "Excellent"
print(mark)''',
'sueltos': '''grade = 9.5
if grade >= 9:
    mark = "Excellent"
if grade >= 7:
    mark = "Good"
if grade >= 5:
    mark = "Pass"
print(mark)''',
'duplicar': '''n = 1
steps = 0
while n < 100:
    n = n * 2
    steps = steps + 1
print(steps, n)''',
'cifras': '''x = 4096
digits = 0
while x > 0:
    x = x // 10
    digits = digits + 1
print(digits)''',
'collatz': '''n = 6
steps = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    steps = steps + 1
print(steps)''',
'infinito': '''n = 1
steps = 0
while n < 100:
    steps = steps + 1
print(steps)''',
'range5': '''for i in range(5):
    print(i)''',
'pares': '''total = 0
for i in range(2, 11, 2):
    total = total + i
print(total)''',
'tabla': '''n = 7
for i in range(1, 6):
    print(n, "x", i, "=", n * i)''',
'hasta10': '''total = 0
for i in range(1, 10):
    total = total + i
print(total)''',
'tocari': '''for i in range(5):
    print(i)
    i = i + 10''',
})
P.update({
'indices': '''grades = [7, 4, 9]
grades[1] = 6
grades[-1] = 10
print(grades[0], grades[-1])''',
'metodos': '''stack = [1, 2]
stack.append(3)
stack.insert(0, 0)
last = stack.pop()
print(stack, last)''',
'ordenar': '''data = [5, 2, 8]
copied = sorted(data)
data.sort()
print(data, copied)''',
'sortnone': '''data = [5, 2, 8]
data = data.sort()
print(data)''',
'borrar': '''nums = [2, 4, 5, 6]
for x in nums:
    if x % 2 == 0:
        nums.remove(x)
print(nums)''',
'plana': '''a = [1, 2, 3]
b = a.copy()
b[0] = 99
print(a, b)''',
'anidada': '''matrix = [[1, 2], [3, 4]]
copied = matrix.copy()
copied[0][0] = 99
print(matrix)''',
'profunda': '''import copy
matrix = [[1, 2], [3, 4]]
copied = copy.deepcopy(matrix)
copied[0][0] = 99
print(matrix)''',
'tablero': '''board = [[0] * 3] * 3
board[0][0] = 1
print(board)''',
'filas': '''board = [[0] * 3 for _ in range(3)]
board[0][0] = 1
print(board)''',
'agenda': '''ages = {"Ana": 30, "Luis": 25}
ages["Marta"] = 28
ages["Ana"] = 31
print(ages["Ana"], len(ages))''',
'contarletras': '''word = "banana"
counts = {}
for letter in word:
    counts[letter] = counts.get(letter, 0) + 1
print(counts)''',
'items': '''prices = {"bread": 1.2, "milk": 0.9}
total = 0
for item, price in prices.items():
    total = total + price
print(round(total, 2))''',
'keyerror': '''ages = {"Ana": 30, "Luis": 25}
print(ages["Marta"])''',
})
BIN = '''numbers = %s
target = %s
left, right = 0, len(numbers) - 1
pos = -1
while left <= right:
    mid = (left + right) // 2
    if numbers[mid] == target:
        pos = mid
        break
    elif numbers[mid] < target:
        left = %s
    else:
        right = mid - 1
print(pos)'''
P.update({
'lineal': '''numbers = [3, 8, 12, 15, 21, 27, 33, 40]
target = 27
pos = -1
for i in range(len(numbers)):
    if numbers[i] == target:
        pos = i
        break
print(pos)''',
'binaria': BIN % ('[3, 8, 12, 15, 21, 27, 33, 40]', '27', 'mid + 1'),
'noesta': BIN % ('[3, 8, 12, 15, 21, 27, 33, 40]', '20', 'mid + 1'),
'desordenada': BIN % ('[21, 3, 40, 8, 33, 15, 27, 12]', '21', 'mid + 1'),
'sinmasuno': BIN % ('[3, 8, 12, 15, 21, 27, 33, 40]', '40', 'mid'),
'burbuja': '''numbers = [5, 1, 4, 2, 8]
n = len(numbers)
for i in range(n - 1):
    for j in range(n - 1 - i):
        if numbers[j] > numbers[j + 1]:
            numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
print(numbers)''',
'temprana': '''numbers = [1, 2, 3, 5, 4]
n = len(numbers)
for i in range(n - 1):
    swapped = False
    for j in range(n - 1 - i):
        if numbers[j] > numbers[j + 1]:
            numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
            swapped = True
    if not swapped:
        break
print(numbers)''',
'pisarb': '''numbers = [5, 1, 4, 2, 8]
n = len(numbers)
for i in range(n - 1):
    for j in range(n - 1 - i):
        if numbers[j] > numbers[j + 1]:
            numbers[j] = numbers[j + 1]
            numbers[j + 1] = numbers[j]
print(numbers)''',
'rangob': '''numbers = [5, 1, 4, 2, 8]
n = len(numbers)
for i in range(n - 1):
    for j in range(n):
        if numbers[j] > numbers[j + 1]:
            numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
print(numbers)''',
})
INS = '''numbers = %s
for i in range(1, len(numbers)):
    key = numbers[i]
    j = i - 1
    while %snumbers[j] > key:
        numbers[j + 1] = numbers[j]
        j = j - 1
    numbers[j + 1] = key
print(numbers)'''
P.update({
'insercion': INS % ('[5, 2, 4, 6, 1, 3]', 'j >= 0 and '),
'casi': INS % ('[1, 2, 3, 5, 4, 6]', 'j >= 0 and '),
'alreves': INS % ('[6, 5, 4, 3, 2, 1]', 'j >= 0 and '),
'sinj': INS % ('[3, 1, 2]', ''),
})
CAIDA = '''g = 9.8
dt = %s
t, y, v = 0.0, 20.0, 0.0
while y > 0:
%s
    t = t + dt
print(round(t, 2), round(y, 2))'''
OSC = '''k, m = 4.0, 1.0
dt = %s
t, x, v = 0.0, 1.0, 0.0
while t < 3.2:
    a = -k / m * x
%s
    t = t + dt%s
print(round(%s, 3))'''
TIRO = '''import math
g, dt = 9.8, 0.1
v0, angle = 15.0, %s
vx = v0 * math.cos(%s)
vy = v0 * math.sin(%s)
x, y = 0.0, 0.0
while y >= 0:
    x = x + vx * dt
    vy = vy - g * dt
    y = y + vy * dt
print(round(x, 2))'''
EXP = '    x = x + v * dt\n    v = v + a * dt'
CRO = '    v = v + a * dt\n    x = x + v * dt'
P.update({
'euler': CAIDA % ('0.1', '    y = y + v * dt\n    v = v - g * dt'),
'dtgrande': CAIDA % ('0.4', '    y = y + v * dt\n    v = v - g * dt'),
'cromerc': CAIDA % ('0.1', '    v = v - g * dt\n    y = y + v * dt'),
'signo': CAIDA % ('0.1', '    y = y + v * dt\n    v = v + g * dt'),
'tigual': '''t = 0.0
dt = 0.1
while t != 1.0:
    t = t + dt
print(t)''',
'explicito': OSC % ('0.1', EXP, '', 'x'),
'cromer': OSC % ('0.1', CRO, '', 'x'),
'energia': OSC % ('0.1', EXP, '\n    E = 0.5 * m * v**2 + 0.5 * k * x**2', 'E'),
'explota': OSC % ('0.5', EXP, '', 'x'),
'tiro45': TIRO % ('45', 'math.radians(angle)', 'math.radians(angle)'),
'tiro30': TIRO % ('30', 'math.radians(angle)', 'math.radians(angle)'),
'tiro60': TIRO % ('60', 'math.radians(angle)', 'math.radians(angle)'),
'grados': TIRO % ('45', 'angle', 'angle'),
})
P.update({
'fibo': '''a, b = 0, 1
sequence = []
while len(sequence) < 8:
    sequence.append(a)
    a, b = b, a + b
print(sequence)''',
'vocales': '''phrase = "look and see"
counts = {}
for letter in phrase:
    if letter in "aeiou":
        counts[letter] = counts.get(letter, 0) + 1
print(counts)''',
'pareshasta': '''def evens_up_to(n):
    result = []
    for i in range(0, n + 1, 2):
        result.append(i)
    return result

print(evens_up_to(8))''',
'entrada': '''name = input("What is your name? ")
age = int(input("How old are you? "))
print("Hello,", name, "- in 10 years you will be", age + 10)''',
'blanco': '''# Write or paste your program here
# and press “Run and trace”.''',
})
ENTRADAS = {'entrada': ['Ana', '16']}
