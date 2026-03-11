def unpack(a,b,c):
    print(a,b,c)

unpack(*'hii')          #h i i
unpack(*[10,12,14])     #10 12 14
unpack(*(45,25,35))     #45 25 35
unpack(*{10,12,14})     #10 12 14
unpack(*{'a':10,'b':10,'c':52}) #a b c
