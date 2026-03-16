import sqlite3

conn = sqlite3.connect("data.db")   # creates database if it doesn't exist
cursor = conn.cursor()
cursor.execute("INSERT INTO students VALUES (1, 'Rahul', 20, 'Python')")
cursor.execute("INSERT INTO students VALUES (2, 'Anita', 21, 'Data Science')")

conn.commit()