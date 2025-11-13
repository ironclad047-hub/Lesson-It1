while True:
    print("""
    1. Добавлять заказ
    2. Показывать все заказы
    3. Ищет заказы по названию блюда
    4. Подсчитываеть общую выручку
    5. Завершает работу """)
    choice = input("Выберите действие:")
    if choice == '1':
        name = input("Введите название: ")
        quantity = int(input("Введите количество: "))
        price = int(input("Введите цену: "))
        with open('order.txt', 'a', encoding='utf-8') as file:
            file.write(f"{name} - {quantity} - {price}")
    elif choice == '2':
          with open('order.txt', 'r', encoding='utf-8') as file:
            content = file.read()
            print(content)
    elif choice == '3':
        search = input("Что ищете?")
        with open('order.txt', 'r', encoding='utf') as file:
            for line in file:
                if search.lower() in line.lower():
                    print("Найдено,", line.strip())
                else:
                    print("нет такой заметки" )     
    elif choice == '4':
        total = 0
        total += quantity*price
        print(total)
    
    elif choice == '5':
        print("Завершение")
        break
    