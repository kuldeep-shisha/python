# a=[3,1,2,1,1,1,5]
# out=[]
# for i in range(len(a)+1):
#     for j in range(i+1,len(a)+1):
#         out.append(a[i:j:])


# a=[3,1,2,1,1,1,5]
# target=5
# total=0
# cal=[]
# for i in range(len(a)):
#     sum=0
#     for j in range(i,len(a)):
#         sum=sum+a[j]
#         if sum==target:
#             if total<=len(a[i:j+1:]):
#                 total=len(a[i:j+1:])
#                 cal=a[i:j+1:]
# print(total)
# print(cal)




#! ugly number
# a=6
# for i in [2,3,5]:
#     if a%i==0:
#         a=a//i
    


# def twoSum(self, nums, target):
#         for i in range(len(nums)):
#             for j in range(i,len(nums)):
                               

# sum of digits.
# a=12
# sum=0
# for i in str(a):
#     sum=sum+int(i)
# print(sum)
    
# 
# a=7
# for i in range(2,a):
#     if a%i==0:
#         print("its not prime")
# else:
#         print("its prime num")
    

a=14
for i in range(0,a+1):
    if (a%2==0) or (a%3==0) or (a%3==0):
        if (a//2==0) or (a//3==0) or (a//5==0):
            print("its not ugly number")
else:
    print("its ugly")