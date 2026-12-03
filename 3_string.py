# СТРОКИ И МЕТОДЫ СТРОК

name = 'Viktor'

print(name[0])
print(name[2])
print(name[-1])
print(name[-2])
print(name[2::-1])

# # срезы строк
# word = "Python"
# ## print(word[старт:стоп:шаг])
# print(word[0:2])
# print(word[2:5])
# print(word[:3])
# print(word[::2])
# print(word[5:0:-1])

# # word[0] = "L" #это ошибка - строка неизменяемый тип данных
# word = "L" + word[1:]
# print(word)

# # основные методы строк
text = "  Hello Python"
# print(text.upper())
# print(text.lower())
# print(text.capitalize())
# print(text.replace("Python", "World"))
# print(text.count("b"))
print(text.find("js"))

# print(text.strip())

# # функции
# print(len(text))
# print(text[len(text) - 1])

# # экранированные последовательности
# print("Hello\nWorld")
# print("Hello\tWorld")
# print("Hello\r World")
# print("Hello \"World")
# print("Hello \\World")

# ПРАКТИКА
# ЗАДАЧА 1 - имя
# Пользователь вводит имя
# Вывести: длина имени, первая буква, 
# последняя буква, имя в обратном порядке

# ЗАДАЧА 2 - обработка текста
# Пользователь вводит предложение
# Программа:
# -убирает лишние пробелы по краям
# -переводит текст в нижний регистр
# -считает количество букв "а"
# -заменяет все пробелы на _


