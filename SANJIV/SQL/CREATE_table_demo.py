import sqlite3

try:
     connection = sqlite3.connect("SANJIV.db")
     cursor = connection.cursor()
     create_table_query = """
        CREATE TABLE book (
        rollno INTEGER PRIMARY KEY AUTOINCREMENT,
        title VARCHAR(30),
        author VARCHAR(40),
        price DECIMAL(10,2))
         """
     cursor.execute(create_table_query)
     print("Table created successfully")
except sqlite3.Error as error:
    print(error)
finally:
    cursor.close()
    connection.close()