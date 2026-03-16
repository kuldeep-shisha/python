import sqlite3
var=sqlite3.connect('data.db')
var1=var.cursor()
var1.execute('''CREATE TABLE students (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    age INT,
    course VARCHAR(50)
);''')
var.commit()
var.close()