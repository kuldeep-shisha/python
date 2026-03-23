    
#* a=eval(input('enter anything:'))
    # for i in a:
    #     print(i)

    # d={'a':10,'b':20,'c':30}
    # for i in d.items():
    #     print(i)


    # #*** wp to remove duplicate in list 
    # a=[12,34,12,8,14,34]
    # out=[]
    # for i in a:
    #     if i not in out:
    #         out.append(i)
    # print(out)


    # #*wp to check if given list is homogenous list or not 
    # a=[1,18,45,14,'python']
    # c=0
    # check=type(a[0])
    # for i in range(1,len(a)):
    #     if check!=type(a[i]):
    #         c=c+1
        
    # if c==0:
    #     print('homogenous list')
    # else:
    #     print('heterogenous list')



    # #*wp to count a particular character is repeated in string using for loop
    # a=input('enter a string:')
    # b=input('enter a character search:')
    # charcter_search=0
    # for i in a:
    #     if b==i:
    #         charcter_search+=1

    # print(charcter_search)




    #* wp create list of cube number between 1 to 30

    # a=[]
    # for i in range(1,31):
    #     a.append(i*i*i)
    # print(a)


#* wp to 

    # input=[12,34,'lemon',50,200,9+8j,550]
    # a=[]
    # for i in input:
    #     if type(i)==int:
    #         if i%5==0 and i>99 and i<1000:
    #             a.append(i)
    # print(a)
 

#* #find & print the sum of odd digit & the sum of even digits of the given number
# def total(a):
#     # a=int(input('enter number'))
#     odd=0
#     even=0
#     for i in str(a):
#         digit=int(i)
#         if digit%2==0:
#             even=even+digit
#         else:
#             odd=odd+digit

#     print('sum of even digit:',even)
#     print('sum of odd: ',odd)

# total(455)



##*print fibonacci series upto n
# a=int(input('enter number'))
# s=0
# n=1
# print(s)
# print(n)
# for i in range(2,a):
#     c=s+n
#     print(c)
#     s,n=n,c



#**find the sum of fibonacci number upto n
# a=int(input('enter number'))
# s=0
# n=1
# sum=1
# print(s)
# print(n)
# for i in range(2,a):
#     c=s+n
#     print(c)
#     s,n=n,c
#     sum=sum+c

# print('sum of fibonacci series:',sum)



#* find the HCF (highest common factor) of the given two number
# a=int(input('enter a number:'))
# b=int(input('enter second number:'))
# hcf=1
# if a>b:
#     c=b
# else:
#     c=a
# for i in range(2,c+1):
#     if a%i==0 and b%i==0:
#         hcf=i
# print(hcf) 


#*wp to get following output
## s='example on for loop'
# #out='ee on fr lp'

# s='example on for loop'
# a=''
# b=s.split()
# for i in b:
#     a=a+i[0]+i[-1]+' '
#     # a=a+' '

# print(a)
        
        
#~ split():-  It is used to split the string on the basic of space
#*----------------------------------------------------------------
# s='example on for loop'
# a=''
# for i in range(0,len(s)):
#     if i==' ':
#         a=a[i-1]+a[i+1]+' '
    
# print(a)


#* wp sum of interger from the heterogenous list using for loop
# a=eval(input('enter list'))
# sum=0
# for i in a:
#     if type(i)==int:
#         sum=sum+i

# print(sum)



#*sum of all even number from 1 upto n
# a=int(input('enter number'))
# sum=0
# for i in range(0,a+1):
#     if i%2==0:
#         sum=sum+i

# print('sum of even number',sum)

#*++d=['red','black','yellow']
#*++out=['c','red','c','black','c','yellow']

# d=['red','black','yellow']
# a=[]
# for i in d:
#     a.append('c')
#     a.append(i)

# print(a)




#* find LCF(Lowest Common Factor) of two number
# a=int(input('enter a number:'))
# b=int(input('enter second number:'))
# LCF=[]
# if a>b:
#     c=b
# else:
#     c=a
# for i in range(2,c+1):
#     if a%i==0 and b%i==0:
#         LCF.append(i)
# print(LCF[0])



#wp to get following output a=['hii','byee','holiday']  out={'hii':3,'byee':4,'holiday':7}    var[key]=value
# a=['hii','byee','holiday']
# d={}
# for i in a:
#     d[i]=len(i)    #used to Add value in dictionary
# print(d)



#wp to get following output b='python is easy to learn' out={'python':6, 'is':2, 'easyi':'iysae', 'to':2, 'learn':'nrael'}
# b='python is easyi to learn'
# a=b.split() #convert string into words
# d={}
# for i in a:
#     if len(i)%2==0:
#         d[i]=len(i) #used to add value in dictionary
#     else:
#         d[i]=i[::-1]  #used to add value in dictionary
# print(d)




######d={'A':65,'B':66......'Z':90}
# a='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
# d={}
# for i in a:
#     d[i]=ord(i)
# print(d)


# d={}
# for i in range(ord('A'),ord('Z')+1):
#     d[chr(i)]=i
# print(d)







##q.   s='HOLIDAY'  out={'H':'h','O':'o',}

# s='HoLIdAY'
# a={}
# for i in s:
#     a[i]=i.swapcase()
# print(a)

     #without using inbuilt function
# s='HoLIdAY'
# a={}
# for i in s:
#     #if 'A'<=i<='Z':
#     if ord(i)>=65 and ord(i)<=90:
#         a[i]=chr(ord(i)+32)
#     else:
#         a[i]=chr(ord(i)-32)
# print(a)


#a={'star':10,'byee':30,'moon':80} out={10:'star',30,'byee',80:'moon'}
 
# a={'star':10,'byee':30,'moon':80}
# d={}
# for i in a:
#     for j in a.values():
#         d[j]=i
# print(d)



#[12,3.4,'hello',False,'bye','python',8+9j]
#out={'hello':'ho','bye':'be', 'python':'pn'}
# a=[12,3.4,'hello',False,'bye','python',8+9j]
# b={}
# for i in a:
#     if type(i) not in (int,complex,float,bool):
#         b[i]=i[0]+i[-1]
    
# print(b)



#o='abcabbcba' out={'a':3,'b':4,'c':2}
# o='abcabbcba'
# d={}
# for i in o:
#     if i not in d:
#         d[i]=1
#     else:
#         d[i]+=1
# print(d)



# for i in o:
#     d[i]=o.count(i)
# print(d)





##s='i am also present there'  out={'i':1,'a':2,'o':1,'e':4}
# s='i am also present there'
# d={}
# for i in s:
#     if i in 'AEIOUaeiou':
#         if i not in d: 
#             d[i]=1
#         else:
#             d[i]+=1
# print(d)





##s=['python.py','pro1.html','pro3.py','google.com'] out=['py', 'html', 'py', 'com']
# s=['python.py','pro1.html','pro3.py','google.com']
# o=[]
# for i in s:
#     c=i.split('.')
#     o.append(c[1])
# print(o)






#l=['p1.py','file2.txt','file1.py','google.com','data.txt']
#output={}


# l=['p1.py','file2.txt','file1.py','google.com','data.txt']
# out={}
# for i in l:
#     c=i.split('.')
#     k=c[1]
#     v=c[0]
#     if k not in out:
#         out[k]=[v]
#     else:
#         out[k].append(v)
# print(out)




#a='this is a test this is simple      out={'this': 2, 'is': 2, 'a': 1, 'test': 1, 'simple': 1}
# a='this is a test this is simple'
# out={}
# c=a.split()
# for j in c:
#     if j not in out:
#         out[j]=1
#     else:
#         out[j]+=1
# print(out)


#a=[1,2,3,4,5,6,7,8,9]
# a=[1,2,3,4,5,6,7,8,9]
# out={}
# for i in range(3):
#     out[i]=a[i::3]
# print(out)
    


# a=[1,2,3,4,5,6,7,8,9]
# d={}
# for i in a:
#     c=i%3
#     if c not in d:
#         d[c]=[i]
#     else:
#         d[c].append(i)    
# print(d)




# #h='abcabacbcc'
# h='abcabacbcc'
# a=''
# for i in h:
#         if i not in a:
#             count=h.count(i)
#             a=a+i+str(count)
# print(a)   


# #h='abcabacbcc'
# h='abcabacbcc'
# a=''
# for i in h:
#         if i not in a:
#            # count=h.count(i)
#             a=a+i+str(h.count(i))
# print(a)   




# #n=aaabbaabcc out='a3b2a2b1c2'
# n='aaabbaabcc'
# out=''
# counter=1
# for i in range(len(n)-1):
#     if n[i]==n[i+1]:
#         counter+=1
#     else:
#         out=out+n[i]+str(counter)
#         counter=1
    
#     # if n[i]==n[-1]:
#     #     out=out+n[i]+str(counter)
#     #     counter=1
# out=out+n[-1]+str(counter)
# print(out)


# #11. write a 92
    # ['Totlashet', 'Shyam']

#* #marks={'Anuradha':85,'Baburao':90,'Totlashet':92,'Shyam':92}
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






# ###wp to multiplication number of number
# a=int(input('enter a number'))
# for i in range(1,11):
#     print(f'{a} * {i} =',a*i)








#a={'star':10,'byee':30,'moon':80} out={10:'star',30,'byee',80:'moon'}
 
# a={'star':10,'byee':30,'moon':80}
# d={}
# for i in a:
#         d[a[i]]=i
# print(d)
