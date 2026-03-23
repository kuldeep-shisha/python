import sqlite3
import random
from datetime import date
#* create a class bank with 4 object member along with display method

# def table():
#     data=sqlite3.connect('TESTYANTRA.db')
#     cursor=data.cursor()
#     # --------------MAIN EMPLOYEE TABLE-----------------
#     cursor.execute('''CREATE TABLE EMPLOYEE(EMPID INTEGER,ENAME VARCHAR, DEPARTMENT VARCHAR ,MOBILENUMBER NUMBER ,SALARY NUMBER,JD DATE) ''')
#     # --------------SALES DEPARTMENT----------------
#     cursor.execute('''CREATE TABLE SALES(EMPID INTEGER,ENAME VARCHAR , DEPARTMENT VARCHAR ,MOBILENUMBER NUMBER ,SALARY NUMBER,JD DATE,MANAGER VARCHAR) ''')
#     # --------------HR DEPARTMENT--------------------
#     cursor.execute('''CREATE TABLE HR(EMPID INTEGER,ENAME VARCHAR , DEPARTMENT VARCHAR ,MOBILENUMBER NUMBER ,SALARY NUMBER,JD DATE,MANAGER VARCHAR)''')
#     # --------------IT DEPARTMENT--------------------
#     cursor.execute('''CREATE TABLE IT(EMPID INTEGER,ENAME VARCHAR  , DEPARTMENT VARCHAR ,MOBILENUMBER NUMBER ,SALARY NUMBER,JD DATE,MANAGER VARCHAR) ''')

#     data.commit()
#     data.close()

# table()

# def insert_data(obj):
#         data=sqlite3.connect('TESTYANTRA.db')
#         cursor=data.cursor()
#         cursor.execute("INSERT INTO EMPLOYEE (ENAME,DEPARTMENT,MOBILENUMBER,SALARY,JD) VALUES (?,?,?,?,?)",(obj.ENAME, obj.DEPARTMENT, obj.MOBNUMBER, obj.SALARY, obj.JD))       

#         if obj.DEPARTMENT.upper() == 'HR':
#             cursor.execute(
#             "INSERT INTO HR (ENAME, DEPARTMENT, MOBILENUMBER, SALARY, JD, MANAGER) VALUES (?, ?, ?, ?, ?, ?)",
#             (obj.ENAME, obj.DEPARTMENT, obj.MOBNUMBER, obj.SALARY, obj.JD, obj.MANAGER))
#         elif obj.DEPARTMENT.upper() == 'SALES':
#             cursor.execute(
#             "INSERT INTO SALES (ENAME, DEPARTMENT, MOBILENUMBER, SALARY, JD, MANAGER) VALUES (?, ?, ?, ?, ?, ?)",
#             (obj.ENAME, obj.DEPARTMENT, obj.MOBNUMBER, obj.SALARY, obj.JD, obj.MANAGER))
        
#         elif obj.DEPARTMENT.upper() == 'IT':
#             cursor.execute(
#             "INSERT INTO IT (ENAME, DEPARTMENT, MOBILENUMBER, SALARY, JD, MANAGER) VALUES (?, ?, ?, ?, ?, ?)",
#             (obj.ENAME, obj.DEPARTMENT, obj.MOBNUMBER, obj.SALARY, obj.JD, obj.MANAGER))
#         data.commit()
#         data.close()



class Company:
    Manager={'SALES': 'Rahul', 'IT':'Keya','HR':'Smit'}
    Location='Navrangpura'

    def __init__(self,ename,department,mobnumber,salary):
        self.EMPID=random.randint(1000,9000)
        self.ENAME=ename
        self.DEPARTMENT=department
        self.MOBNUMBER=mobnumber
        self.JD=date.today()
        self.SALARY=salary
        self.MANAGER=Company.Manager[self.DEPARTMENT]
        # insert_data(self)
        print('DATA INSERTED SUCESSFULLY')



while True:
    print('choose menu')
    print('1. Insert data')
    print('2. Salary Update')
    print('3. Display all Data')
    print('4. Delete Employee')
    print('5.Exit')

    Choice=input('enter your Chice :')

    if Choice=='1':
       ename = input("Enter employee name: ")
       department = input("Enter department (HR/SALES/IT): ").upper()
       mob = int(input("Enter mobile number: "))
       salary = int(input("Enter salary: "))
       obj = Company(ename, department, mob, salary)

       data=sqlite3.connect('TESTYANTRA.db')
       cursor=data.cursor()
       cursor.execute("INSERT INTO EMPLOYEE (EMPID ,ENAME,DEPARTMENT,MOBILENUMBER,SALARY,JD) VALUES (?,?,?,?,?,?)",(obj.EMPID,obj.ENAME, obj.DEPARTMENT, obj.MOBNUMBER, obj.SALARY, obj.JD))       

       if obj.DEPARTMENT.upper() == 'HR':
           cursor.execute(
           "INSERT INTO HR (EMPID ,ENAME, DEPARTMENT, MOBILENUMBER, SALARY, JD, MANAGER) VALUES (?,?, ?, ?, ?, ?, ?)",
           (obj.EMPID ,obj.ENAME, obj.DEPARTMENT, obj.MOBNUMBER, obj.SALARY, obj.JD, obj.MANAGER))


       elif obj.DEPARTMENT.upper() == 'SALES':
           cursor.execute(
           "INSERT INTO SALES (EMPID ,ENAME, DEPARTMENT, MOBILENUMBER, SALARY, JD, MANAGER) VALUES (?,?, ?, ?, ?, ?, ?)",
           (obj.EMPID,obj.ENAME, obj.DEPARTMENT, obj.MOBNUMBER, obj.SALARY, obj.JD, obj.MANAGER))

        
       elif obj.DEPARTMENT.upper() == 'IT':
           cursor.execute(
           "INSERT INTO IT (EMPID ,ENAME, DEPARTMENT, MOBILENUMBER, SALARY, JD, MANAGER) VALUES (?,?, ?, ?, ?, ?, ?)",
           (obj.EMPID,obj.ENAME, obj.DEPARTMENT, obj.MOBNUMBER, obj.SALARY, obj.JD, obj.MANAGER))

       data.commit()
       data.close()
    
    elif Choice=='2':
        pass
    elif Choice=='3':
        tab=input('Enter a table name')
        data=sqlite3.connect('TESTYANTRA.db')
        cursor=data.cursor()
        cursor.execute(f"select * from {tab.upper()}")

        for i in cursor:
            print(i)

    elif Choice=='4':
        empid=int(input('Enter Employee ID :'))


    elif Choice=='5':
        break
 
          
    


