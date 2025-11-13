# Инкапсуляция - изолируем обьект
# public - публичный
# _protected - защишены
# __private - приватный

# Наследование
# class Animal: # Родительский класс
#     def __init__(self, name, age, color, gender):
#         self.name = name 
#         self.age = age
#         self.color = color
#         self.gender = gender
    
#     @property #декораторы
#     def age(self):
#         return self.__age 
    
#     @age.setter #декораторы
#     def age(self, value):
#         if value >0 and value <20:
#             self.__age = value

    
#     def info(self):
#         print(f"Имя: {self.name}, Возраст: {self.age }, цвет: {self.color}, пол: {self.gender}")

#     def set_name(self, new_name):
#         self.name = new_name
#         return self.name

# class Cat(Animal): # наследование \ дочерный класс
#     def mau(self):
#         print("Мяу-Мяу")

# class Dog(Animal): #наследование \ дочерный класс
#     def gav(self):
#         print("Гав-Гав")
    
# cat1 = Cat('Felix', 2, 'Рыжий', "Самка")
# dog1 = Dog('Bobik', 3, 'Черный', "Самец")
# cat1.set_name("Bezdelnik")
# dog1.set_name("Sledopyt")
# cat1.mau()
# dog1.gav()
# cat1.info()
# dog1.info()

# Магазин с наследованием

# class Product:
#     def __init__(self, name, price, quantity):
#         self.name = name
#         self.price = price
#         self.quantity = quantity
    
#     def buy(self, amount):
#         if amount > self.quantity:
#             print(f"Недостаточно {self.name}")
#             return False
#         self.quantity -= amount
#         print(f"Покупка {amount} шт {self.name} оформлена")
#         return 
    
#     def show_info(self):
#         print(f"{self.name}, количество: {self.quantity}, цена: {self.price}")
        
# class Foodproduct(Product):
#     def __init__(self, name, price, quantity, expration_date): #доп атрибут
#         super().__init__(name, price, quantity) # от родительского класса
#         self.expration_date = expration_date #доп атрибут 
    
#     def show_expration(self):
#         print(f"Название {self.name} срок годности {self.expration_date}")

# class ElectronicsProduct(Product):
#     def __init__(self, name, price, quantity, warrianty_year): #доп атрибут
#         super().__init__(name, price, quantity) # от родительского класса
#         self.warrianty_year = warrianty_year #доп атрибут 

#     def show_warrianty(self):
#         print(f"Название {self.name} срок гарантии {self.warrianty_year} лет")


# hleb = Foodproduct('Хлеб', 23, 20, 50)
# apple = ElectronicsProduct('appple', 225000, 5, 1)
# hleb.show_expration()
# apple.show_warrianty()
# apple.buy(1)
# hleb.buy(3)

# Создай класс BankAccount, который моделирует банковский счёт.
# Атрибуты приватные:
#  __owner — владелец счёта
#  __pin_code — пин-код (задаётся при создании)
#  __balance — баланс (по умолчанию 0)

# Методы:
#  1. get_balance(pin) — возвращает баланс, если пин-код правильный
#  2. deposit(dengi) — пополнение счёта (не требует пин-кода)
#  3. withdraw(dengi, pin) — снимает деньги, если хватает средств и пин-код правильный
#  4. change_pin(old_pin, new_pin) — смена пин-кода (проверяет старый пин)
#  5. info() — выводит имя владельца и “закрытый” баланс (например, "Баланс: **** сом"

class BankAccount:
    def init(self, owner, pin_code, balance=0):
        self.__owner = owner
        self.__pin_code = pin_code
        self.__balance = balance

    def get_balance(self, pin):
        if pin == self.__pin_code:
            return f"Баланс: {self.__balance} сом"
        
    def deposit(self, dengi):
        if dengi > 0:
            self.__balance += dengi
            return f"Пополнено на {dengi} сом. Новый баланс: {self.__balance} сом"
        
    def withdraw(self, dengi, pin):
        if pin != self.__pin_code:
            return "Ошибка: неправильный пин-код"
        if dengi <= 0:
            return "Ошибка: сумма должна быть положительной"
        if dengi > self.__balance:
            return "Ошибка: недостаточно средств"
        self.__balance -= dengi
        return f"Снято {dengi} сом. Остаток: {self.__balance} сом"

    def change_pin(self, old_pin, new_pin):
        if old_pin == self.__pin_code:
            self.__pin_code = new_pin
            return "Пин-код успешно изменён"

    def info(self):
        return f"Владелец: {self.__owner}, Баланс: **** сом"

acc = BankAccount("Баястан", 23445, 3000000)
print(acc.info())                    
print(acc.get_balance(23445))          
print(acc.deposit(2000))             
print(acc.withdraw(1000, 23445))       
print(acc.change_pin(23445, 1234))   
print(acc.get_balance(1234))
