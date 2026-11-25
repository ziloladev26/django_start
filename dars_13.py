pochtalar=["user1@gmail.com","user2yahoo.com","user3@outlook.com"]

for email in pochtalar:
        if "@"not in email:
                print("Noto`g`ri email:",email)
        else:
                print("To`g`ri email:",email)



parollar=["password123","Qwerty!","admin","StrongPass1!"]

for parol in parollar:
        if len(parol)<8:
                print(parol,"_Juda qisqa")
        elif not any(char.isdigit() for char in parol) or not any (not char.isalnum()for char in parol):
                print(parol,"_Kuchsiz parol")
        else:
                print(parol,"_Kuchli parol")


haroratlar=[20,22,19,24,25,23,21]
orta=sum(haroratlar)/len(haroratlar)
print("o`rtacha harorat:",orta)

for h in haroratlar:
        if h>22:
                print(h,"_Iliq kun")
        else:
                print(h,"_Salqin kun")

taomlar =["Osh","Shashlik","Manti","Lag`mon"]

buyurtma =input("Nima buyurtma qilasiz?")

if buyurtma in taomlar:
        print("Buyurtmangiz qabul qilindi")
else:
        print("Kechirasiz,bunday taom yo`q ")


yoshlar=[16,21,17,30,25]

for yosh in yoshlar:
        if yosh>18:
                print(yosh,"_Yosh chegarasiga yetmagan")
        else:
                print(yosh,"_Xush kelibsiz")

xabarlar =["Yangi xabar","Bataeyasi past","Yangilash mavjud"]
for xabar in xabarlar:
        if xabar=="Bataeyasi past":
                print("Telefoningizni quvvatlang")

fayllar =["kitob.jpg","ko_jiguli.mp3","tabiat.jpg","malohat.mp3","iphone16.jpg"]

rasmlar=[]
musiqa=[]

for fayl in fayllar:
        if fayl.endswith(".jpg"):
                rasmlar.append(fayl)
        elif fayl.endswith(".mp3"):
                musiqa.append(fayl)

                print("Rasmlar;",rasmlar)
                print("Musiqa;",musiqa)


