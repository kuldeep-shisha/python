
#! without print statement use 

# def facttroil(n,fact=1):
#     if n<=0:
#         return fact
#     return facttroil(n-1,fact*n)
# print(facttroil(5))




#! wp to extract the vowels from the string using recursion 

# def vowel(a,i=0,out=[]):
#     if i>=(len(a)):
#         return out
#     if a[i] in 'aeiouAEIOU':
#         out.append(a[i])    
#     return vowel(a,i+1,out)
# print(vowel('hii'))


#! wp to reverse the number using while loop
# def reverse(a,n=0):
#     if a==0:
#         return n
    
#     return reverse(a//10,n*10+(a%10))
# print(reverse(541))




#! wp to string to reverse string       
# def rev_string(n,out='',i=0):
#     if i>=(len(n)):
#         return out
    
#     return rev_string(n,n[i]+ out,i+1) 

# print(rev_string('hii'))






#! wp to check given string is pallindrom or not using while loop   
# def pallindrom(n,out='',i=0):
#     if i>=len(n):
#         if out==n:
#             return ('string is pallindrom')
#         else:
#             return('string is not pallindrom')
    
#     return pallindrom(n,n[i]+out,i+1)
# print(pallindrom('mom'))






#! wp to sum of digit      
# def digit(a,sum=0):
#     if a==0:
#         return sum
    
#     return digit(a//10,sum+(a%10))

# print(digit(89))









#! wp to check given number is perfect number or not
def perfect(a,sum=0,i=1):
    if i==a:
        if a==sum:
            return 'it is perfect number'
        else:
            return 'it is not perfect number'
        
    if a%i==0:
        sum=sum+i
    
    return perfect(a,sum,i+1)

print(perfect(6))
























