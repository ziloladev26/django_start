from django.urls import path
from django import blog_list
urlpatterns = [
    path('',blog_list,name='blog_list')
]



