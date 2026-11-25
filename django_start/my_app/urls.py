from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('qoshish/', views.talaba_qoshish, name='talaba_qoshish'),
    path('blog/', views.post_list, name='post_list'),
    path('blog/yangi/', views.post_qoshish, name='post_qoshish'),  # Agar allaqachon ulangan bo'lsa, qayta yozmang
    path('blog/', views.PostListView.as_view(), name='post_list'),
    path('blog/<slug:slug>/', views.PostDetailView.as_view(), name='post_detail'),
    path("<slug:slug>/share/", views.post_share, name="post_share"),
]
