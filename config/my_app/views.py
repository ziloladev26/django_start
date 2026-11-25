from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.


def first_view(request):
    html="""
    <h1>first page</h1>
    <h2>Asosiy bo`lim/<h2>
     <a href="second/">second page</a><br>
     
     <a href="pages/kompyuterlar"> Computers page>> </a>
     <a herf="pages/telefonlar"> Telefonlar page>> </a>
     
     """
    return HttpResponse(html)




def second_view(request):
    html="""
    <h1>Second page</h1>
    <h2>Ikkinchi bo`lim/<h2>
    <a href="../"> <<first page</a>
    """
    return HttpResponse(html)


def pages(request,page):
    if page == "kompyuterlar":
       html=f"""
       <h1>Page {page}</h1>
       <p>
        Kompyuter - bu dasturlashtiriladigan elektron qurilma bo’lib, u dastlabki ma’lumotlarni kirish sifatida qabul qiladi va natijani chiqish sifatida ishlab chiqarish uchun ko’rsatmalar to’plami (dastur) bilan qayta ishlaydi. Qurilma matematik va mantiqiy amallarni bajarib natijani foydalanuvchiga beradi yoki kelajakda foydalanish uchun saqlashi borishi ham mumkin. U raqamli va raqamli bo’lmagan ma’lumotlarni qayta ishlay oladi.
       </p>
       <h2>Bo`lim-{page}</h2>
       <a href="../"> <<first page</a>
       """
    elif page == "telefonlar":
        html=f"""
       <h1>Page {page}</h1>
       <p>Bu eng koʻp sotilgan mobil telefonlar roʻyxatidir. Eng koʻp sotilgan knopkali qurilma 2003 va 2005-yillarda chiqarilgan Nokia 1100 hamda Nokia 1110 telefonlari hisoblanadi. Ular har ikki yilda 250 million donadan ortiq sotilgan. Eng koʻp sotilgan sensor ekranli telefonlar Apple iPhone 6 va 6 Plus boʻlib, ikkalasi ham 2014-yilda chiqarilgan. Ular birgalikda 224 million donadan ortiq sotilgan. Eng koʻp sotilgan flip telefon 2004-yilda chiqarilgan Motorola RAZR V3 hisoblanadi. U 130 million donadan ortiq sotilgan. Eng koʻp sotilgan slayderli telefon 2006-yilda chiqarilgan Samsung E250 hisoblanadi. U 30 million donadan ortiq sotilgan.</p>
       <a href="../"> <<main page</a>
        """
    else :
        html=f""" 
       <h1>{page}</h1>
       """
    return HttpResponse(html)