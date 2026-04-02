
#! 1. Write a program to check if a length of collection is even or not 

# a=[10,20,30,40]
# i=0
# cnt=0
# while i<len(a):
#     cnt=cnt+1
#     i=i+1
# if cnt%2==0:
#     print('Collection Length is Even')
# else:
#     print('Collection Length is Odd')
    

#! 2. Write a program to check if the given data is of mutable datatype or not

# a=eval(input('Enter a data'))
# if type(a) in [list,tuple,dict]:
#     print('Data is Mutable')
# else:
#     print('Data is Im-mutable')


#! 3. Write a program to check if a given character is uppercase or lowercase or special character or digit 

# a='?'
# if 65<=ord(a)<=90:
#     print('Character is Uppercase')
# elif 97<=ord(a)<=122:
#     print('Character is Lowercase')
# elif 48<=ord(a)<=57:
#     print('Character is Digit')
# else:
#     print('special Character')



#! 4. Write a program to print middle value of list only if middle value is of string datatype 

# a=[10,20,'hi',30,40]
# if len(a)%2!=0:
#     mid=round(len(a)/2)
#     if type(a[mid])==str:
#         print(a[mid])




#! 6. Write a program to print sum of n natural numbers using while loop 
# a=10
# i=0
# sum=0
# while i<=a:
#     sum=sum+i
#     i=i+1
# print(sum)


#! 7. Write a program to find sum of factors of a number
# a=10
# i=1
# sum=0
# while i<a:
#     if a%i==0:
#         sum=sum+(i)
#     i=i+1
# print(sum)




#! 8. Write a program to extract only integer datatype from the list which are multiple of 5 and three digit number

# a=[10,50,500,200,25]
# out=[]
# i=0
# while i<len(a):
#     if a[i]%5==0 and type(a[i])==int and len(str(a[i]))==3:
#         out.append(a[i])
#     i=i+1
# print(out)



#! 9. Write a program to get the count of only consonants from the string 

# a='keya'
# i=0
# cnt=0
# while i<len(a):
#     if a[i] not in 'aeiouAEIUO':
#         cnt=cnt+1
#     i=i+1
# print(cnt)

#! 10. Write a program to convert uppercase characters into lowercase and lowercase characters into uppercase without using 
#! inbuilt upper() and lower() function

# a='hiiHELLO'
# i=0
# out=''
# while i<len(a):
#     if 65<=ord(a[i])<=90:
#         out=out+(chr(ord(a[i])+32))
#     elif 97<=ord(a[i])<=122:
#         out=out+(chr(ord(a[i])-32))
#     i=i+1
# print(out)


#! 11 .Write a program to check if the given number is perfect number or not 

# a=496
# i=1
# sum=0
# while i<a:
#     if a%i==0:
#         sum=sum+i
#     i=i+1
# if sum==a:
#     print('It is perfect number')
# else:
#     print('It is not perfect number')


#! 12. Write a program to extract only characters present at odd index in string 

# a='kuldeep'
# i=1
# while i<len(a):
#     print(a[i])
#     i=i+2



#! 13. Write a program to reverse the number/string using while loop 

# a=721
# b=0
# while a>0:
#     b=b*10+(a%10)
#     a=a//10
# print(b)




#! 14. Write a program to get the count of  vowels and consonants from the string seperately 

# a='kuldeep'
# i=0
# Vowels=0
# Consonants=0
# while i<len(a):
#     if a[i] in 'aeiouAEIOU':
#         Vowels=Vowels+1
#     else:
#         Consonants=Consonants+1
#     i=i+1

# print('Count of Vowels are ',Vowels)
# print('Count of Consonants are ',Consonants)


    
#! 15. Write a program to count the total no of words in a particular string using while loop 

# s='my name is kuldeep rahul is uhiciun'
# # s1=s.split()
# # print(len(s1))
# cnt=1
# i=0
# while i<len(s):
#     if s[i]==' ':
#         cnt=cnt+1
#     i=i+1
# print(cnt)




#! 16.Write a program to get the following output
#! a=[ʼdataʼ,ʼHiiʼ,78,8.9,ʼlemonʼ,True]
#! output=[ʼdaʼ,ʼHiʼ,ʼlnʼ]

# a=['data','Hii',78,8.9,'lemon',True]
# i=0
# out=[]
# while i<len(a):
#     if type(a[i])==str:
#         out.append(a[i][0]+a[i][-1])
#     i=i+1
# print(out)
    

#! 17. Write a program to check if a given number is ARMSTRONG number or not 

# a=1536
# b=a
# power=len(str(a))
# sum=0
# while a>0:
#     sum=sum+(a%10)**power
#     a=a//10
# if b==sum:
#     print('It is armstrong number')
# else:
#     print('It is not armstrong number')

#! 18. Write a program to check if a given number is  prime number or not using intermediate termination and while loop  

# a=4
# i=2
# cnt=0
# while i<a:
#     if a%i==0:
#         cnt=cnt+1
#     i=i+1
# if cnt==0:
#     print('it is prime number')
# else:
#     print('it is not prime number')




#! 19. Write a program to get the following output
#! a=[ʼamazon.comʼ,ʼyahoo.comʼ,ʼdemo.pyʼ,ʼbasic.cssʼ]
#! output=[com,com,py,css]
#! output=[amazon,yahoo,demo,basic]

# a=['amazon.com','yahoo.com','demo.py','basic.css']
# out=[]
# out1=[]
# i=0
# while i<len(a):
#     b=a[i].split('.')
#     out.append(b[0])
#     out1.append(b[-1])
#     i=i+1
# print(out)
# print(out1)



#! 20. Write a program to extract all the data except integer datatype from the list  

# a=[10,20,'hii',True,3+8j,8.8,5.5]
# i=0
# out=[]
# while i<len(a):
#     if type(a[i])!=int:
#         out.append(a[i])
#     i=i+1
# print(out)




