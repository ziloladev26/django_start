class oson1:
    def __init__(self,a):
        self.a = a

    def output_a(self):
            print(self.a)

obj = oson1(5)
obj.output_a()

class oson2:
    def __init__(self,a,b):
        self.a = a
        self.b = b

    def summa(self):
        print(self.a+self.b)

obj = oson2(3,7)
obj.summa()

class oson3:
    def __init__(self,a):
        self.a = a

    def plus_minus(self):
        if self.a>0:
            print("Musbat")
        elif self.a<0:
            print("Manfiy")
        else:
            print("0")

obj = oson3(-5)
obj.plus_minus()


class oson4:
    def __init__(self,a):
        self.a = a

    def odd_even(self):
        if self.a%2==0:
            print("Juft")
        else:
            print("Toq")

obj = oson4(8)
obj.odd_even()

class oson5:
    def __init__(self,a,b):
        self.a = a
        self.b = b

    def daraja(self):
        print(self.a**self.b)

obj = oson5(2,3)
obj.daraja()

class MyClass6:
    def __init__(self):
        self.words=[]

    def add_word(self,word):
        self.words.append(word)

    def remove(self,word):
        if word in self.words:
            self.words.remove(word)

obj=MyClass6()
obj.add_word("salom")
obj.add_word("python")
obj.remove("salom")

print(obj.words)

class MyClass7:
    def __init__(self):
        self.myDict={}

    def add_elem(self,key,val):
        if key not in self.myDict:
            self.myDict[key]=val

    def update_elem(self,key,val):
        if key in self.myDict:
            self.myDict[key]=val

obj = MyClass7()
obj.add_elem("a",5)
obj.update_elem("a",10)

print(obj.myDict)

class MyClass8:
    def __init__(self,numbers):
        self.numbers=numbers

    def compare_lists(self,new_list):
        if sum(self.numbers)>sum(new_list):
            print(self.numbers)
        else:
            print(new_list)

obj = MyClass8([1,2,3,])
obj.compare_lists([5,1])

class MyClass9:
    def __init__(self,list1,list2):
        self.list1=list1
        self.list2=list2

    def list1_max(self):
        return max(self.list1)

    def list2_max(self):
        return max(self.list2)

    def sum_of_two_max(self):
        print(self.list1_max()+self.list2_max())

obj = MyClass9([3,7,2],[5,1,9])
obj.sum_of_two_max()

class MyClass10:
    def __init__(self,numbers):
        self.numbers=numbers

    def divide(self,d):
        result=[]

        for n in self.numbers:
            if n%d == 0:
                result.append(n)

            return result
obj=MyClass10([2,4,5,6,8,9])
print(obj.divide(2))


