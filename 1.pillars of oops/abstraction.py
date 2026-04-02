# from abc import ABC,abstractmethod

# class Parent(ABC):

#     @staticmethod
#     def wakeup():
#         print('i am from parent')
    
#     @abstractmethod
#     def income():
#         pass

# class child(Parent):
#     pass
#     @staticmethod
#     def income():
#         print('i only earn 20k')

# c1=child()















#! create a class vehicle which is abstract class and implement a abstract method that is type of vehicle inside
#! itself also create two sub classes car and truck which the implement the abstract method it own way 

# from abc import ABC,abstractmethod

# class Vehicle(ABC):


#     @abstractmethod
#     def type_ve():
#         pass

# class Car(Vehicle):

#     def type_ve():
#         print('type of vehicle is CAR')


# class Truck(Vehicle):

#     def type_ve():
#         print('type of vehicle is Truck')











#! create an abstract
#! class Bankaccount with abstract method deposit() and withdraw().
#! create subclasses: saving account and current acccount that executed the bank acccount
#! class and implement the respective methods to handle deposits and withdrawls for each account type

from abc import ABC,abstractmethod

class Bank(ABC):
    branch='vastral'

    @abstractmethod
    def deposit():
        pass

    @abstractmethod
    def withdraw():
        pass

class Saving_account(Bank):
    @staticmethod
    def deposit():
        print('money is deposit from saving')
    @staticmethod
    def withdraw():
        print('money is withdraw from saving')

class Current_account(Bank):
    @staticmethod
    def deposit():
        print('money is deposit from current')
    @staticmethod
    def withdraw():
        print('money is withdraw from current')
    
c1=Current_account()
c2=Saving_account()
c1.withdraw()
c1.deposit()
c2.withdraw()
c2.deposit()


    
      
    

