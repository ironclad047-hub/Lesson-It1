# Условие while
# i = 1
# while i<=10: 
#     print(i)
#     i+=1


################ Условие For
# name = "Hello world"
# for i in  range(1,11):
#     print(name)


############ Работа со списками[] и картежами()
###.sort() - сортирует список одного вида например:
# numbers = [1, 2.332, 23 , 2, 2000, 3, 1]
# numbers.sort() 
# print(numbers)


###########с помощью reverse() мы перевернуть список пример
# numbers = [1, 2.332, 23 , 2, 2000, 3, 1]
# numbers.reverse() 
# print(numbers) 


############### А также есть .pop()-это удаляеть последний элемент из списка и append()-это добавляеть то-что написано в скобках в конец списка
# кортежи-это тоже как список, она вапще не изменяеться 


############# Oператор type()- проверяеть какого типа содоржимое в списке или картеже
# dict{} или же словарь. Словарь состоет из ключа и значение {key:value}

tarif = {
    '3 часа': 150,
    '5 часа': 220,
    '7 часа': 330
}

clients = {
    "Agent007": {'password': 'qwerty', 'balance': 300}
}

print("Добро пожаловать в компьютерный клуб!")
ans = input("Вы уже играли у нас? (да/нет): ").lower()

if ans == "нет":
    login = input("Создайте логин: ")
    password = input("Создайте пароль: ")
    clients[login] = {'password': password, 'balance': 0}
    print("Регистрация прошла успешно!")

elif ans == "да":
    login = input("Введите логин: ")
    password = input("Введите пароль: ")

    if login in clients and clients[login]['password'] == password:
        print("Добро пожаловать в бойцовский клуб!")
    else:
        print("Такого игрока нет! Зарегистрируйтесь.")
        login = input("Создайте логин: ")
        password = input("Создайте пароль: ")
        clients[login] = {'password': password, 'balance': 0}
else:
    print("Введите 'да' или 'нет'")
    exit()


while True:
    print("\n1 - Проверить баланс")
    print("2 - Пополнить баланс")
    print("3 - Выбрать тариф")
    print("4 - Выйти")
    choice = input("Выберите действие: ")

    if choice == "1":
        print(f"Ваш баланс: {clients[login]['balance']} сом")

    elif choice == "2":
        add = int(input("Введите сумму пополнения: "))
        clients[login]['balance'] += add
        print(f"Баланс пополнен! Теперь {clients[login]['balance']} сом")

    elif choice == "3":
        print("Тарифы:")
        for t, price in tarif.items():
            print(f"{t} — {price} сом")

        pick = input("Выберите тариф (например, '3 часа'): ")
        if pick in tarif:
            if clients[login]['balance'] >= tarif[pick]:
                clients[login]['balance'] -= tarif[pick]
                print(f"Вы купили {pick}! Остаток: {clients[login]['balance']} сом")
            else:
                print("Недостаточно денег!")
        else:
            print("Такого тарифа нет!")

    elif choice == "4":
        print("Вы вышли из программы. Пока!")
        break

    else:
        print("Неверный выбор!")

