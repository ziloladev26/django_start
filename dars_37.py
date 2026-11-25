import sqlite3
from contextlib import closing
database_path = r"C:\Users\user\Downloads\saple.db"

def get_connection(database_path):
    return closing(sqlite3.connect(database_path))

def create_employee(database_path,first_name,last_name):
    with get_connection(database_path)as connection:
        cursor = connection.cursor()
        cursor.execute("INSERT INTO employees(first_name,last_name) VALUES(?,?)",(first_name))
        connection.commit()
        return cursor.lastrowid

def get_employee(database_path,employee_id):
    with get_connection(database_path)as connection:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM employees WHERE employee_id = ?",(employee_id,))
        return cursor.fetchone()

def update_employee(database_path,employee_id,):
    with get_connection(database_path)as connection:
        cursor = connection.cursor()

        if cursor.execute("UPDATE employees SET first_name = ? WHERE employee_id = ?",(employee_id)):

            if cursor.execute("UPDATE employees SET last_name = ? WHERE employee_id = ?",(employee_id)):
                connection.comit()

def delete_employee(database_path,employee_id):
    with get_connection(database_path)as connection:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM employees WHERE employee_id = ?",(employee_id,))
        connection.commit()

#Insert a new employee
author_id =("sample.db","employees",)

#Retrive the employee
employees=("sample.db","employees",101,"employees_id")
print(employees)

#Delete the employee
print("sample.db","employees",101)
