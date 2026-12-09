print("welcome to day 2 of python course")
print(5)
print(5 + 3)
print(4-2)
print(2 * 3)
print(8 / 2)

"""
# is used for 'comment' in python
the example of escape sequence
"""

# '''/""" triple single/doubble quotes are used for multi-line comments in python
print ("hey i am a good boy \n i am learning python") #here '\n' is used for new line of escape sequence

# '/' is used to escape "" doubble quote inside "" doubble quote in python
print("hey myself \"dushmanat\" \n and i am a \"good boy\"")

print('dushmanta',18,20)

#sep stands for seperator in python
print ('dushmanta',18,20,sep='_') #here '-' is used as seperator 

#end stand for end of line in python 
print ('dushmanta',18,20,sep='-',end='hi\n')# here 'hi' is used as end of line
print("hello")


a=4
print(a) # variable 4 is is integer datatype not an string datatype therefore no quotes
b="Dushmanta"
print(b) # variable Dushmanta is an string datatype therefore quotes are used
# type() function is used to check the datatype of variable in python
print("the type of a is ",type(a)) # here type() function is used to check the datatype of variable a
c=complex(7,8)
print("the type of c is ",type(c)) 
d=True #True/False is boolean datatype 
print ("the type of d is",type(d))



# Simple calculator using input()
a=input("input the first value :")
b=input("Input the second value :")
c=int(a)+int(b)
print (f"The sum of {a} and {b} is {c}")

# write an progra,,e add 2 hexadecimal binteger
n1=int(input("First hexadecimal integer") , base=16)
n2=int(input("second hexadecimal integer") , base=16)
n3=n1+n2
print(n1,n2,n3)

# write a programme to input 2 binary integer
b1=int(input("Enter first binary integer"), base=2)
b2=int(input("Enter second binary integer"), base=2)
b3=b1+b2
print(b1,b2,b3)


# write a programme to swap 2 float value
n1=float(input("Enter first float value "))
n2=float(input("Enter second value " ))
print("Before swapping",n1,n2)
n3=n1
n1=n2
n2=n3
print("After swapping",n1,n2)
n1=n1+n2
n2=n1-n2
n3=n1-n2
print("After swapping",n1,n2)

#write a programme for find area of circle
#pi*r*r
r=float(input("Enter radious of circle :"))
area=3.147*r*r
print (" area of circle is : ",round(area,2))

# conversion of boolean
b1=bool()
print(b1)
b2=bool(True)
print(b2)
b3=bool(0)
print(b3)
b4=bool(45)
print(b4)
b5=bool(0.0)
print(b5)
b6=bool(0.1)
print(b6)
b7= bool(0+0j)
print(b7)
b8= bool (1+2j)
print(b8)
b9=bool("A")
print(b9)
b10=bool("0")
print(b10)
b11=bool("")
print(b11)
b12=bool("false")
print(b12)
b13=bool("true")
print(b13)
























































      


































