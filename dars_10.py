kartadagi_pul=int(input("Kartadagi summani kiriting:"))
yechiladigan_pul=int(input("Yechmoqchi bo`lgan summani kiriting:"))

if yechiladigan_pul<5000:
    print("Minimal yechish summa 5000so`m")

elif yechiladigan_pul>kartadagi_pul:
    print("Hisobingizda yetarli mablag` mavjud emas")

else:
    qolgan_pul=yechiladigan_pul-kartadagi_pul
    print("Pul muvafaqiyatli yechildi")
    print("Kartadagi qolgan summa:",qolgan_pul)
