try:
    a=int(input("1-son:"))
    b=int(input("2-son:"))
    print(a/b)

except ValueError:
           print("iltimos son kiriting")

except ZeroDivisionError:
        print("0 ga bolish mumkin emas")


