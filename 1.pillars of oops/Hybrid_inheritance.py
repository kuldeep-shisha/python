
#! Hybrid Inheritance :-       


# class A:
#     name_1='A'
# class B(A):
#     name='B'
# class C(A):
#     name='C'
# class D(C,B):
#     pass
# # class D(B,C):
# #     pass
# print(D.name_1)





#!                                                        

# class Department:
#     D_id=10
#     D_name='Electrical'

# class Student(Department):
#     def __init__(self,name,m_no):
#         self.NAME=name
#         self.M_NO=m_no

# class Faculty(Department):
#     def __init__(self,name,m_no):
#         self.NAME=name
#         self.M_NO=m_no


#! create class college which is acting as super class for department of CS and Department of IT and further class student 
#! is child class for class IT & CS    


# class College:
#     c_name='GLS'
#     C_code=130
#     C_location='Ahmedabad'

#     @classmethod
#     def displayCLG(cls):
#         return(cls.c_name,cls.C_code,cls.C_location)

# class CS(College):
#     CS_HOD='sahil'
#     CS_code=102
#     CS_faculty=5

#     @classmethod
#     def displayCS(cls):
#         return(cls.CS_code,cls.CS_faculty,cls.CS_HOD) 

# class IT(College):
#     IT_HOD='Kalp'
#     IT_code=112
#     IT_faculty=7

#     @classmethod     
#     def displayIT(cls):
#         return(cls.IT_code,cls.IT_faculty,cls.IT_HOD) 

# class Student(CS,IT):
#     def __init__(self,S_id,name,D_name,):
#         self.S_ID=S_id
#         self.NAME=name
#         self.D_NAME=D_name
    
#     def display(self):
#         b=super().displayCLG()
#         if self.D_NAME=='CS':
#             a=super().displayCS()
#             return(self.S_ID,self.NAME,self.D_NAME) + a + b
#         else:
#             a=super().displayIT()
#             return(self.S_ID,self.NAME,self.D_NAME) + a + b
    
# s1=Student('10','keya','CS')
# s2=Student('12','smit','IT')
# print(s1.display())
# print(s2.display())






#! Create a Python class called BankAccount with attributes for account number, account holder name, and balance. 
#! Include methods to deposit money, withdraw money, and check current balance. Create a subclass called   
#! SavingsAccount that adds an interest rate attribute and includes a method to apply interest to the balance. 

# class Bank_account:
#     def __init__(self,acc_num,name,balance):
#         self.ACC_NUM=acc_num
#         self.NAME=name
#         self.BALANCE=balance

#     def current_balance(self):
#         return(self.BALANCE)
    

#     def deposit_money(self,depo_amount):
#         self.BALANCE=self.BALANCE+depo_amount
#         print(f'{depo_amount} Add to your account {self.ACC_NUM}')
    
#     def withdraw_money(self,withdra_amount):
#         self.BALANCE=self.BALANCE-withdra_amount
    
# class SavingACCount(Bank_account):
#     Interest_rate=5

#     def add_interest(self):
#         self.BALANCE=self.BALANCE+(self.BALANCE*(self.Interest_rate/100))
#         print(f'Interest added in your account your current balance is {self.BALANCE}')

# c1=Bank_account('124','j',12500)
# print(c1.current_balance())
# c1.deposit_money(500)
# print(c1.current_balance())
# c2=SavingACCount('111','ki',12000)
# c2.add_interest()







#! Create a Python class called Vehicle with attributes for make, model, and year. Create two subclasses:Car(adds trunk size attribute)
#! and Truck (adds payload capacity attribute). Each subclass should implement a method to display complete vehicle details. 
        

# class Vehicle:
#     c_model='car'
#     t_model='truck'
#     year=2025

# class car(Vehicle):
#     tank_size='10L'
#     @classmethod
#     def display(cls):
#         return(cls.tank_size,cls.c_model,cls.year)

# class truck(Vehicle):
#     payload_size='2 TON'
#     @classmethod
#     def display(cls):
#         return(cls.payload_size,cls.t_model,cls.year)

# c1=car()
# print(car.display())
# print(truck.display())





#! Create a Python class called ElectronicsProduct with attributes for product ID, name, and price. Include 
#! methods to apply discount and calculate final price. Create a subclass called WashingMachine that adds a 
#! warranty period attribute and includes a method to extend the warranty period. 

# class Product:
#     def __init__(self,p_id,p_name,p_price):
#         self.P_ID=p_id
#         self.P_NAME=p_name
#         self.P_PRICE=p_price

#     def discount(self,discount_percentage):
#         self.P_PRICE=self.P_PRICE-(self.P_PRICE*discount_percentage/100)
#         return(f'your final price is {int(self.P_PRICE)}')

# class washing_machine(Product):
#     def __init__(self,p_id,p_name,p_price,warrenty_period):
#         super().__init__(p_id,p_name,p_price)
#         self.WARRANTY_PERIOD=warrenty_period
    
    
#     def add_warranty(self,add_warranty_year):
#         self.WARRANTY_PERIOD+=add_warranty_year
#         return(f'Warranty period is updates and your updated warranty period is {self.WARRANTY_PERIOD}')

# p1=washing_machine('101','waching machine',30000,5)
# print(p1.discount(10))
# print(p1.add_warranty(5))







#! Create a Python class called Building with attributes for address, number of floors, and total area. Create two 
#! subclasses: ResidentialBuilding (adds number of apartments and rent per apartment)and 
#! CommercialBuilding(adds office space area and rent per square foot).Each subclass should include a method to calculate total rent 







        