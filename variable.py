#To compare two number 
from math import factorial


a=int(input("enter the value of a"))
b=int(input("enter the value of b"))
if a>b:
    print(f"the value {a} is greater than{b}")
elif b>a:
    print(f"the value {b} is greater than {a}")
else:
    print(f"both {a} and {b} are equal")
    
    
# To find the area of circle
r=int(input("enter the value of radious: "))
area=3.14*r*r
print(f"the area of the circle is {area}")


# To find the largest of three numbers
a=int(input("enter the vaue of number1: "))
b=int(input("enter the vaue of number2: "))
c=int(input("enter the vaue of number3: "))
if a>=b and a>=c:
    print(f"{a} is the largest number")
elif b>=a and b>=c:
    print(f"{b} is the largest number")
else:
    print(f"{c} is the largest number")
    

# To check whether the number is even or odd
a=int(input("Enter the 1st number: "))
if a%2==0:
    print(f"the number {a} is even number")
elif a%3==0:
    print(f"the number {a} is odd number")
    
```
a=input("enter your name: ")
b=int(input("enter your age: "))
c=int(input"enter your cgpa: "))
print(f'''
      hello {a} /m
      your age is {b} /n
      your cgpa is {c}''')

# To check whether the number is positive, negative or zero
num=  int (input ("Enter your number:"))
if num>0:
    print (f"the number {num} is positive number")
elif num<0:
    print (f"the {num} is negative number ")
else:
    print (f"the number is zero")
    
# To find the factorial of a number
num= int (input ("Enter the number for: "))
fractorial=1
for i in range (1,num+1):
    fractorial=fractorial*i
    print (f" the factorial of {num} is {fractorial}")



