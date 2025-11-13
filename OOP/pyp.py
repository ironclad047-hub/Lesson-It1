class Tour:
    def __init__(self, id, price, days):
        self.__id = id
        self.__price = price
        self._is_booked = False
        self._client = None
        self._days = days 
    
    @property
    def id(self):
        return self.__id
    
    @property
    def price(self):
        return self.__price
    
    @price.setter
    def price(self, value):
        if value>=5000:
            self.__price = value
        else:
            print("цена не может быть ниже 5000 сом")


    def book(self, client): #бронирует тур, делает его недоступным
        pass 

    def cancel_booking(self): #отменяет бронь, делает тур доступным
        self._is_booked==True
         

    def info(self): 
        pass 

class Client:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
    
    def pay(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Ваш текущий баланс: {self.balance}")

    def add_balance(self, amount):
        if amount > 0:
            self.balance -= amount
            print(f"клиент {self.name} перевел {amount} сом.  баланс {self.balance}")
  
    def info(self):
        return f"Клиент {self.name}: баланс {self.balance} сом"
        

# Методы:
# pay(amount) — уменьшает баланс, если хватает денег;
# add_balance(amount) — пополнение счёта;
# info() — возвращает строку с именем и балансом.


class Agency:
    def init(self, name):
        self.name = name 
        self.tours = [] 
        self._income = 0  #доход агентства
 
# Методы:
# add_tour(tour) — добавляет новый тур;
# show_available_tours() — показывает все свободные туры;
# book_tour(client, tour_id) — бронирует тур для клиента;
# cancel_all_bookings() — отменяет все активные брони;
# show_status() — показывает состояние всех туров и текущую выручку.