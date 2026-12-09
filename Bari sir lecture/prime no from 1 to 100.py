n= int(input("Enter the no for find it prime or not:- "))
c=0
for i in range (1,100):
    if n%i ==0:
        c=c+1
if c ==2 :
    print(f"The Number {n} is Prime Number")
else :
    print(f"The Number {n} is not Prime Number")
