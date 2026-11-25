while True:
    rang=input("Svetafor qaysi rangda?(qizil/sariq/yashil:")

    if rang in ['qizil','sariq','yashil']:
        print("raxmat to`g`ri keladi!")
        break
    else:
        print("Xato rang!Qayta kiriting.")


import random

tasodifiy_son = random.randint(1,10)

while True:
    taxmin =int(input("son kiriting(1,10):"))

    if taxmin == tasodifiy_son:
        print("Tabriklaymiz,siz topdingiz!")
        break
    else:
        print("Noto`g`ri,qayta urinib koring.")


dostlar=[]

while True:
    ism = input("dostingizni ismini kiriting(to`xtatish uchun'stop'):")
    if ism .lower() == "stop":
           break

    dostlar.append(ism)

    print("\n Dostlaringiz ro`yxati:")

    for  d in dostlar:
         print(d)

kurs = 12600

while True:
    som=input("So`m kiriting(chiqarish uchun 0):")

    if som == "0":
        break
    dollar = int(som)/kurs
    print("dollar:",round(dollar,2))

