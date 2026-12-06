a = 10
b = 3.5

c = a + b
d = a - b
e = a * b
f = a / b
g = a // b
h = a % b
i = a ** 2
j = b ** 2

print("Сложение:", c)
print("Вычитание:", d)
print("Умножение:", e)
print("Деление:", f)
print("Целочисленное деление:", g)
print("Остаток от деления:", h)
print("a в квадрате:", i)
print("b в квадрате:", j)



user_input = input("Введите количество баллов: ")

if user_input.isdigit():
    score = int(user_input)
    match score:
        case n if n < 15:
            print("Оценка 2")
        case n if 15 <= n < 30:
            print("Оценка 3")
        case n if 30 <= n < 50:
            print("Оценка 4")
        case n if n == 50:
            print("Оценка 5")
else:
    print("Ошибка: нужно ввести целое число")

