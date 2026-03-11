#outer for rows and inner for column

# #  *****
# a=5
# for i in range(a):
#     print('*'*i, end=' ')



#
# a=5
# for i in range(a):
#     print('*'*a)
# -----------------------------------
# rows=5
# column=5
# for i in range(rows):
#     for j in range(column):
#         print('*',end=' ')
#     print()

##----------------------------------------
## 
# rows=4
# column=3
# for i in range(rows):
#     for j in range(column):
#         print('*',end=' ')
#     print()



#------------------------------------------------------
# rows=5
# column=5
# for i in range(rows):
#     for j in range(column,1,-2):
#         print(' '*j,end='')
#     print('*'*i)




'''
*
**
***
****
*****
'''
# a=5
# for i in range(1,a+1):
#     for j in range(1,a+1):
#         if i>=j:
#             print('*', end=' ')
#     print()




'''
* * * * * 
* * * * 
* * *
* *
*
'''
# a=5
# for i in range(1,a+1):
#     for j in range(1,a+1):
#         if i<=j:
#             print('*',end=' ')
#     print()



'''
# # # # # 
# # # # 
# # #
# #
#
'''
# a=5
# for i in range(1,a+1):
#     for j in range(1,a+1):
#         if i+j<=a+1:
#             print('#', end=' ')
#     print()









'''
$ $ $ $ # 
$ $ $ # 
$ $ #
$ #
#
'''
# a=5
# for i in range(1,a+1):
#     for j in range(1,a+1):
#         if i+j<a+1:
#             print('$',end=' ')
#         elif i+j==a+1:
#             print('#',end=' ')
#     print()






'''
1 1 1 1 0 
1 1 1 0 2 
1 1 0 2 2
1 0 2 2 2
0 2 2 2 2
'''
# a=5
# for i in range(1,a+1):
#     for j in range(1,a+1):
#         if i+j==a+1:
#             print('0', end=' ')
#         elif i+j<a+1:
#             print('1',end=' ')
#         elif i+j>a+1:
#             print('2',end=' ')
#     print()









'''
        @ 
      @ @ 
    @ @ @
  @ @ @ @
@ @ @ @ @ 
'''

# a=5
# for i in range(1,a+1):
#     for j in range(1,a+1):
#         if i+j>=a+1:
#             print('@',end=' ')
#         else:
#             print(' ',end=' ')
#     print()







'''
! @ @ @ @ 
! ! @ @ @ 
! ! ! @ @
! ! ! ! @
! ! ! ! !
'''
# a=5
# for i in range(1,a+1):
#     for j in range(1,a+1):
#         if i<j:
#             print('@',end=' ')
#         else:
#             print('!',end=' ')
#     print()






'''
1 2 3 4 5 
1 2 3 4 
1 2 3
1 2
1
'''
# a=5
# for i in range(1,a+1):
#     for j in range(1,a+1):
#         if i+j<=a+1:
#             print(j,end=' ')
#     print()












'''
A B C D E 
A B C D 
A B C
A B
A
'''
# a=5
# for i in range(1,a+1):
#     for j in range(1,a+1):
#         if i+j<=a+1:
#             print(chr(64+j),end=' ')
#     print()























'''
    @
   @ @ 
  @ @ @
 @ @ @ @
@ @ @ @ @
'''

# a=5
# for i in range(1,a+1):
#     for j in range(1,a+1):
#         if i+j>=a+1:
#             print('@',end=' ')
#         else:
#             print('',end=' ')
#     print()








'''
! A B C D E 
!   B C D E 
!     C D E
!       D E
!         E
'''
# a=5
# for i in range(1,a+1):
#     print('!',end=' ')
#     for j in range(1,a+1):
        
#         if i<=j:
#             print(chr(64+j),end=' ')
#         else:
#             print(' ',end=' ')
#     print()




'''
! 1 2 3 4 5 
! 1 2 3 4 
! 1 2 3
! 1 2
! 1
'''
# a=5
# for i in range(1,a+1):
#     print('!',end=' ')
#     for j in range(1,a+1):
#         if i<=j:
#             print(j-i+1,end=' ')
#     print()













'''
! K
! k u 
! k u l
! k u l d
! k u l d e
! k u l d e e
! k u l d e e p
'''
# b='kuldeep'
# for i in range(len(b)): 
#     print('!',end=' ')
#     for j in range(len(b)):
#         if i>=j:
#             print(b[j],end=' ')            
#     print()












# '''
# A 
# B B 
# C C C
# D D D D
# E E E E E
# '''
# a=5
# for i in range(1,a+1):
#     for j in range(1,a+1):
#         if i>=j:
#             print(chr(64+i),end=' ')
#     print()




















# '''
#     *
#    * *
#   * * *
#  * * * *
# * * * * *
#  * * * *
#   * * *
#    * *
#     *
# '''
# a=5
# for i in range(1,a+1):
#     for j in range(1,a+1):
#         if i+j>a+1:
#             print('*',end=' ')
#         else:
#             print(' ',end='')
#     print()
# for d in range(a+1,1,-1):
#     for k in range(a+1,1,-1):
#         if d>=k:
#             print('*',end=' ')
#         else:
#             print(' ',end='')
#     print()






'''
        *
      * * *
    * * * * *
  * * * * * * *
* * * * * * * * *
'''

# a=5
# for i in range(1,a+1):
#     for s in range(1,(a-i)+1):
#         print(' ',end=' ')
#     for j in range(1,(i*2-1)+1):
#             print('*',end=' ')
#     print()












'''
* * * * * * * * * 
  * * * * * * * 
    * * * * *
      * * *
        *
        '''
# a=5
# for i in range(a,0,-1):
#     for s in range(1,(a-i)+1):
#         print(' ',end=' ')
#     for j in range(1,(i*2-1)+1):
#             print('*',end=' ')
#     print()












'''
        * 
      * * * 
    * * * * *
  * * * * * * *
* * * * * * * * *
  * * * * * * *
    * * * * *
      * * *
        *
'''
# a=7
# for i in range(1,a):
#     for s in range(1,(a-i)+1):
#         print(' ',end=' ')
#     for j in range(1,(i*2-1)+1):
#             print('*',end=' ')
#     print()
# for i in range(a,0,-1):
#     for s in range(1,(a-i)+1):
#         print(' ',end=' ')
#     for j in range(1,(i*2-1)+1):
#             print('*',end=' ')
#     print()












'''
        1 
      1 2 3 
    1 2 3 4 5
  1 2 3 4 5 6 7
1 2 3 4 5 6 7 8 9
'''
# a=5
# for i in range(1,a+1):
#     for s in range(1,(a-i)+1):
#         print(' ',end=' ')
#     for j in range(1,(i*2-1)+1):
#         print(j,end=' ')
#     print()











'''
        A
      A B C
    A B C D E
  A B C D E F G
A B C D E F G H I
'''
# a=5
# for i in range(1,a+1):
#     for s in range(1,(a-i)+1):
#         print(' ',end=' ')
#     for j in range(1,(i*2-1)+1):
#         print(chr(j+64),end=' ')
#     print()



























