def fitness_center(plans,services):
    total = 0
    orders = []
    name = input("Ваше имя:")
    while True:
        print("Доступные планы: ")
        for key, val in plans.items():
            print(key,val ['цена'], val['места'], val['уровень'], val['тренировок'])
        choice = input("Выберите план: ")
        if choice == 'стоп':
            break
        if choice not in plans:
            print("нет такого плана")
            continue
        
        

        if choice in plans:
            total += plans[choice]['цена']
            orders.append((choice,plans[choice]['цена']))
            print(f"клиент: {name} взял(а) тариф на {choice} за {total}сом")
            print(orders)
        


plans = {
    "месячный": {"цена": 10000, "места": 10, "уровень":"начальный","тренировок": 12},
    "полугодовой": {"цена": 45000, "места": 5, "уровень":"средний","тренировок": 72},
    "годовой": {"цена": 80000, "места": 3, "уровень":"продвинутый","тренировок": 150},
}
services = {
    "тренер": 5000,
    "питание": 3000,
    "Бассейн": 4000
}
fitness_center(plans,services)
