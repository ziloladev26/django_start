def hanoi(n,manba,yordamchi,manzil):
    if n==1:
        print(f"disk1:{manba}->{manzil}")
        return
    hanoi(n-1,manba,manzil,yordamchi)
    print(f"disk:{manba}->{manzil}")

    hanoi(n-1,manba,manzil,yordamchi)

hanoi(3,1,2,3)

def hanoi(n,a,b,c):
    if  n==0:
      return
    hanoi(n-1,a,c,b)

    print(a,"->",c)

    hanoi(n-1,b,a,c)

hanoi(3,1,2,3)















