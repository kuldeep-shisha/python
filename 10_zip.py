
#! zip() = whenever we want to iterate over multiple collection at ones we can make use of zip() function
#* syntax:- for var1,var2,...var N in zip (collection1,collection2....collection N)

#^ in case of zip function length of the collection are different then zip function execution depends on length of the shortest collection.



#! hello
#? 
#^
#&
#todo
#~
#*


##std=['rahul','yashraj sir','shyam','dhruv','smit']
## marks=[35,45,66,88,77]
## output={'rahul': 35, 'yashraj sir': 45, 'shyam': 66, 'dhruv': 88, 'smit': 77}
# std=['rahul','yashraj sir','shyam','dhruv','smit']
# marks=[35,45,66,88,77]
# di={}
# for (i,j) in zip(std,marks):
#     di[i]=j
# print(di)


## rahul 35
## yashraj sir 45
## shyam 88
## dhruv 77
# std=['rahul','yashraj sir','shyam','dhruv','smit']
# marks=[35,45,88,77]
# for i,j in zip(std,marks):
#     print(i,j)






##rahul 35
##yashraj sir 45
##dhruv 88
##smit 77
#std=['rahul','yashraj sir','dhruv','smit']
#marks=[35,45,88,77,45]
#for i,j in zip(std,marks):
#   print(i,j)






# std=['yash','smit','rahul','kalp']
# marks=[10,20,30,40]
# sem=[1,2]
# for i,j,k in zip(std,marks,sem):
#     print(i,j,k)


#todo {'A': 65, 'B': 66, 'C': 67, 'D': 68, 'E': 69, 'F': 70, 'G': 71, 'H': 72, 'I': 73, 'J': 74, 'K': 75,'L': 76, 'M': 77,
#todo 'N': 78, 'O': 79, 'P': 80, 'Q': 81, 'R': 82, 'S': 83, 'T': 84, 'U': 85, 'V': 86, 'W': 87, 'X': 88, 'Y': 89, 'Z': 90}

# out={}
# for i,j in zip(range(65,91),range(65,91)):
#     out[chr(i)]=j
# print(out)







# d=[{'tesla':{'model':'x','colour':'black'}}],[{'audi':{'model':'a','colour':'red'}}]
# model=[]
# for i in d:
#     for j in i:
#         for k in j.values():
#             model.append(k)
# print(model)








## wp to convert int into binary using while loop
# a=5
# out=''
# while a>=1:
#     rem=a%2
#     out=str(rem)+out
#     a=a//2
# print(int(out))



# a=10
# out=''
# for i in range(a,0,-1):
#     rem=a%2
#     out=str(rem)+out
#     a=a//2
# print(int(out))











### wp to convert binary into integer
# a=101
# power=len(str(a))-1
# out=0
# for i in str(a):
#     out=out+2**power*int(i)
#     power=power-1
# print(out)










## first letter capital without function
# a='my name is smit'
# out=''
# for i in range(len(a)):
#     if i==0 or a[i-1]==' ':
#         out=out+chr(ord(a[i])-32)
#     else:
#         out=out+a[i]
# print(out)
        

    











            