# 1) Создай класс Book, который описывает книгу.
# title — название книги
# author — автор
# year — год издания
# is_available — доступна ли книга в библиотеке (по умолчанию True)
# создать метод info() — выводит информацию о книге в виде:
# "Название: <title>, Автор: <author>, Год: <year>"
# создать метод borrow() — если книга доступна, делает is_available = False
# создать метод return_book() — делает is_available = True
# 2) Создай класс Student и класс Course
# класс Student
# name
# group
# метод enroll(course) — записывает студента на курс
# класс Course
# name
# students — список студентов
# метод add_student(student) — добавляет студента в курс
class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        self.is_available = True
        
    def borrow(self):
        if self.is_available:
            self.is_available=False
            return self.is_available
        
    def return_book(self):
        self.is_available = True
        return self.is_available
    
    def info(self):
        return f"Hазвание: { self.title}, Автор: {self.author}, Год: {self.year}, Доступность:{self.is_available}"

book1 = Book('Война и мир', "Лев Толстой", 1867) # Экземпляр
book1.borrow()
massege = book1.info()
# print(massege)
book1.return_book()
massege = book1.info()
# print(massege)


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount): # пополнение
        if amount <= 0:
            print("Сумма должна быть положительной")
            return
        self.balance += amount
        print(f"{self.owner} пополнил счет на {amount} сом, тепер у вас {self.balance} сом")

    def withdraw(self, amount):
        if amount <= 0:
            print("Сумма должна быть положительной")
            return
        self.balance -= amount
        print(f"{self.owner} снял со счета {amount}сом, тепер у вас {self.balance}сом")

    def info(self):
        return f"Владелец: {self.owner} Ваш баланс: {self.balance}сом"

class Bank:
    def __init__(self, name):
        self.name = name
        self.accounts = []

    def open_account(self, owner): # создает новый счет 
        account = BankAccount(owner)
        self.accounts.append(account)
        print(f"Открыт новый счет для {owner} в банке. {self.name}")
        return account

    def find_account(self, owner): # Возвращает счет по имени
        for acc in self.accounts:
            if acc.owner == owner:
                return acc
        print(f"Счет на имя: {owner} не найден")
        return None

    def transfer(self, from_owner, to_owner, amount): # перевод денег между счетами
        from_acc = self.find_account(from_owner)
        to_acc = self.find_account(to_owner) 
        if not from_acc or not to_acc:
            print("Перевод невозможен")
            return
        if from_acc.balance < amount:
            print("Недостаточно средств")
            return
        from_acc.withdraw(amount)
        to_acc.deposit(amount)
        print(f"Перевод {amount}сом от {from_owner} к {to_owner} выполнен")

bank = Bank("ПКС Банк")
acc1 = bank.open_account('Шодияна')
acc2 = bank.open_account('Абай')
acc1.deposit(1000020200)
acc2.deposit(12984790124)
acc1.info()
acc2.info()
bank.transfer('Шодияна', 'Абай', 9184712)
acc1.info()
acc2.info()