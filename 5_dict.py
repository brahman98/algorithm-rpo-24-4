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

# перемена до 14:50
