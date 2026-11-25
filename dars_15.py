def user_data(first_name, last_name, age):
    print("ism:",first_name)
    print("Familiya:",last_name)
    print("yosh:",age)

ism=input("ism:")
familiya=input("familiya:")
yosh=input("yosh:")

user_data("Alisher","Olimov",27)


def find_max(a,b,c):
    if a==b==c:
        print("Eng katta son-A va B va C =",a)
    elif a==b and a>c:
        print("Eng katta son-A va B =",a)
    elif a==c and a<b:
        print("Eng katta son-A va C =",a)
    elif b==c and b>a:
        print("Eng katta son-A va B =",b)
    elif a>b and a>c:
        print("Eng katta son-A =",a)
    elif b>a and b>c:
        print("Eng katta son-B =",b)
    else:
        print("Eng katta son-C =",c)

a=int(input("A:"))
b=int(input("B:"))
c=int(input("C:"))
find_max(a,b,c)


def find_letter_count(word,letter):
    cont=word.count(letter)
    print(f'"{word}"so`zida"{letter}"dan{cont}ta bor.')
word=input("So`z kiriting:")
letter=input("Qaysi harfni qidiramiz:")
find_letter_count(word,letter)

def list_sum(my_list):
    return sum(my_list)

print(list_sum([1,2,3,4,5,6,7,8,9]))
print("Yigindi=",list_sum([1,2,3,4,5,6,7,8,9]))

def daraja(a,b):
    print(a**b)
daraja(2,3)

def daraja4(a,b,c,d):
    print(a**b,a**c,a**d)

daraja4(2,2,3,4)

def digit_count_and_sum(word):
    digits:list[int] =[int(ch)for ch in word if ch.isdigit()]
    print("Raqamlar soni:",(digits))
    print("Yigindisi:",sum(digits))

digit_count_and_sum("ab3d5k2")

def add_ringt(a,b):
    print(str(a) + str(b))

add_ringt(12,34)

def add_left(a,b):
    print(str(a) + str(b))

add_left(34,12)

def work_with_list(a):
    eng_kichik = min(a)
    yangi =[x * eng_kichik for x in a]
    print(yangi)

work_with_list([2,4,6,8])

def big_sales(sales):
 return max(sales,key=sales.get)
sales = {"yanvar":12000,"mart":6000,"aprel":15000,"sentabr":9000,"dekabr":10000}
print(big_sales(sales))

def min_max(numbers,max_num,min_num):
    print ("max mavjud:",max_num in numbers)
    print("min mavjud:",min_num in numbers)

min_max([3,7,2,9,5],9,1)

def expensiveProduct(products):
    eng_qimmat=max(products,key=lambda x: x["price"])
    print(eng_qimmat["name"])
products=[{"name":"IphoneX","price":600},{"name":"Iphone12","price":1500},{"name":"Samsung Note 9","price":800},{"name":"Samsung S10","price":1100}]
expensiveProduct(products)