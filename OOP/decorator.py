def fh():
    print("Привет ребята")

hello = fh # функция это обьект
hello()
##############

def gromko(text):
    return text.upper()

def tiho(text):
    return text.lower()

def speak(func, x):
    res = func(x)
    return res
print(speak(gromko,'как дела?'))
print(speak(tiho, 'смлорвыкгрвлоАОРПВПАСР'))    

# №№№№№№№
def dec(x):
    return x*2

def inc(x):
    return x//2

def oper(func, x):
    res = func(x)
    return res

print(oper(dec, 90))
print(oper(inc, 90))
##################3 

def before_after(func):
    def wrapper():
        print("то что может работать до")
        func()
        print('то что может работать после')
    return wrapper

@before_after
def say_hi():
    print("привет друг")


    
