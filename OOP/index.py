class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def buy(self, amount):
        if amount > self.quantity:
            print(f"Недостаточно {self.name}")
            return False
        self.quantity -= amount
        print(f"Покупка {amount}шт {self.name} Оформлен")
        return True

    def info(self):
        print(f"{self.name} - {self.price}сом, осталось: {self.quantity}")

class User:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
        pass

    def buy_product(self, product, amount):
        total=product*amount
        if total>self.balance:
            print("Недостатосно средств")
            return
        
        if not product.buy(amount):
            return
        
        self.balance -= total
        print(f"{self.name} купил {amount} шт за {total}")

    def info(self):
        print(f"Покупатель: {self.name}, Баланс: {self.balance}")

class Store:
    def __init__(self, name):
        self.name = name
        self.products = []

    def add_product(self, product):
        self.products.append(product)
        print(f"Товар {product.name} Добавлен в магазин")

    def show_products(self):
        print("Наш магазин: ")
        for prod in self.products:
            prod.info()

store = Store("Молочная лавка")
milk = Product("Молоко", 1220, 110)
chocolate = Product("Шоколод", 3300 , 20)
bread = Product('Хлеб', 30090, 9000)
store.add_product(milk)
store.add_product(chocolate)
store.add_product(bread)
store.show_products()
client = User('Шодияна', 300909090)
client.info()
client.buy_product(chocolate, 1)


# class User
# • name — имя покупателя, баланс — деньги на счётчике
# Методы:
# • buy_product(product, sum) — попытка купить товар, если хватает денег и товара
# • info() — показывает баланс
# class Store
# • хранит список товаров
# • методы:
# • add_product(product) — импорт товара
# • show_products() — выводит все товары