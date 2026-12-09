n = int(input("enter the number"))
temp = n
rev =0
while n > 0:
    l = n%10              #find last digit
    rev = rev*10+l        #find rev
    n = n//10             #remove last digit
if rev == temp:
    print(f"the number {temp} is palindrome")
else:
    print(f"the number {temp} is not palindrome")