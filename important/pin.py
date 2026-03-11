# # a=input('enter number')

# # if len(a)==4:
# #     if int(a[0])==int(a[1])-1 and int(a[0])==int(a[2])-2:
# #         print('it will not store continous value')
# #     elif int(a[1])==int(a[2])-1 and int(a[1])==int(a[3])-2:
# #         print('it will not store continous value')
# #     elif a[0]==a[1]==a[2]:
# #         print('one digit not store 3 time repeat number')
# #     elif a[1]==a[2]==a[3]:
# #         print('one digit will not store 3 time repeat number')
# #     else:
# #         print('pin is validate')     
# # else:
# #     print('number should be 4 Digit')


pin1=int(input('enter a number'))
pin=str(pin1)
if len(pin)>=4:
    for i in range(len(pin)+1):
         if int(pin[i])==int(pin[i+1])==int(pin[i+2]):
           print('it contain 3 repeating digit')
           break
         elif int(pin[i])==int(pin[i+1])-1==int(pin[i+2])-2:
             print('it contain 3 consective')
             break
         else:
             print('pin is valid')
             break
else:
     print('pin must be 4 digits')                
