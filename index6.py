# Новая тема: Работа с файлами 
# mode - режим
# r - read - чтение
# w - write - писать
# a - append - доябавлять.
# x - создание нового файла, но если есть такая то вызов ошибки
# b - binary - используеться  вместе с rb и wb
# t - текстовый режим
# open() функция во круг которого все крутиться
# file = open("имя_файла","режим")
# запись файла
# with open('data.txt', 'w', encoding='utf-8') as file:
#     file.write("Уроки  пот теме работе с файлами\n")
#     file.write("шодияна сегодня в шарфе\n")
#     file.write("Абдулвадуд сегодня пришел")
# чтение файла
# with open('data.txt', 'r', encoding='utf-8') as file:
#     content = file.read()
#     print(content)

# добавить новый запись в data.txt без удаление сторого
# with open('data.txt', 'a', encoding='utf-8') as file:
#     file.write("\nсегодня все пришли")
# while True:
#     print("""
#     1. Добавлять заметку в файл
#     2. показывать все заметки 
#     3. Ищет заметку по слову 
#     4. Заканчивает работу по выбору пользователя""")
#     choice = input("Выберите действие:")
#     if choice == '1':
#         user_text = input("Что хотите добавить?")
#         with open('bloknot.txt', 'a', encoding='utf-8') as file:
#             file.write(f"{user_text}\n")
#     elif choice == '2':
#         with open('bloknot.txt', 'r', encoding='utf-8') as file:
#             content = file.read()
#             print(content)
#     elif choice == '3':
#         search = input("Что ищете?")
#         with open('order.txt', 'r', encoding='utf') as file:
#             for line in file:
#                 if search.lower() in line.lower():
#                     print("Найдено,", line.strip())
#                 else:
#                     print("нет такой заметки")
#     elif choice == '4':
#         break
# арлопррпарлорпавпролрпав

# Новая тема: Тернарный оператор
# №№№3№№№№333№№№№3
age = 20
if age >= 18:
    status = "Взрослый"
else:
    status = "несовершенолетний"
print(status)
##3################## тернарный
status2 = "Взрослый" if age >= 18 else "несовершенолетний"
print(status2)
##################
n = 5
if n >= 0:
    print("pozitive")
else:
    print("Negative")
####################### тернарный
print("pozitive" if n>=0 else "negative")
#####################
def ball_to_mark(ball):
    return 'Отлично' if ball >=90 else 'хорошо' if ball >=75 else 'Удов' if ball >=65 else 'неудов'
print( ball_to_mark)
###############################генератор списков
nums = []
for i in range(100):
    nums.append(i)
print(nums)
##############################3
numbers = [i for i in range(100)]
print(numbers)
#####################################
numbers = [i for i in range(100) if i %2 ==0]
print(numbers)
#####################################################

# Задача: "Банковский счет"
# Функцианаль
# 1. Проверить баланс показывать сколько есть.
# 2. Пополнить баланс показывать сколько стало.
# 3. Снять деньги и показывать сколько осталось.
# 4. Выход

