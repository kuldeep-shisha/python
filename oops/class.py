class Qspiders:
    branch='ahmedabad'
    no_of_class=6
    timing='10 to 8'
s1=Qspiders()
# print(Qspiders.branch,Qspiders.timing,Qspiders.no_of_class)
# print(s1.branch, s1.timing,s1.no_of_class)


#! syntax for Accesing properties

            #^ using class:   cname.property_name

            #^ using object:    object_name.property_name

    

#!modification of property

 #~ there are two ways to modify the property

#^ using class:   cname.property_name = new_value

#^ using object:    object_name.property_name = new_value


#!modification using class name 

# print(Qspiders.branch,Qspiders.timing,Qspiders.no_of_class)

# Qspiders.timing='10 to 9' #! using class name 

# print(Qspiders.branch,Qspiders.timing,Qspiders.no_of_class)
# print(s1.branch,s1.timing,s1.no_of_class)


#^ modification done using class name will affect the class as well as all othe object
        #!reason:- because object are depended on class






#! modification using object name

s2=Qspiders()
print(Qspiders.branch,Qspiders.timing,Qspiders.no_of_class)
print(s1.branch,s1.timing,s1.no_of_class)
print(s2.branch,s2.timing,s2.no_of_class) 

s1.timing='4:30 to 6:30'

print('after')
print(Qspiders.branch,Qspiders.timing,Qspiders.no_of_class)
print(s1.branch,s1.timing,s1.no_of_class)
print(s2.branch,s2.timing,s2.no_of_class)

#^ modification done using object name will change for that particular object rest of the object and class will be unaffectted
















