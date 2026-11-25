# importing the module
import sqlite3

#connect with the sample database
conn =sqlite3.connect("../mydb/sample.db")

#cursor object
cursor = conn.cursor()

#execute the command to fetch all the data from the table emp
cursor.execute("""
INSERT INTO clients(first_name, last_name)
VALUES('Ali','Valiyev')
""")

conn.commit()

cursor.execute("SELECT * FROM clients LIMIT 3")

#store all the fetched data in the ans variable
ans = cursor.fetchall()
for i in ans:
 print(i)

 print(cursor.fetchall())

cursor.close()
conn.close()