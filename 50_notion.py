
#* 3.PyTHONNative
#* o/p=yativePTHONN
# a='PyTHONNative'
# out=''
# for j in a:
#     if 'a'<=j<='z':
#         out=out+j
# for i in a:
#     if 'A'<= i<='Z':
#         out=out+i
# print(out)








#* 2.s2='PyTHon'
#* out='PTHyon'
# a='PyTHon'
# out=''
# for i in a:
#     if 'A'<= i<='Z':
#         out=out+i
# for j in a:
#     if 'a'<=j<='z':
#         out=out+j
# print(out)










#* 3.string="P@#yn26at^&i5v"
#* char= 7
#* digit= 3
#* symbol= 4
# string="P@#yn26at^&i5v"
# char=0
# digits=0
# symbol=0
# for i in string:
#     if 65<=ord(i)<=90:
#         char+=1
#     elif 97<=ord(i)<=122:
#         char+=1
#     elif 48<=ord(i)<=57:
#         digits+=1
#     else:
#         symbol+=1
# print('char=',char)
# print('digit=',digits)
# print('symbol=',symbol)










#* input='my name is yash patel'
#* o/p='patel yash is name my'
# a='my name is yash patel'
# out=''
# b=a.split()
# for i in range(1,len(b)+1):
#     out=out+b[-i]+' '
# print('output=',out)










#* wp to remove duplicates from list
# a=[1,2,4,5,8,5,3,55,44,4,1,2,36,5,8,79,52,12,74]
# out=[]
# for i in a:
#     if i not in out:
#         out.append(i)
# print(out)










#* wp to find max number an second largest number
# a=[1,14,12,15,125,14,74,15,12,44,55,85,71,38,12,88]
# max_num=0
# second_max=0
# a.sort()
# max_num=a[-1]
# second_max=a[-2]
# print(max_num)
# print(second_max)










#* s=[10,20,30,25,35,40]
#* b=[10,35,40]
#* o/p=[20,30,25]
# s=[10,20,30,25,35,40]
# b=[10,35,40]
# out=[]
# for i in s:
#     if i not in b:
#         out.append(i)
# print(out)










#* I=['S1001','S1002','S1003','S1004']
#* H=['VIRAT','ROHIT','BLACK','JHON']
#* B=[34,33,80,60]
# I=['S1001','S1002','S1003','S1004']
# H=['VIRAT','ROHIT','BLACK','JHON']
# B=[34,33,80,60]
# out={}
# for i,j,k in zip(I,H,B):
#     a={}
#     a[j]=k
#     out[i]=a
# outp=[]
# outp.append(out)
# print(outp)










#* 8. D = ['red','black','yellow']
#* Output = ['c','red','c','black','c','yellow']

# D = ['red','black','yellow']
# out=[]
# for i in D:
#     out.append('c')
#     out.append(i)
# print(out)







#* a=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,23]
#* output=[2,3,5,7,11,13,17,23]  using advance concepts

# a=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,23]
# out=[]
# for i in a:
#     for j in range(2,i):
#         if i%j==0:
#             break
#     else:
#         out.append(i)
# print(out)








#* 10. Write a python program to count how many numbers are 
#* greater than 50 and count how many numbers are odd numbers.
#* Input list: [10, 55, 42, 17, 58]
#* Output: Numbers greater than 50 : 2
#* Odd numbers : 3
# a=[10,55,42,17,58]
# g_50=0
# odd=0
# for i in a:
#     if i>50:
#         g_50+=1
#     if i%2!=0:
#         odd+=1
# print('number is greater than 50=',g_50)
# print('odd number=',odd)




#* marks={'Anuradha':85,'Baburao':90,'Totlashet':92,'Shyam':92}
# marks={'Anuradha':85,'Baburao':90,'Totlashet':92,'Shyam':92}
# students=[]
# high=max(marks.values())
# # # for i in marks:
# # #     if marks[i]>high:
# # #         high=marks[i]
    
# for i in marks:
#     if high==marks[i]:
#             students.append(i)
# # if high==marks.values():
# #       students.append(marks)
# print(high)
# print(students)






#* 13. a='this is a test this is simple' out={'this': 2, 'is': 2, 'a': 1, 'test': 1, 'simple': 1}

# a='this is a test this is simple'
# b=a.split()
# out={}
# for i in b:
#     if i not in out:
#         out[i]=1
#     else:
#         out[i]+=1
# print(out)







#* wp to remove duplicate from list and add non duplicate to second list
'''l=[1,3,1,5,2,1,4,5,6,6,2,7]      o=[3,4,7] '''
# a=[1,3,1,5,2,1,4,5,6,6,2,7] 
# out=[]
# for i in a:
#     if a.count(i)==1:
#         out.append(i)
# print(out)





#* wp to check if given prime number or not
# a=18
# for i in range(2,a):
#     if a%i==0:
#         print('it is not prime number')
#         break
# else:
#     print('it is prime number')




#* wp to print N number of prime number
# a=int(input('enter number'))
# out=[]
# for i in range(1,a):
#     for j in range(2,i):
#         if i%j==0:
#             break
#     else:
#         out.append(i)
# print(out)





#* s=aaabbccddd out=a3b2c2d3
# a='aaabbccddd'
# out=''
# cnt=1
# for i in range(len(a)-1):
    
#     if a[i]==a[i+1]:
#         cnt+=1
#     else:
#         out=out+a[i]+str(cnt)
#         cnt=1
# out=out+a[-1]+str(cnt)
# print(out)










#*------------------
# a=24
# b=12
# c=0
# d=a or c
# e=d and b
# print(d+e)










#*wp to list is sublist or not
# a=[1,2,3,45,6,5,545,5]
# for i in a:
#     if type[i]==list:
#         print('it is sublist')
#         break
# else:
#     print('it is not sublist')








#* extract and count highest number of char from string
# a='aabbccggghhhhii'
# max_char={}
# cnt=1
# max_cnt=0
# high_num_char=''
# for i in range(len(a)-1):
#     if a[i]==a[i+1]:
#         cnt+=1
#     else:
#         max_char[a[i]]=cnt
#         cnt=1
# max_char[a[-1]]=cnt
# print(max_char)


#* list=[7,3,11,15]  target=15 index
# a=[7,3,11,15]
# target=14
# for j in a:
#     for i in range(1,len(a)-1):
#         if (j+a[i])==target:
#             print(f'the taget achieved {j} + {a[i]} = {target}')
#             break








#* a=[9,1,4,2,7,5]
# a=[9,1,4,2,7,5]
# for i in range(len(a)):
#     for j in range(i,len(a)):
#         if a[i]>a[j]:
#             temp=a[j]
#             a[j]=a[i]
#             a[i]=temp
# print(a)
            




#* a='fdff ffrfdsa wety hjkl bvc fdsse frrfd dde fef'






#reverse string
# a='hii'
# b=''
# for i in range(len(a)):
#     b=a[i]+b
# print(b)

            
            









        











#* wp to check if given list is homogenous or heterogenous
# a=[1,2,3,40,'rt']
# for i in a:
#     if type(a[0])!=type(i):
#         print('it is heterogenous list')
#         break
# else:
#     print('it is homogenous list')







#* wp to strong number
# a=145
# sum=0
# for i in str(a):
#     dig=int(i)
#     fact=1
#     for j in range(1,dig+1):
#         fact=fact*j
#     sum=sum+fact
# if sum==a:
#     print('it is strong number')
# else:
#     print('it is not strong')
        



#* armstrong number
# a=153
# b=len(str(a))
# sum=0
# for i in str(a):
#     sum=sum+int(i)**b
# if sum==a:
#     print('it is armstrong number')
# else:
#     print('it is not armstrong number')



#* wp to group the numbers by their reminder when divided by 3  a=[1,2,3,4,5,6,7,8,9]
#* o={0:[3,6,9],1:[1,4,7],2:[2,5,8]}
# a=[1,2,3,4,5,6,7,8,9]
# out={}
# for i in a:
#     if i%3==0:
#         if 0 not in out:
#             out[0]=[i]
#         else:
#             out[0].append(i)
#     elif i%3==1:
#         if 1 not in out:
#             out[1]=[i]
#         else:
#             out[1].append(i)
#     elif i%3==2:
#         if 2 not in out:
#             out[2]=[i]
#         else:
#             out[2].append(i)
# print(out)

#* and 
# a=[1,2,3,4,5,6,7,8,9]
# out={}
# for i in a:
#     rem=i%3
#     if rem not in out:
#         out[rem]=[i]
#     else:
#         out[rem].append(i)
# print(out)







# a=[1,3,1,5,2,1,4,5,6,6,2,7] 
# out=[]
# for i in a:
#     cnt=0
#     if i in a:
#         cnt=cnt+1
#     if cnt==1:
#         pass
# print(out)







#* wp to find second largest number from list
# a=[1,2,3,45,6,7,5,44]
# a.sort()
# second_greatest=a[-2]
# print(second_greatest)

#* and
# a=[1,2,45,6,7,5,44,44,43,45,45]
# large=0
# slarge=0
# for i in a: 
#     if i > slarge:
#          if i > large:
#              slarge=large
#              large=i
#          elif i==large:
#                 continue
#          else:
#              slarge=i
# print(slarge)







#* list is shorted or not
# a=[1,2,4,5,7]
# flag=1
# for i in range(0,len(a)-2):
#     if a[i]>=a[i+1]:
#         flag=0
#         break
# if flag==0:
#     print('it is not sorted')
# else:
#     print('it is sorted')
 
    
    
        

       






        
















    









        
