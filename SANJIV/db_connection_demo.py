import sqlite3

try:
     connection =sqlite3.connect("SANJIV.db")
     cursor = connection.cursor()
     cursor.execute("SELECT * FROM book ")
     print("book in the database")
     for row in cursor.fetchall():
           print(row)
except sqlite3.Error as e:
     print(f"sqlite error:{e}")
finally:
     if connection:
         connection.close()
