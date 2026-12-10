# СЛОВАРИ - DICT

person = {
    "name": "viktor",
    "age": 28,
    "teacher": True
}
print(type(person))

print(person["name"])
person["name"] = "Viktor"
print(person["name"])
# print(person["height"]) #если ключа нет - будет ошибка
print(person)
print(person.get('age'))
print(person.get('height'))
print(person.get('height', 'неизвестно'))

# создать новый ключ-значение
person["height"] = 185
print(person)
print(person["height"])

# удаление ключа-значения
del person['height']
print(person)

reserve = person.pop('age')
print(person)
print(reserve)

# проверка наличия
if "age" in person:
    print('указан возраст')
else:
    print("возраст не указан")

if "name" in person:
    print("имя указано")
else:
    print("имя не указано")


# перебор словаря в цикле
student = {
    "name": "Иван",
    "age": 18,
    "course": 3,
    "profession": "developer"
}

for key in student:
    print(key)

for value in student.values():
    print(value)

for key, value in student.items():
    print(key, value)

# Словари
# Задание 1
# Каталог товаров
# Создайте словарь, в котором хранятся 
# названия товаров и их цены.
# Например:
# products = {
#     "Телефон": 30000,
#     "Ноутбук": 60000,
#     "Наушники": 5000,
#     "Мышь": 1500
# }
# Необходимо:
# Вывести все товары и цены.
# Добавить новый товар.
# Изменить цену одного товара.
# Удалить один товар.
# Посчитать общую стоимость всех товаров.

# Задание 2
# Телефонная книга
# Создайте словарь с именами людей и их номерами телефонов.
# Например:
# contacts = {
#     "Иван": "89991234567",
#     "Александр": "89997654321",
#     "Мария": "89995554433"
# }
# Необходимо:
# Запросить у пользователя имя.
# Найти номер телефона по имени.
# Если контакт существует — вывести номер.
# Если контакта нет — сообщить об этом.
# Предложить добавить новый контакт.

products = {
    "Телефон": 30000,
    "Ноутбук": 60000,
    "Наушники": 5000,
    "Мышь": 1500
}

print(f"Товары:\n\t{"\t".join(f"{name}: {price} руб.\n" for name, price in products.items())}")

products["Клавиатура"] = 2500
print("Добавлен товар: Клавиатура")

products["Наушники"] = 4500
print("Изменена цена: Наушники -> 4500 руб.")

del products["Мышь"]
print("Удалён товар: Мышь")

print(f"\nОбщая стоимость всех товаров: {sum(products.values())} руб.\n")

print(f"Итоговые каталог:\n\t{"\t".join(f"{name}: {price} руб.\n" for name, price in products.items())}")
