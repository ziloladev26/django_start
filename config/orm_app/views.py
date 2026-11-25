from django.shortcuts import render
from .models import Countries,Employees,Locations,Jobs,Dependents
from django.http import HttpResponse
from django.db.models import Q,Count
# MVT - Model,Views,Templates

def home(request):
    return render(request,"index.html")

def index_view(request):
    return render(request,"index.html")


def get_max_salary_employee(request,top):
         queryest = Employees.objects.all().order_by('-salary')[:top]
         return render(request,"max_salary.html",{"max_salary":queryest})


def countries(request):
    queryest= Countries.objects.filter(country_name__startswith='I')
    print(queryest.query)
    country_list = ""
    for c in queryest:
        country_list += f"<li>{c.country_name}</li>",
        return HttpResponse (f"<ol>{country_list}</ol>")

def orm_list(request):
    queryest = Employees.objects.values("job_id").annotate(xodim_soni=Count("*"))

    for i in queryest:
       print(i)

    return HttpResponse ("ok")

def index_page(request):
     return render(request,"index.html")

def locations(request):
    queryest = Locations.objects.all()
    return render(request,"locations.html",{"locations":'queryset'})

def jobs(request):
    queryest = Jobs.objects.all()

def get_dependents(request,employee_id):
    queryest = Dependents.objects.all().filte(employee=employee_id)
    employee= Employees.objects.get(employee_id=employee_id)
    context ={"deps":queryest,"employee":employee}
    return render(request,"dependents.html",{"dependens":'queryset'})