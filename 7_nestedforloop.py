##the process of writing a for loop inside another for loop is called as nested for loop
## for var1 in collection:
##      for var2 in collection2:
##              ----sb-------
##var1,var2---> different

## In nested for loop val1,val2 should be different and collection1,collection2 can be same or different also

# for i in range(1,5+1):
#     for j in range(1,10+1):
#         print(i,j)
#         #print(f'{i} * {j} =',i*j)
        
# for i in range(2,10+1):
#     for j in range(1,10+1):
#         print(f'{i} * {j} =',i*j)
#     print('-'*20)



#wp to sum of factorial of number upto n
n=int(input('enter number'))
sum=0
for i in range(1,n+1):
    fact=1
    for j in range(int(i),0,-1):
            fact=fact*j
    sum=sum+fact
print(sum)
              


# #wp program to extract only vowels from the given list
# a=[12,3.4,'holiday',True,'apple',8+9j]
# b=[]
# for i in a:
#         if type(i)==str:
          #if type(i)==str:
#             for j in i:
#                    if j in 'aeiouAEIOU':
#                           b.append(j)
# print(b)






# #wp to extract only prime number from the given list
# s=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,23]
# #out=[67,3,89,13,17]
# out=[]
# for i in s:
#     counter=0
#     for j in range(2,i):
#         if i%j==0:
#             counter+=1    
#     if counter==0:
#         out.append(i)
# print(out)



# #wp to extract only prime number from the given list
# s=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,23]
# #out=[67,3,89,13,17]
# out=[]
# for i in s:
#     for j in range(2,i):
#         if i%j==0:
#             break    
#     else:
#         out.append(i)
# print(out)




# #wp to strong number  sum of factroil number=number   145 
                                                        ##1!=1 ,4!=24,5!=120  total=145
# a=145
# sum=0
# for i in str(a):
#     digit=int(i)
#     fact=1
#     for j in range(1,digit+1):
#             fact=fact*j
#     sum=sum+fact
# if sum==a:
#     print("it's strong number")
# else:
#     print("it's not strong number")





# ## strong number upto n
# n=int(input('enter number'))
# strong_number=[]
# for i in range(1,n+1):
#     sum=0
#     for j in (str(i)):
#         digit=int(j)
#         fact=1
#         for d in range(digit,0,-1):
#             fact=fact*d
#         sum=sum+fact
#     if sum==i:
#         strong_number.append(i)
# print(strong_number)






# #wp to print prime number upto N
# a=int(input('enter numner'))
# b=[]
# for i in range(2,a+1):
#     counter=0
#     for j in range(2,i):
#         if i%j==0:
#             counter+=1
#     if counter==0:
#         b.append(i)
# print(b)





##wp to print perfect number upto n
# a= int(input('enter number'))
# b=[]
# for i in range(1,a+1):
#     sum=0
#     for j in range(1,i):
#         if i%j==0:
#             sum=sum+j
#     if sum==i:
#         b.append(i)
# print(b)



# #armstrong number
# a=153
# sum=0
# for j in str(a):
#     sum=sum+(int(j)**len(str(a)))
# if sum==a:
#     print('number is armstrong')
# else:
#     print('not')




# # armstrong number upto N  153= 1**3+5**3+3**3
# a=int(input('enter number'))
# b=[]
# for i in range(1,a+1):
#     sum=0
#     #length=len(str(i))
#     for j in str(i):
#         sum=sum+(int(j)**len(str(i)))
#     if sum==i:
#         b.append(i)
# print(b)



        









