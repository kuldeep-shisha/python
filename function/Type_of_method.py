 
#! types of method:

#^ There are three types of method  
                                    #^ 1. class method 
                                    #^ 2. object method 
                                    #^ 3. static method




#!class method:

#^ the methods which are used to access and modify class members are called as class method

#^ passing @classmethod decorator is mandatory.passing cla as first parameter is mandatory.it will take address of class by default


      #! syntax :-
                #^class cname:
                #^
                #^
                #^ @classmethod
                #^ def mname(cls,args):
                #^      <----S.B.---->
                #^
                #^ @classmethod
                #^ def mname(cls,new):
                #^          cls.var=new
                #^
                #^ obj=cname(val)





# class qspider:
#     BRANCH='Ahmedabad'
#     TIMING='10 to 8'
#     NO_OF__CLASS=6

#     def __init__(self,name,course,degree):
#         self.NAME=name
#         self.COURSE=course
#         self.DEGREE=degree

#     @classmethod
#     def display(cls):
#         print(cls.BRANCH,cls.TIMING,cls.NO_OF__CLASS)
    
#     @classmethod
#     def change_timing(cls,new_timing):
#         qspider.TIMING=new_timing

# qspider.display()
# qspider.change_timing('10 to 6')
# qspider.display()







#! 2. object method:
                #^ the methods which are used to access and modify object members are called as object method
                #^ passing self as first parameters is mandotory. It will object address by default.


        #! Syntax :-
                #^ class cname:
                #^          def __init__(self,Var 1,var 2,....., Var N)
                #^
                #^
                #^          Def mname(self):
                #^                  Print(args)
                #^
                #^          def mname(self,new):
                #^                  self.var=new
                #^
                #^
                #^ Obj=cname(val1,val2,...., valN)
                #^ obj.mname()



#! example :-

# class qspider:
#     BRANCH='Ahmedabad'
#     TIMING='10 to 8'
#     NO_OF__CLASS=6

#     def __init__(self,name,course,degree):
#         self.NAME=name
#         self.COURSE=course
#         self.DEGREE=degree

#     @classmethod
#     def display(cls):
#         print(cls.BRANCH,cls.TIMING,cls.NO_OF__CLASS)
    
#     @classmethod
#     def change_timing(cls,new_timing):
#         qspider.TIMING=new_timing

#     def display(self):
#         print(self.NAME,self.COURSE,self.DEGREE)
    
#     def CHANGE_COURSE(self,new_course):
#         self.COURSE=new_course

# s1=qspider('kalp','Python','MCA')
# s2=qspider('smit','JAVA','MTECH')

# s1.display()
# s1.CHANGE_COURSE('MERN')
# s1.display()

# s2.display()
# s2.CHANGE_COURSE('TESTING')
# s2.display()






#! create a class bank which consist of bank name, branch, branch manager, and
#!  create three object which consist of customer name , mail id, contact no and balance
#! as object members also implement two class methods and three object methods for the example


# class bank:
#     BANK_NAME='CANARA'
#     BRANCH='Memnagar'
#     BRANCH_MANAGER='Rahul'

#     def __init__(self,name,mail,contact,balance):
#         self.NAME=name
#         self.MAIL=mail
#         self.CONTACT=contact
#         self.BALANCE=balance

#     @classmethod
#     def displaycls(cls):
#         print(cls.BANK_NAME,cls.BRANCH,cls.BRANCH_MANAGER)

#     @classmethod
#     def change_branch(cls,New_branch):
#             bank.BRANCH=New_branch

#     def display(self):
#         print(self.NAME,self.MAIL,self.CONTACT,self.BALANCE)
        
#     def change_mail(self,new_mail):
#         self.MAIL=new_mail
    
#     def change_contact(self,new_contact):
#         self.CONTACT=new_contact
    
# s1=bank('smit','smit@12','5856457827','55005')
# s1.display()
# bank.displaycls()







#! static method :-

#^ the method which is neither related to class nor with object are called as static method 
#^ passing @staticmethod decorator is mandatory for static method

                                    #~class canme: 
                                    #~  
                                    #~    @staticmethod
                                    #~    def mname(args): 
#!                 

# class bank:
#     bname='SBI'

#     @staticmethod
#     def detail():
#          print('hi')
# s1=bank()
# bank.detail
# s1.detail()



#!              

# class School: 
#     SNAME= 'JES' 
#     LOC = 'Hampi' 
#     PRINCIPAL= 'Nandakumar' 
#     TIMING= '9am - 4:30pm' 
#     @staticmethod
#     def details(): 
#         print('There are some set of rules to be followed') 
# st1 = School() 
# School.details() 
# st1.details() 




#!               

class bank:
    BANK_NAME='CANARA'
    BRANCH='Memnagar'
    BRANCH_MANAGER='Rahul'

    def __init__(self,name,mail,contact,balance):
        self.NAME=name
        self.MAIL=mail
        self.CONTACT=contact
        self.BALANCE=balance

    @classmethod
    def displaycls(cls):
        print(cls.BANK_NAME,cls.BRANCH,cls.BRANCH_MANAGER)

    @classmethod
    def change_branch(cls,New_branch):
            bank.BRANCH=New_branch
            bank.extra()

    def display(self):
        print(self.NAME,self.MAIL,self.CONTACT,self.BALANCE)
        
    def change_mail(self,new_mail):
        self.MAIL=new_mail
        bank.extra()
    
    def change_contact(self,new_contact):
        self.CONTACT=new_contact

    @staticmethod
    def extra():
         print('Details Update Successfully')
    
s1=bank('smit','smit@12','5856457827','55005')
s1.display()
bank.displaycls()
s1.change_mail('sm@12')
bank.change_branch('vastral')



