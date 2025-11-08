import sqlite3

try:
    connection = sqlite3.connect("SANJIV.db")
    cursor = connection.cursor()
    select_all_query = "SELECT tittle,author,price from book"
    cursor.execute(select_all_query)
    results = cursor.fetchall()
    for row in results:
        print(row)
    select_book_query = "SELECT title FROM book"
    cursor.execute(select_book_query)
    tittles = cursor.fetchall()
    for tittle in tittles:
        print(tittle)
except sqlite3.Error as error:
    print(error)
finally:
    cursor.close()
    connection.close()
