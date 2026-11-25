class Mashina:

    def __init__(self, nomi ,rangi):
          self.nomi = nomi
          self.rangi = rangi

    def info(self):
        print("Bu mashina",self.nomi,"rangi",self .rangi)

m1 = Mashina("BMW","qora")
m1.info()

class student:

    def __init__(self,ism,yosh):
         self.ism=ism
         self.yosh=yosh

    def info(self):
        print("Men",self.ism,",yoshim",self.yosh)


student1 = student("Ali",20)
student1.info()


class Transport:
    def __init__(self,nomi):
          self.nomi=nomi

    def harakat(self):
        print("BMW tez harakatlanmoqda")

class Mashina(Transport):
     def __init__(self,nomi,tezlik):
         super().__init__(nomi)
         self.tezlik=tezlik

     def info(self):
        print(self.nomi,self.tezlik,"km/soat yuradi")

m1=Mashina("BMW",200)

m1.harakat()
m1.info()


class Hayvon:
    def __init__(self,nomi):
        self.nomi=nomi

    def ovoz(self):
        print("Hayvon ovoz chiqarmoqda")

class It(Hayvon):
    def ovoz(self):
        print("It vovullaydi")

it1=It("Rex")
it1.ovoz()

class Kitob:
    def __init__(self,nomi,muallif):
        self.nomi=nomi
        self.muallif=muallif

    def info(self):
          print("Kitob:",self.nomi,"Muallif:",self.muallif)

ki1=Kitob("Python","Ali")
ki1.info()

class odam:
    def __init__(self,ism):
        self.ism=ism

    def gapir(self):
          print("Men gapiryapman")

class Talaba(odam):
    def __init__(self,ism,kurs):
        super().__init__(ism)
        self.kurs=kurs

    def info(self):
        print(self.ism,self.kurs,"-kurs talabasi")

t1=Talaba("Ali",2)
t1.gapir()
t1.info()

class Qush:
    def __init__(self,nomi):
        self.nomi=nomi

    def uchish(self):
        print("Qush uchmoqda")


class Burgut(Qush):
    def uchish(self):
        print("Burgut baland uchmoqda")


b1=Burgut("Simurg")
b1.uchish()

class Telefon:
    def __init__(self,model):
        self.model=model

    def info(self):
          print("Telefon:",self .model)

class Smartfon(Telefon):
    def __init__(self,model,xotira):
        super().__init__(model)
        self.xotira=xotira

    def info(self):
        super().info()
        print(self.model,self.xotira,"GB smartfon")


t1=Smartfon("IPhone",128)
t1.info()

class Hayvon:
    def __init__(self,nomi):
        self.nomi=nomi

    def ovoz(self):
        print("Hayvon ovoz chiqaradi")

class Mushuk(Hayvon):
    def ovoz(self):
        super().ovoz()
        print("Mushuk miyovlaydi")

m1=Mushuk("Mushuk")
m1.ovoz()




