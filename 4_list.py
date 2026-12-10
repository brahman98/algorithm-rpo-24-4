# СПИСКИ

# students = ["Дмитрий", "Владимир", "Давид", "Иван"]
# # {1, 2, 3}
# # {"a" : 1, "b" : 2}
# # (1, 2, 3, 4)
# print(students)

# # разные типы данных в списке
# data = ["Viktor", 28, 77.4, True, [1, 2, 3, 4]]

# # обращение по индексу
# print(data[0])
# print(data[1])
# print(data[-1][-1]) #последний элемент

# # срезы списков
# numbers = [10, 20, 30, 40, 50, 35, 25, 5]

# print(numbers[1:4])
# print(numbers[:3])
# print(numbers[2:])
# print(numbers[::-1])

# # изменение элемента списка
# numbers[0] = 100
# print(numbers)

# # методы списков
# numbers.append(500) #добавить элемент
# print(numbers)
# numbers.insert(1, 15) #вставить по индексу
# print(numbers)
# numbers.remove(20) #удалить по значению
# print(numbers)
# numbers.pop(0) #удалить по индексу
# print(numbers)
# numbers.reverse() #разворот списка
# print(numbers)
# numbers.sort() #сортировка по возрастанию
# print(numbers)
# numbers.sort(reverse=True) #сортировка по убыванию
# print(numbers)

# numbers.clear()

# функции списков
nums = [9, 8, 7, 6, 5, 4, 3, 2, 1]

print(len(nums))
print(sum(nums))
print(min(nums))
print(max(nums))
print()

# проверка наличия в списке
print(9 in nums)
print(90 in nums)

# цикл + список
students = ["Дмитрий", "Владимир", "Давид", "Иван"]
for student in students:
    print(student)

numbers = [9, 8, 7, 6, 5, 4, 3, 2, 1]
summa = 0
for number in numbers:
    summa += number
print(summa)

# ГЕНЕРАТОРЫ СПИСКОВ
# обычный вариант
nums_list = []
for i in range(1, 6):
    nums_list.append(i)

# генератор
nums_list2 = [i for i in range(1, 11)]
print(nums_list2)

# генератор с условием
nums_list3 = [i for i in range(1, 21) if i % 2 == 0]
print(nums_list3)


# 
words = ["изучаем", "пайтон", "и", "алгоритмы", "онлайн"]
print(words)

text = "-".join(words)
print(text)
text = "".join(words)
print(text)
text = "-".join(words)
print(text)

text = text.split("он")
print(text)
