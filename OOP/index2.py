# Симуляция банка - моздать иодель банка, где клиент могут
# открывать депозиты, брать кредиты оформлять рассрочки на товары.
# Банк должен уметь учитыватт эти  

class Person:
    def __init__(self, name, age, balance=0):
        self.name = name
        self.age = age
        self.balance = balance

    def deposit(self, amount):
        if amount == 0:
            print("Сумма должен быть больше")
            return
        self.balance += amount
        print(f"{self.name} пополнил счет на {amount}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"{self.name} сняль со счета {amount} ваш текуший баланс {self.balance} сом")


    def info(self):
        print(f"{self.name}, Возраст: {self.age}, Баланс:{self.balance} сом")

class Bank:
    def __init__(self, name):
        self.name = name 
        self.product = []
        self.clients = []
        self.income = 0

    def add_client(self,client):
        self.clients.append(client)
        print(f"Клиент {client.name} добавлен")

    def add_product(self, product):
        self.product.append(product)
        print(f"Продукт добавлен")

    def calculate_total_profit(self): #суммирует доходы по всем продуктам
        return self.income
    
    def show_clients(self):
        print("Наши клиенты: ")
        for c in self.clients:
            print(f".   {c.info()}")

class BankProduct:
    def __init__(self, client, amount, interest_rate, term_months):
        self.client = client
        self.amount = amount
        self.interest_rate = interest_rate
        self.term_months = term_months
    
    def calculate_interest(self):
        return self.amount * (self.interest_rate/100)*(self.term_months/12)
    
    def info(self):
        print(f"{self.client.name}, сумма: {self.amount} сом, ставка: {self.interest_rate}%, срок: {self.term_months} мес")

class Deposit(BankProduct):
    def __init__(self, client, amount, interest_rate, term_months):
        super().__init__(client, amount, interest_rate, term_months)

    def close_deposit(self):
        return print(f"{self.amount} ")
  