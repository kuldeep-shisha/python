
#* wp to check if given number is even or odd
# a=int(input('enter number:'))
# if a%2==0:
#     print('it is even number')
# else:
#     print('it odd number')


#!  based on arguments and return values their are four types of function
#& 1. Function without args and without return
#& 2. function with args without return
#& 3. function without args with return
#& 4. Function with args and with return



#! 1. Function without args and without return

    #^ def fname():
    #^       s.b. 
    #^ fname


# def check():
#     a=int(input('enter number:'))
#     if a%2==0:
#         print('it is even number')
#     else:
#         print('it odd number')
# print()

#^  Main    | method
#^  Space   |   area
#^ ---------|-------------
#^ check    |
#^  0x77    | all function
#^          |
#^          |
#^          |
#^          |




#! 2. function with argument and without return values

#^ def fname(var1,var2,....varN):
#^     -------S.B.-------
#^ fname(var1,var2,.....varN)


#* wp to extract only vowels from the string
# a=input('enter string')
# out=[]
# for i in a:
#     if i in 'aeiuoAEIUO':
#         out.append(i)
# print(out)
        

# def extract(n): 
#     out=[]
#     for i in n:
#         if i in 'aeiuoAEIUO':
#             out.append(i)
#     print(out)
# extract('holiday')    #^ no of arguments present in function declaration shuld be eqauls to number of values pass during function calling





#* wp to extract only interger data type from the heterogenous list
# def interger(n):
#     out=[]
#     for i in n:
#         if type(i)==int:
#             out.append(i)
#     print(out)
# a=eval(input('enter list:'))
# interger(a)






#! 3. function with args and with return values

    #? Syntax:-
            #^def fname():
            #^ |------|S.B.
            #^         return value
            #^ print(fname())
            #^ var=fname()


            #!return:- 
                        #^ Return keyword should be used in function only
                        #^ Return keyword is used to exit the function and return the value associated with it at the function calling
                        #^ if we want to return multiple values in the return it will be in the format of tuple
                        #^ if we use multiple return inside the function only the first return values will be stored in the variable
                        #^ after return it will not execyte anything



#* extract vowel function
# def extract(n): 
#     out=[]
#     for i in n:
#         if i in 'aeiuoAEIUO':
#             out.append(i)
#     return out

# result=extract('holiday')
# print(result)
# result2=extract('aman')
# print(result2)



#* after return it will not execyte anything
# def loop(n):
#     for i in range(1,n):
#         if i==1:
#             print(i)
#             return 'hii'
# print(loop(10))





#* create function to extract only the integers which are divisible by 3 or 5 from the list 

# def extract(n):
#     out=[]
#     for i in n:
#         if type(i)==int:
#             if i%3==0 or i%5==0:
#                 out.append(i)
#     return out
# li=['hii',15,24,True,8+9j,7]
# result=extract(li)
# print(result)




#! Function with arguments with return value

                            #~arguments
            #^ def fname(var1,var2....var N):
            #^          S.B.
            #^          return value
            #^ Print(fname(var1,var2,.....var N))
            #^ var=fname(var1,var2....var N)
            #^ print(var)


#* create function to check if given list is homogenous or heterogenous list

# def homo(n):
#     for i in n:
#         if type(i)!=type(n[0]):
#             return('it heterogenous list')
#     else:
#         return('it homogenous list')
# inp=[1,2,3,55]
# print(homo(inp))








































