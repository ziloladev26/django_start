import sqlite3
conn = sqlite3.connect('paynet.db')

cursor=conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
username TEXT,
balance INTEGER
)
""")
conn.commit()

def add_user():

    username =input("Username:")
    balance =int(input("Balance:"))

    try:

        conn.execute("INSERT INTO users(username,balance)VALUES(?,?)",

                     (username,balance)
                     )
        conn.commit()

        print("User added successful")

    except:

        conn.rollback()

        print("Error occurred")

def deposit():

    username =input ("Username:")
    amount =int(input("Amount:"))

    cursor.execute(
    "SELECT balance FROM users WHERE username = ?",
(username,)
        )

    user = cursor.fetchone()

    if user:

        try:

            conn.execute("BEGIN")

            new_balance = user[0]+amount

            cursor.execute(
                "UPDATE users SET balance=? WHERE username =?",
                (new_balance,username,)
            )
            conn.commit()


            print("Deposited successful")
            print("New balance:", new_balance)

        except:

          conn.rollback()

        print("Transaction cancelled")
    else:
        print("User not found")

def withdraw():

    username =input ("Username:")
    amount =int(input("Amount:"))

    cursor.execute(
        "SELECT balance FROM users WHERE username = ?",
    (username,)
    )
    user = cursor.fetchone()

    if user:

        balance = user[0]

        if balance >= amount:

                new_balance = balance-amount

                cursor.execute(
                    "UPDATE users SET balance = ? WHERE username = ?",
                    (new_balance,username)
                )

                conn.commit()

                print("WithdrawD successful")
                print("New balance:", new_balance)

        else:
            print("Not enough balance")

    else:
        print("User not found")

def display_users():

    cursor.execute("SELECT * FROM users")

    users = cursor.fetchall()

    print("\n---USERS---")

    for user in users:
        print(user)

while True:

    print("""
    ======PAYNET======
    1.Add User
    2.Deposit
    3.Withdraw
    4.Display Users
    5.Exit
    =================
    """)

    choice =input("Choice:")

    if choice == "1":
        add_user()

    elif choice == "2":
        deposit()

    elif choice == "3":
        withdraw()

    elif choice == "4":
        display_users()

    elif choice == "5":
        print("Program finished")
        break

    else:
        print("wrong choice")

