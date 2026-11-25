class BankAccount:
    def __init__(self,balance):
        self.balance=balance

    def deposit(self,amount):
        if amount>0:
            self.balance+=amount
            print("Pul qo`shildi")
        else:
            print("Xato summa")

    def withdraw(self,amount):
        if amount >0 and self.balance >= amount:
            self.balance-=amount
            print("Pul olindi")
        else:
            print("Yetarli mablag` yo`q")

    def chek_balance(self):
        print("Balance:",self.balance)

acc=BankAccount(100)

acc.deposit(50)
acc.withdraw(30)
acc.chek_balance()


class Rectangle:
    def __init__(self,length,width):
        self.length=length
        self.width=width

    def area(self):
        print("Area:",self.length * self.width)

    def perimeter(self):
        print("Perimeter:",2*(self.length + self.width))

    def is_squere(self):
        if self.length == self.width:
            print("Kvadrat")
        else:
            print("To`g`ri to`rtburchak")

r1=Rectangle(5,3)

r1.area()
r1.perimeter()
r1.is_squere()

class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
        self.grades=[]

    def add_grade(self,grade):
        self.grades.append(grade)

    def calculate_average(self):
        return sum(self.grades)/len(self.grades)

    def print_summary(self):
        print("Isim:",self.name)
        print("Yosh:",self.age)
        print("O`rtacha:",self.calculate_average())

s1=Student("Ali",20)

s1.add_grade(5)
s1.add_grade(4)
s1.add_grade(5)

s1.print_summary()

class Circle:
    def __init__(self,radius):
        self.radius=radius

    def area(self):
        print("Area:",3.14 * self.radius * self.radius)

    def circumference(self):
        print("Length:",2 * 3.14* self.radius)

c1=Circle(5)

c1.area()
c1.circumference()


class Book:
    def __init__(self,title,author):
        self.title=title
        self.author=author
        self.current_page = 0

    def open(self,page):
        self.current_page=page
        print("Kitob",page,"-betdan ochildi")

    def turn_page(self):
        self.current_page+=1
        print("Keyingi bet:",self.current_page)

    def restart(self):
        self.current_page = 0
        print("Kitob boshiga qaytdi")

b1=Book("Python","Ali",)

b1.open(10)
b1.turn_page()
b1.turn_page()
b1.restart()

class Dog:
    total_dogs=0

    def __init__(self,name):
        self.name=name
        Dog.total_dogs+=1

    @classmethod
    def get_total(cls):
        print("Jami itlar:",cls.total_dogs)

d1=Dog("Rex")
d2=Dog("Bobik")

Dog.get_total()

class Computer:
    total_Computers = 0
    computers_list = []

    def __init__(self,name):
        self.name=name

    @classmethod
    def add_computer(cls,computer):
        cls.computers_list.append(computer)
        cls.total_Computers+=1

c1 = Computer("HP")
c2 = Computer("Dell")

Computer.add_computer(c1)
Computer.add_computer(c2)

print("Jami:",Computer.total_Computers)
print("List:",[c.name for c in Computer.computers_list])

class Employee:
    total_employees = 0
    employee_list = []

    def __init__(self,name):
        self.name=name

    @classmethod
    def hire_employee(cls,employee):
        cls.employee_list.append(employee)
        cls.total_employees+=1

e1 = Employee("Ali")
e2 = Employee("Vali")

Employee.hire_employee(e1)
Employee.hire_employee(e2)

print("Jami:",Employee.total_employees)
print("List:",[e.name for e in Employee.employee_list])

class Television:
    average_screen_size = 0
    total_tvs = 0

    def __init__(self,size):
         self.size = size

    @classmethod
    def update_average_screen_size(cls,tv):
        cls.total_tvs += 1
        cls.average_screen_size = ((cls.average_screen_size*(cls.total_tvs-1)+tv.size)/cls.total_tvs)

t1 = Television(40)
t2 = Television(50)

Television.update_average_screen_size(t1)
Television.update_average_screen_size(t2)

print("o`rtacha ekran:",Television.average_screen_size)

class Course:
    total_courses = 0
    courses_list = []

    def __init__(self,name):
        self.name=name

    @classmethod
    def add_course(cls,course):
        cls.courses_list.append(course)
        cls.total_courses +=1

c1= Course("Python")
c2 = Course("Java")

Course.add_course(c1)
Course.add_course(c2)

print("Jami kurslar:",Course.total_courses)
print("List:",[c.name for c in Course.courses_list])

class Math:
    @staticmethod
    def multiply(a,b):
        return a*b

natija = Math.multiply(3,5)
print(natija)

class Temperature:
    @staticmethod
    def celsius_to_fahrenheit(c):
        return (c*9/5)+32

natija = Temperature.celsius_to_fahrenheit(10)
print(natija)

class Distance:
    @staticmethod
    def miles_to_kilometers(miles):
        return miles * 1.609

print(Distance.miles_to_kilometers(1))
print(Distance.miles_to_kilometers(5))

class Utility:
    @staticmethod
    def is_even(n):
        return n % 2 == 0

print(Utility.is_even(4))
print(Utility.is_even(7))

class Time:
    @staticmethod
    def seconds_to_minutes(seconds):
        minutes = seconds//60
        remaining_seconds = seconds % 60
        return (minutes,remaining_seconds)


print(Time.seconds_to_minutes(130))



