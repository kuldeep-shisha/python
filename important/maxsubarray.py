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
a=6
for i in [2,3,5]:
    if a%i==0:
        a=a//i
    
