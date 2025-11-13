def TourAgent(tours,services):
    total = 0
    orders = []
    name = input("Ваше имя: ")
    age = int(input("Ваше возраст: "))
    while True:
        if age < 16:
            print("Ваш восраст не сответствует!")
            break
        print("Доступные туры: ")
        for key, val in tours.items():
            print(key,val['цена'],val['min_age'],val['длительность'],val['количество'])
        choice = input("Выберите тур: ")
        if choice == 'стоп':
            break
        if choice not in tours:
            print("такого тура нет")
            continue
        if choice in tours:
            total += tours[choice]['цена']
            orders.append((choice,tours[choice]['цена']))
            print(f"клиент: {name} взял(а) тур на {choice} за {total}$")
            print(orders)


tours = {
    'Тайланд': {'цена':500, 'min_age':16, 'длительность':5, "количество":6},
    'Италия': {'цена':1100, 'min_age':18, 'длительность':3, "количество":10},
    'Турция': {'цена':400, 'min_age':16, 'длительность':7, "количество":9},
}
services = {
    'страховка': 300,
    'экскурции': 100,
    'трансфер': 200,
}
TourAgent(tours,services)