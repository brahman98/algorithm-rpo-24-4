# КОРТЕЖИ - TUPLE

numbers = (1, 2, 3, 4, 5)
print(numbers)
print(numbers[0])
print(numbers[-1])
print(numbers[2:])
print(numbers[:2])
# numbers[0] = 10 #кортеж неизменяем

one = (1, )
print(one)
print(type(one))

print(1 in numbers)
print(10 in numbers)

print(numbers.count(10))
print(numbers.count(1))
print(numbers.index(5))

for number in numbers:
    print(number)

for i in range(len(numbers)):
    print(i, numbers[i])

nums = [10, 20, 30, 40, 50]
tuple_nums = tuple(nums)
print(type(tuple_nums))
print(tuple_nums)

list_nums = list(tuple_nums)
print(type(list_nums))
print(list_nums)

person = ("Viktor", 28, "teacher")

name, age, prof = person
print(name)
print(age)
print(prof)

# Самостоятельная работа
# Задание 1
# Анализ спортивных результатов
# Дан кортеж результатов спортсмена:
# results = (12.5, 11.8, 13.2, 10.9, 12.1, 11.5)
# Необходимо:
# Найти лучший результат (минимальное время).
# Найти худший результат.
# Вычислить среднее время.
# Посчитать количество результатов быстрее 12 секунд.

# Задание 2
# Поиск повторяющихся элементов
# Дан кортеж:
# numbers = (2, 5, 3, 2, 7, 5, 8, 2, 9, 5)
# Необходимо:
# Найти все числа, которые повторяются.
# Вывести каждое повторяющееся число только один раз.
# Посчитать количество его повторений.
