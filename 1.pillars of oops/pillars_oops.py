
#!pillars of OOPS :-

#^ 1. Inheritance
#^ 2. polymorphism
#^ 3. encapsulation
#^ 4.Abstractions






#! 1. Inheritance :- 
                  #^ Inheriting the properties from one class into another class is called as inheristance





#! create class bank which consist of 3 class member 4 object member also create two class method and two object member
# Name
# contactno,account,mail

# class bank:
#     bank_name='SBI'
#     Branch='Vastral'
#     Branch_manager='Rahul'

#     def __init__(self,name,mail,contact,accoun_no):
#         self.NAME=name
#         self.MAIL=mail
#         self.CONTACT=contact
#         self.ACCOUNT_NO=accoun_no

#     @classmethod
#     def displaycls(cls):
#         return(cls.BANK_NAME,cls.BRANCH,cls.BRANCH_MANAGER)

#     @classmethod
#     def change_branch(cls,New_branch):
#             bank.BRANCH=New_branch
           
#     def display(self):
#         return(self.NAME,self.MAIL,self.CONTACT,self.ACCOUNT_NO)
        
#     def change_mail(self,new_mail):
#         self.MAIL=new_mail
    
#     def change_contact(self,new_contact):
#         self.CONTACT=new_contact


# class updated_bank(bank):
#     cashier='mr'
#     def __init__(self, name, mail, contact, accoun_no,adhar):
#         # self.NAME=name
#         # self.MAIL=mail
#         # self.CONTACT=contact
#         # self.ACCOUNT_NO=accoun_no
#         super().__init__(name,mail,contact,accoun_no)
#         self.ADHAR=adhar
    
#     @classmethod
#     def displaycls(cls):
#         a=super().displaycls()
#         total=a+(cls.cashier)
#         return total
        
#     #(cls.BANK_NAME,cls.BRANCH,cls.BRANCH_MANAGER,cls.cashier)
    
#     def display(self):
#         a=super().display()
#         total=a+(self.ADHAR, )
#         return total
#         #print(self.NAME,self.MAIL,self.CONTACT,self.ACCOUNT_NO,self.ADHAR)


# c1=updated_bank('ra','k@gmail','4578','45','55')
# print(c1.display())
# print(c1.displaycls())




#!multi-level inheritance 



#! create  class A acting as parent class for class B and create another class C which is actong as child class for class B 

# class A:
#     name='aman'
#     no=123
#     age=18
#     gender='Male'

# class B(A):
#     name='by'
#     no=25
#     age=20
#     gender='female'

# class c(B):
#     name='new'
#     no=42
#     age=22
#     gender='Male'



#! create a class resume 1 which consist of name, percentage, school name as object member and then create another class resume 2 
#! which inherit the properties from resum 1 and along with that have twelth percentage and college name as object member and 
#! then create another class resume 3 which inherit resume 2 class and consist of additional degree college and degree percentage
#! as object member 
 
    
# class resume1():
#     def __init__(self,name,percentage,school_name):
#         self.NAME=name
#         self.PERCENTAGE=percentage
#         self.SCHOOL_NAME=school_name

#     def display(self):
#         return(self.NAME,self.PERCENTAGE,self.SCHOOL_NAME)

# class resume2(resume1):
#     def __init__(self,name,percentage,school_name, percentage_12th, college_name):
#         super().__init__(name,percentage,school_name)
#         self.PERCENTAGE_12TH=percentage_12th
#         self.COLLEGE_NAME=college_name
    
#     def display_1(self):
#         a=super().display()
#         total=a+(self.PERCENTAGE_12TH,self.COLLEGE_NAME)
#         return total
    
#     def change_percenteg(self,new_twelth_percentage):
#         self.PERCENTAGE_12TH=new_twelth_percentage

    
# class resume3(resume2):
#     def __init__(self, name, percentage, school_name, percentage_12th, college_name,degree,degree_percentage):
#         super().__init__(name, percentage, school_name, percentage_12th, college_name)
#         self.DEGREE=degree
#         self.DEGREE_PERCENTAGE=degree_percentage

#     def display_2(self):
#         a= super().display_1()
#         total=a+(self.DEGREE,self.DEGREE_PERCENTAGE)
#         return total

# c1=resume3('sahil','80%','KSV','80%','KSV','MCA','75%')
# c2=resume2('rahul','81%','GLS','81%','GLS')
# c3=resume1('kalp','90%','GL')
# print(c1.display())
# print(c1.display_1())
# print(c1.display_2())
# print(c2.display_1())
# print(c3.display())
# c2.change_percenteg('55')
# print(c2.display_1())








#! multiple inheritance :- 

#^ Inherinting the properties from multiple parent class to single child class is called as multiple inheritance

# class A:
#     property1=10

# class B:
#     property2=20

# class C:
#     property1=30

# class D(A,B,C):
#     pass

# print(D.property1)
# print(D.property2)

#! print(D.mro())    class D(A,B,C): 
#~[<class '__main__.D'>, , ]
#~ <class '__main__.A'>
#~ <class '__main__.B'>
#~, <class '__main__.C'>,
#~ <class 'object'>

#! print(D.MRO()) class D(B,A,C) 
#~[<class '__main__.D'>, , ]
#~ <class '__main__.B'>
#~ <class '__main__.A'>
#~, <class '__main__.C'>,
#~ <class 'object'>



#! create a class login , class add followers , class instagram which inherit from class login and add followers 

# class Login:
#     def login(self):
#         while True:
#             user=input('Enter the username:')
#             if user==self.USERNAME:
#                 passw=input('Enter the password:')
#                 if passw==self.PASSWORD:
#                     print('Login Done!!!')
#                     break
#                 else:
#                     print('Incorrect password')
#             else:
#                 print('Incorrect Username')


# class followers:
#     def Add_follow(self):
#         self.ADD_FOLLOW+=1
#         print('FOLLOWER ADD')
#     def Remove_follow(self):
#         self.REMOVE_FOLLOW+=1
#         print('FOLLOWER REMOVE')

# class instagram(followers,Login):
#     def __init__(self,username,password,follower,following,no_of_post):
#         self.USERNAME=username
#         self.PASSWORD=password
#         self.FOLLOWER=follower
#         self.FOLLOWING=following
#         self.NO_OF_POST=no_of_post

# c1=instagram('kuldeep','800','500','400','0')
# c1.login()






































          
        















