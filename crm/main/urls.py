from django.urls import path
from .views import home_page,login_page,logout_page,faculty_create,faculty_edit,faculty_delete,faculty_list,kafedra_edit,kafedra_list,kafedra_create,kafedra_delete,subject_create,subject_edit,subject_list,subject_delete,teacher_create,teacher_edit,teacher_list,teacher_delete,group_create,group_edit,group_list,group_delete,student_create,student_edit,student_list,student_delete,account_page


urlpatterns =[

    path('',home_page, name='home_page'),
    path('account/',account_page, name='account_page'),
    path('login_page/',login_page, name='login_page'),
    path('logout_page/',logout_page, name='logout_page'),

    path('faculty/create/',faculty_create, name='faculty_create'),
    path('faculty/<int:pk>/edit/',faculty_edit, name='faculty_edit'),
    path('faculty/<int:pk>/delete/',faculty_delete, name='faculty_delete'),
    path('faculty/list/',faculty_list, name='faculty_list'),

    path('kafedra/create/',kafedra_create, name='kafedra_create'),
    path('kafedra/<int:pk>/edit/',kafedra_edit, name='kafedra_edit'),
    path('kafedra/<int:pk>/delete/',kafedra_delete, name='kafedra_delete'),
    path('kafedra/list/',kafedra_list, name='kafedra_list'),

    path('subject/create/',subject_create, name='subject_create'),
    path('subject/<int:pk>/edit/',subject_edit, name='subject_edit'),
    path('subject/<int:pk>/delete/',subject_delete, name='subject_delete'),
    path('subject/list/',subject_list, name='subject_list'),

    path('teacher/create/',teacher_create, name='teacher_create'),
    path('teacher/<int:pk>/edit/',teacher_edit, name='teacher_edit'),
    path('teacher/<int:pk>/delete/',teacher_delete, name='teacher_delete'),
    path('teacher/list/',teacher_list, name='teacher_list'),

    path('gruop/create/',group_create, name='group_create'),
    path('gruop/<int:pk>/edit/',group_edit, name='group_edit'),
    path('gruop/<int:pk>/delete/',group_delete, name='group_delete'),
    path('gruop/list/',group_list, name='group_list'),

    path('student/create/',student_create, name='student_create'),
    path('student/<int:pk>/edit/',student_edit, name='student_edit'),
    path('student/<int:pk>/delete/',student_delete, name='student_delete'),
    path('student/list/',student_list, name='student_list')

]