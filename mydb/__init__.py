import sqlite3
database_path="sample-database(3).db"
def get_connection(database_path):
    return sqlite3(database_path)

def get_employees(database_path,employee_id):
    with get_connection(database_path) as connection:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM employee WHERE employee_id = ?", (employee_id,))
        return cursor.fetchone()

def create_employees(database_path,first_name,last_name,email):
    with get_connection(database_path) as connection:
        cursor = connection.cursor()
        cursor.execute("INSERT INTO employees(first_name,last_name,email) VALUES(?,?,?)", (first_name,last_name,email))
        connection.commit()
        return cursor.lastrowid

emp_id,first_name,last_name,email = create_employees(database_path,"Susan","Mavris","susan.mavris@sqltutorial.org")
print(emp_id,first_name,last_name,email)



