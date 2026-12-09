str = input("enter the string ")
rev = ''

for i in str:
    rev= i+rev

print(f"the reverse is {rev}")

if rev == str:
    print(f"the str is {rev} palindrome")
else:
    print(f"the str is {str} palindrome")