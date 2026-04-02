
#! Class with function 
# class qspider:
#     BRANCH='Ahmedabad'
#     TIMING='10 to 8'
#     NO_OF__CLASS=6


# def members(objname,name,course,degree):
#     objname.NAME=name
#     objname.COURSE=course
#     objname.DEGREE=degree

# s1=qspider()
# members(s1,'smit','Python','Btech')
# print(s1.NAME,s1.COURSE,s1.DEGREE)
# s2=qspider()
# members(s2,'rahul','JAVA','MCA')
# print(s2.NAME,s2.COURSE,s2.DEGREE)







#! function inside class

# class qspider:
#     BRANCH='Ahmedabad'
#     TIMING='10 to 8'
#     NO_OF__CLASS=6

#     def __init__(self,name,course,degree):
#         self.NAME=name
#         self.COURSE=course
#         self.DEGREE=degree

# s1=qspider('smit','Python','Btech')
# print(s1.NAME,s1.COURSE,s1.DEGREE)
# s2=qspider('rahul','JAVA','MCA')
# print(s2.NAME,s2.COURSE,s2.DEGREE)






#! Diffrence between method vs function

    #^ Method: Defined inside a class
    #^ Function: Defined Outside a class






#! Constructor Method/ __init__ Method (__init__)

#^ It is used to initialize the object member
#^ there is no need to call __init__ method it will get called by default creation of object
#^ passing self as first argument is mandatory. no need to pass value for self as

    #& self -->Stores the object address





#! syntax:-  

#^class cname:
#^      def __init__(self,val1,val2,...valN):
#^              self.VAR1=val1
#^              self.VAR2=val2
#^                      .
#^                      .
#^                      .
#^                      .
#^              self.VARN=valN
#^
#^ objectname=cname(val1,val2,...valN)








#! create class car which consist of two class members, three objects and each one consisting of three object member

class car:
    Engine='BS6'
    Sit=5

    def __init__(self,brand,color,name):
        self.BRAND=brand
        self.COLOR=color
        self.NAME=name

c1=car('Suzuki','White','Alto')
c2=car('Hyundai','Blue','Creta')
c3=car('KIA','Gray','Sonet')

print(c1.BRAND,c1.COLOR,c1.NAME,c1.Engine)
print(c2.BRAND,c2.COLOR,c2.NAME,car.Engine)
print(c3.BRAND,c3.COLOR,c3.NAME)










