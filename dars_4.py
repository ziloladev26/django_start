summa=int(input("xarid summasini kiriting(so`mda):"))
if summa<50000:
   print("chegirma")
   print("yakuniy narx:",summa)
elif 500000<=summa<=100000:
    chegirma=summa*0.5
    yakuniy_narx=summa-chegirma
    print("5%chegirma beriladi")
    print("yakuniy narx:",yakuniy_narx)
else:
    chegirma=summa*0.10
    yakuniy_narx=summa-chegirma
    print("10%chegirma beriladi")
    print("yakuniy narx:",yakuniy_narx)

