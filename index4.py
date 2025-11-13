# Задача: Система управления 
# ты пишеш программу, которая помогает коледжу управлять студентами , предметами и оценками.
# Система должен иметь
# 1. Регистировать студентов (имя, группа, возрасть)
# 2. Добавлять предметы(название, преподователь)
# 3. Назначить студентам по предметам
# 4. Вычислять средний балл каждого студента. 
# 5. Показовать топ студентов группы.
# 6. Проверять, кто подлежить отчислению (если средний балл < 50)
def add_students(students):
    name = input('Введите имя: ').title().strip()
    group = input("Выберите группу: ").upper()
    try:
        age = int(input("Введите возраст: "))
    except ValueError:
        print("Вводите только числа!")
        return
    if name in students:
        print("такой уже существует")
        return
    students[name] = {'группа':group, 'возраст': age}
    print(f"Студент {name} успешно зарегистирован")

def add_subject(subjects):
    name = input("Введите название предмета: ")
    teacher = input("Введите имя и фамилие препода")
    if name in subjects:
        print("Такой предмет уже есть")
        return
    subjects[name] = teacher
    print(f"Предмет {name} добавлен. Препод {teacher}")

def add_mark(students,subjects):# Функция оценки студенту по предмету
    name = input("имя студента").title().strip()
    if name not in students:
        print("Такого такого студента нет")
        return
    subject = input("выберите прелмет:").title().strip()
    if subject not in subjects:
        print("нет такого предмета") 
        return
    try:
        mark = int(input("Введите оценку (0-100): "))
    except ValueError:
        print("Ошибка! введите только число")
        return
    if mark < 0 or mark > 100:
        return
    students[name]["оценки"][subjects] = mark
    print(f"{name}")

        

def show_students_info(students):
    pass
def calculate_average(markers):
    pass
def show_top_students(students):
    pass
def expel_students(students):
    pass
students = {}
subjects = {}
while True:
    print("""
    1. Регистировать студентов (имя, группа, возрасть).
    2. Добавлять предметы(название, преподователь).
    3. Назначить студентам по предметам.
    4. Вычислять средний балл каждого студента. 
    5. Показовать топ студентов группы.
    6. Проверять, кто подлежить отчислению (если средний балл < 50).
    0. Выйти""")
    choice = input("Выберите пункт меню: ")
    if choice == '1':
        add_students(students)
    elif choice == '2':
        add_subject(subjects)
    elif choice == '3':
        add_mark(students,subjects)
    elif choice == '4':
        show_students_info(students)
    elif choice == '5':
        show_top_students(students)
    elif choice == '6':
        expel_students(students)
    elif choice == '0':
        break
    else:
        print("Ошибка!, ")
    
    
    
        
    
