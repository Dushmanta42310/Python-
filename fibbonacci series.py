n =  int(input("enter the number"))
a =0
b =1
print (a,b, end =' ')
for i in range(0,n):
    c = a+b
    print (c, end =' ')
    a = b
    b = c

