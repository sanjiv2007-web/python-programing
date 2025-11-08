import sqlite3

try:
    connection = sqlite3.connect("SANJIV.db")
    cursor = connection.cursor()
    insert_data_query = """
                        INSERT INTO book(title,author,price) VALUES (?,?,?)
                        """
    book=[
        ("onceupontime","derfinstarish",55),
        ("rajathiraja", "vishalkumar",65),
        ("jonish","unni",42)
    ]
    cursor.execute(insert_data_query, book)
    connection.commit()
    print("book data inserted successfully")
except sqlite3.Error as error:
    print(error)
finally:
    cursor.close()
    connection.close()