from django.db import connection
from contextlib import closing
from .models import Subject, Teacher, Group, Student, Faculty, Kafedra


def dictfetchall(cursor):
    columns = [col[0] for col in cursor.description]
    return [
        dict(zip(columns, row)) for row in cursor.fetchall()
    ]


def dictfetchone(cursor):
    row = cursor.fetchone()
    if row is None:
        return False
    columns = [col[0] for col in cursor.description]
    return dict(zip(columns, row))

def get_faculties():
    return Faculty.objects.all()


def create_faculty():
    with closing(connection.cursor()) as cursor:
        cursor.execute("""SELECT * from faculty""")
        faculty = dictfetchall(cursor)
        return faculty

def get_kafedras():
    return Kafedra.objects.all()

def creat_kafedra():
    with closing(connection.cursor()) as cursor:
        cursor.execute("""SELECT * from kafedra""")
        kafedra = dictfetchall(cursor)
        return kafedra

def  get_subjects():
    with closing(connection.cursor()) as cursor:
        cursor.execute("""SELECT * from subject""",)
        subject = dictfetchall(cursor)
        return subject


def get_subject_list():
    return Subject.objects.all()

def create_subject():
    with closing(connection.cursor()) as cursor:
        cursor.execute("""INSERT INTO subject (name) VALUES (%s)""", ())

def get_teachers():
    return Teacher.objects.all()

def create_teacher():
    with closing(connection.cursor()) as cursor:
        cursor.execute("""INSERT INTO teacher (first_name,last_name,phone,age,kafedra_id) 
        VALUES (%s,%s,%s,%s)""" )

def get_teacher_list():
    return Teacher.objects.all()

def get_groups():
    return Group.objects.all()

def create_group():
    with closing(connection.cursor()) as cursor:
        cursor.execute("""INSERT INTO Group (name,faculty_id) VALUES (%s,%s,%s)""", ())

def get_group_list():
    return Group.objects.all()

def get_students():
    return Student.objects.all()

def create_student():
    with closing(connection.cursor()) as cursor:
        cursor.execute("""INSERT INTO student (first_name,last_name,phone,group_id)VALUES (%s,%s,%s,%s) """, ())


def get_student_list():
    return Student.objects.all()






