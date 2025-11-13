#Написать функцию concert_booking(concerts, services), которая:
#  1. Спрашивает у пользователя имя и возраст.
#  2. Позволяет покупать билеты (пока не введёт стоп).
#  3. Проверяет: есть ли концерт в списке, хватает ли билетов, подходит ли возраст.
#  4. Если всё ок → спросить количество билетов.
#  5. После выбора концерта → спросить, нужны ли дополнительные услуги (несколько через запятую).
#  • Стоимость каждой услуги × число билетов.
#  6. Сохранить заказ (концерт, билеты, услуги, цена).
#  7. Если сумма всех заказов > 50000 сом, то скидка 25%.
#  8. В конце вывести:
#  • список всех заказов (с услугами), итоговую сумму (со скидкой или без), остаток билетов.
# def concert_booking(concerts, services):
#     total = 0
#     orders = []
#     name = input("Ваше имя: ")
#     age = int(input("Ваше возраст: "))
#     while True:
#         concert_name = input("Введите название концерта (или стоп для завершения):")
#         if concert_name.lower() == 'стоп':
#             break

#         if concert_name not in concerts:
#             print("Такого концерта нет")
#             continue

#         concert = concerts[concert_name]
        
#         #проверка возраста
#         if age < concert["возраст"]:
#             print(f"Возрастное ограчение: {concert["возраст"]}+. Вам нельзя на этот концерт ")
#             continue
         
#         # Проверка билетов
#         print(f"Доступно билетов: {concert["билеты"]}")
#         try:
#             count = int(input("Сколько билетов хотите купить?:"))
#         except ValueError:
#             print("Введите только числа")
#             continue
#         if count <= 0:
#             print("количество должна быть положительным")
#             continue

#         if count > concert["билеты"]:
#             print("Недостаточно билетов!")
#             continue
#         # Дополнительные услуги
#         print("\n Доступные услуги:")
#         for service_name, service_price in services:
#             print(f"-{service_name}: {service_price}сом")
        
#         service_name = input("Введите услуги:")

#         choosen_services = []
        






# concerts = {
#     "Рок-фестиваль": {"цена": 4000, "билеты": 50, "возраст": 16},
#     "Джазовый вечер": {"цена": 3000, "билеты": 40, "возраст": 12},
#     "Классика в зале": {"цена": 2500, "билеты": 30, "возраст": 0},
#     "Поп-шоу": {"цена": 5000, "билеты": 20, "возраст": 10}
# }

# services = {
#     "VIP-место": 2000,
#     "Сувенир": 1000,
#     "Backstage-проход": 5000
# } 
# concert_booking(concerts, services)



class Student:
    def __init__(self, name, group):
        self.name = name 
        self.group = group
        self.courses = [] # список курсов 

    def enroll(self, course):
        if course not in self.courses:
            self.courses.append(course)
            course.add_student(self)
            return f"{self.name} успешно записан на {course}"
    
class Courses:
    def __init__(self, name):
        self.name = name 
        self.students = [] # список студентов

    def add_student(self, student):
        if student not in self.students:
            self.students.append(self)
            return f"{student.name} успешно добавлен курс: {self.name}"

student1 = Student("Баястан", 'pks')
student2 = Student("Рамиль", 'pks')
course = Courses("English")


print(student1.enroll(course))
print(student2.enroll(course))

print("Студент успешно запишен на курс English")
for student in course.students:
    print(student.name)