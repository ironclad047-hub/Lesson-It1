# #args - argument
# def add(*args):
#     total = 0
#     for i in args:
#         total+=i
#     print(total)

# add(4,5,56,6,6,6,78,7,)

# ################ **kwargs- keyword arguments
# def pets(owner, **kwargs):
#     print(owner)
#     for k,v in kwargs.items():
#         print(k,v)

# pets('Aliya', cat='felix', dog='babik', city='Bishkek', age=19)


# ######## комбинация
# def demo(*args, **kwargs):
#     print(args)
#     print(kwargs)

# demo(7836142435,1124,325, gena='Alkash')

# ####################
# class Students:
#     def __init__(self, name, **kwargs):
#         self.name = name
#         self.kwargs = kwargs
    
#     def info(self):
#         print(f"name: {self.name}")
#         for i,v in self.kwargs.items():
#             print(f"{i}:{v}")

# s = Students('Oleg', car='gelik', home='klsagjdfu')
# s.info()
# #############

# import re
# nums = []
# my_str = 'rgr4fef45ferfe567rgfrgr67898'
# number = re.findall('[0-9]+', my_str)
# for i in number:
#   nums.append(int(i))
# print(nums)
# ##########

# ########## @property
# #getter
# # setter
# # deleter
# class Teacher:
#     def __init__(self, name, phone):
#         self.name = name
#         self.__phone = phone

#     @property # мы обращаемся к методам как к атрибутам, хотя под капотом все
#     def phone(self):
#         return self.__phone
    
#     @phone.setter
#     def phone(self, value):
#         print("Септтер сработал")
#         self.__phone = value

#     @phone.deleter
#     def phone(self):
#         print("Удалили номер deleter")
#         del self.__phone

#     def info(self):
#         return f"{self.name} {self.__phone}"
    
# t = Teacher("Aly", 3824955576)
# t.phone = 45
# print(t.phone)
# del t.phone
# print(t.info)

#################3

import re

s = 'as291874961nm12h4,5j325,m4b62mn'
result = re.findall('2', s)
print(result)