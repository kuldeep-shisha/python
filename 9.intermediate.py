#break


#wp to guess the number
# num=9
# while True:
#     n=int(input('enter number'))
#     if num<n:
#         print('number is greater')
#     elif num>n:
#         print('number is smaller')
#     else:
#         print('congratulation!!!!!')
#         break









# #wp to check if given list is homogenous or not
# a=eval(input('enter list:'))
# b=type(a[0])
# for i in a:
#     if type(i)!=b:
#         print('heterogenous LIST')
#         break
# else:
#     print('it is homogenous LIST')












# # #prime number using break
# a=int(input('enter number'))
# for i in range(2,a):
#     if a%i==0:
#         print("it's not prime number")
#         break
# else:
#     print("it's prime number")














## continue:- Continue keyword is used to skip a particular iteration

# for i in range(1,10+1):
#     if i==5:
#         continue
#     print(i)








# n=10
# for i in range(1,n+1):
#     if i==4:
#         continue
#     print(i)
#     print('hii')







##wp to print values except int datatype from the given list
# l=[12,3.4,True,3+9j,'Jay']
# j=[]
# for i in l:
#     if type(i) != int:
#         j.append(i)
# print(j)


##using Continue
# l=[12,3.4,True,3+9j,'Jay']
# for i in l:
#     if type(i) == int:
#         continue
#     print(i)







### Pass:- pass keyword is used to make empty statement block as valid statement block

# for i in range(1,10):
#     pass 




##wp to extract a vowels from the given list only if lenth of string is odd
# a=[12,3.4,True,3+9j,'hii','hello','even']
# b=[]
# for i in a:
#     if type(i)==str:
#         if len(i)%2!=0:
#             for j in i:
#                 if j in 'aeiouAEIUO':
#                     b.append(j)
# print(b)











##wp to extract only prime number from given list
# a=[12,56,3,7,67,45,55,90]
# b=[]
# for i in a:
#     cnt=0
#     for j in range(2,i):
#         if i%j==0:
#             break
#     else:
#         b.append(i)               
# print(b)











##wp to check whether given list is containg a nested list or not
# a=[1,2,3,[45,25],75]
# for i in a:
#     if type(i)==list:
#         print('it contain nested list')
#         break
# else:
#     print('not contain list')








##wp to flatten the given list 
# a=[1,2,[4,5],10,[12,34]]
# out=[]
# for i in a:
#     if type(i)==int:
#         out.append(i)
#     elif type(i)==list:
#         for j in i:
#             out.append(j)
# print(out)
    
        

# a=[1,2,[4,5],10,[12,34]]
# out=[]
# for i in a:
#     if type(i)==list:
#         for j in i:
#             out.append(j)
#     else:
#         out.append(i)
# print(out)





##wp to find gratest number from the list
# a=[2,25,45,12,78,65,95,45,12,100,36,45]
# max_num=0
# for i in a:
#     if i>max_num:
#         max_num=i
# print(max_num)



# a=[25,45,12,78,65,95,45,12,100,36,45]
# lowest=a[0]
# for i in a:
#     if i<=lowest:
#         lowest=i
# print(lowest)




##
# s='example on for loop'
# out=''
# b=s.split()
# for i in b:
#     out=out+i[0]+i[-1]+' '
# print(out)





# l=['p1.py','file.txt','file1.py','google.com','data.txt']
# out={}
# for i in l:
#     b=i.split('.')
#     if b[1] in out:
#         out[b[1]].append(b[0])
#     else:
#         out[b[1]]=[b[0]]
# print(out)











## wp to reverse the string or reverse number using while loop or for loop
# a='kuldeep'
# rev=''
# for i in range(len(a)+1):
#     print(i)






input=[11,5,10,2]
#2*3*4
#1*3*4
#1*2*4
#1*2*3
output=[]
#output=[100,220,110,550]
for i in input:
    prod=1
    for j in input:
        if i==j:
            continue
        else:
            prod=prod*j
    output.append(prod)
print(output)
    


            









































# import random
# a=random.randrange(100)
## print(a)