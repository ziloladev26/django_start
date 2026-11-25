from itertools import count

def check_password(func):
 def wrapper():
    parol=input("parol kiriting:")

    if parol=="1234":
         func()
    else:
       print("parol xato")


 return wrapper


@check_password
def secret():
    print("Xush kelibsiz admin")


secret()

def counter(func):
    count = 0

    def wrapper():
        nonlocal count
        count+=1
        print(count,"marta ishlaydi")
        func()

    return wrapper

@counter
def hello():
    print("salom")

hello()
hello()
hello()

def my_decorator(func):

   def wrapper(*args, **kwargs):
       print("funksiya boshlandi")

       result=func(*args, **kwargs)

       print("funksiya tugadi")

       return result

   return wrapper

@my_decorator
def add(a,b):
    print(a+b)

add(3,5)

