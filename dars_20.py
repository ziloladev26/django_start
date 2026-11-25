mehmonlar={}
print("ASTRUM mehmonxonasiga xush kelibsiz")
while True:
    print("1-Mehmon qo`shish")
    print("2-Mehmon chiqarish")
    print("3-Mehmonlar ro`yxati")
    tanlov =input("Tanlang:")
    if tanlov=="1":
        ism=input("ism:")
        xona=input("Xona raqami:")
        tur=input("Xona turi(standart/lyuks):")
        if xona in mehmonlar:
            print("Bu xona band, boshqa xona tanlang")
        else:
            mehmonlar[xona]={"ism":ism,"tur":tur}
            print("Mehmon qoshildi")
    elif tanlov=="2":
        xona=input("Qaysi xona mehmoni chiqadi:")
        del mehmonlar[xona]
    elif tanlov=="3":
        for xona, info in mehmonlar.items():
            print(info["ism"],xona,info["tur"])
