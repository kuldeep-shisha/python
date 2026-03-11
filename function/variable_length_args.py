# def pack(*t,**d):
#     print(type(t))
#     print(t)
#     print(type(d))
#     print(d)
# pack(10,20,30,40,50,a=10,b=20,c=60)






#! wp to convert int into binary
a=12
out=''
while a>=1:
    rem=a%2
    out=str(rem)+out
    a=a//2
print(int(out))

#! wp to convert binary to int
a=1100
power=len(str(a))-1
out=0
for i in str(a):
    out=out+2**power*int(i)
    power=power-1
print(out)



            


