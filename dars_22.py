def sekund(func):
    def wrapper(*args,**kwargs):
        import time
        start = time.time()
        result = func(*args,**kwargs)
        end = time.time()
        print(end-start,"sekund ishladi")

        return result

    return wrapper

@sekund
def kvadrat(x):
    print("Natija:",x*x)

@sekund
def qoshish(a,b):
    print(a+b)

qoshish(5,6)

kvadrat(5)
kvadrat(9)



