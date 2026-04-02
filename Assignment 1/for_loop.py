
#! 1.Generate Fibonacci series up to n term  

# n=int(input('enter a range'))
# a=0
# b=1
# for i in range(1,n+1):
#     print(a)
#     c=a+b
#     a=b
#     b=c



#! 2. WAP to print the following output 
#! input -> 'roses are red' 
#! output -> ['sesor',3,'der']

# a='roses are red'
# b=a.split()
# out=[]
# for i in range(len(b)):
#     if i%2==0:
#         out.append(b[i][::-1])
#     else:
#         out.append(len(b[i]))
# print(out)


#! 3. WAP to count total number of words in a string without using inbuilt methods

# a='my name is hello'
# cnt=0
# for i in a.split():
#     cnt+=1
# print(cnt)



#! 4. WAP to convert string to uppercase using for loop  

# a='hii HII' 
# out=''
# for i in a:
#     if 65<=ord(i)<=90:
#         out=out+i
#     elif i==' ':l
#         out=out+i
#     else:
#         out=out+(chr(ord(i)-32))
# print(out)



#! 5. WAP to convert the string into title without using inbuilt functions 

# a='hii hello'
# out=''
# for i in a.split():
#     if 65<=ord(i[0])<=90:
#         out=out + i +' '
#     else:
#         i=chr(ord(i[0])-32)+i[1::]
#         out=out + i +' '
# print(out)


#! 6. Write a program to guess the correct number 
# import random
# a=random.randint(1,50)
# while True:
#     guess=int(input('Guess a number between 1 to 50 :'))
#     if guess == a:
#         print('You guess correct number')
#         break
#     elif guess > a:
#         print('To High')
#     else:
#         print('To low')




#! 8. WAP print the sum of even-position and odd-position digits separately 

# a=11111
# b=str(a)
# odd=0
# even=0
# for i in range(len(b)):
#     if i%2==0:
#         even=even+int(b[i])
#     else:
#         odd=odd+int(b[i])
# print('Odd position sum',odd)
# print('even position sum',even)

#! 9. WAP to extract all even integers numbers present at odd index from given heterogenous list  

# a=[5,7,11,13,10,20,30,40]
# out=[]
# for i in range(len(a)):
#     if i%2!=0:
#         if a[i]%2==0:
#             out.append(a[i])
# print(out)


#! 10.Check whether the given number is prime or not using intermediate termination and for loop 
# a=12
# for i in range(2,a):
#     if a%i==0:
#         print('Number is not prime')
#         break
# else:
#     print('Number is prime')



#! 11.Write a program to print table  upto n 

# a=3
# for i in range(1,a+1):
#     for j in range(1,10+1):
#         print(f'{i} * {j} = ',i*j)
#     print()
    
                                                                                                                                                     
#! 12. WAP to extract only vowels from the given list of words 

# s=['Python',57,'Hii',9+8j,False,'Saturday']
# out=[]
# for i in s:
#     if type(i)==str:
#         for j in i:
#             if j in 'aeiouAEIUO':
#                 out.append(j)
# print(out)        


#! 13.Write a program to sum of  factorial of individual digit 
#! s=133
#! output=13

# a=133
# sum=0
# for i in str(a):
#     fact=1
#     for j in range(1,int(i)+1):
#         fact=fact*j
#     sum=sum+fact
# print(sum)

#! 14. Write a program to print prime numbers upto n 

# a=25
# out=[]
# for i in range(1,a):
#     for j in range(2,i):
#         if i%j==0:
#             break
#     else:
#         out.append(i)
# print(out)



#! 15. Write a program to print perfect numbers upto n 

# a=500
# out=[]
# for i in range(1,a):
#     sum=0
#     for j in range(1,i):
#         if i%j==0:
#             sum=sum+j
#     if sum==i:
#         out.append(i)
# print(out)

#! 16. Write a program to print  STRONG NUMBER upto n 

# a=50000
# out=[]
# for i in range(1,a+1):
#     sum=0
#     for k in str(i):
#         fact=1
#         for j in range(1,int(k)+1):
#             fact=fact*j
#         sum=sum+fact
#     if sum==i:
#         out.append(i)
# print(out)




#! 17. Write a program to print  ARMSTRONG NUMBER upto n 

# a=2000
# out=[]
# for i in range(1,a+1):
#     power=len(str(i))
#     sum=0
#     for j in str(i):
#         sum=sum+int(j)**power
#     if sum==i:
#         out.append(i)
# print(out)



#! 18. Input : [12, 'program',4+2j, False,'holiday']
#!   Output : {'program' : 'oa', 'holiday' : 'oia'}



# a=[12,'program',4+2j, False,'holiday']
# out={}
# for i in a:
#     if type(i)==str:
#         b=''
#         for j in i:
#             if j in 'aeiouAEIOU':
#                 b=b+j
        
#         out[i]=b
# print(out)





#! 19.Write a python program to print only those elements from the list which are  prime numbers 

# a=[10,11,12,13,14,15]
# for i in a:
#     for j in range(2,i):
#         if i%j==0:
#             break
#     else:
#         print(i)






    


















