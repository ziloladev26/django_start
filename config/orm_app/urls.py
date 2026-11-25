from django.urls import path
from .views import countries,index_page,index_view,get_max_salary_employee,get_dependents

urlpatterns = [
       path('countries/',countries,name='countries'),
       path('index_page/',index_page,name='orm_list'),
       path('index_view/',index_view,name='index_view'),
       path("salary/<int:top>",get_max_salary_employee,name='employee_list'),
       path('deps/<int:employee_id>',get_dependents,name='deps_list'),
]