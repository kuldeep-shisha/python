# try:
#     a=int(input('enter a number :'))
#     b=int(input('enter a number :'))
#     c=a/b

#! SPECIFIC EXCEPTION 
# except ValueError:
#     print('Value should be integer Only')
# except ZeroDivisionError:
#     print('B value should not be zero')

#! GENERIC EXCEPTION  
# except Exception as a:
#     print(a)
#     print('ALL TYPES OF ERROR ARE HANDLED')


#! DEFAULT EXCEPTION 
# except Exception as a:
#     print(a)
#     print('ALL TYPES OF ERROR ARE HANDLED')
# except KeyboardInterrupt:
#     print('do not press any key')



#! custom exception 

# class CUSTOMIZED(Exception):
#     def __init__(self, message='can not divided by zero'):
#         super().__init__(message)
# try:
#     a=int(input('enter a number :'))
#     b=int(input('enter a number :'))
#     if b==0:
#         raise CUSTOMIZED()
#     else:
#         print(a/b)
# except CUSTOMIZED as e:
#     print(e)




# class CUSTOMIZED(Exception):
#     def __init__(self, message='can not divided by zero'):
#         super().__init__(message)
# a=int(input('enter a number :'))
# b=int(input('enter a number :'))
# if b==0:
#     raise CUSTOMIZED()
# else:
#     print(a/b)

