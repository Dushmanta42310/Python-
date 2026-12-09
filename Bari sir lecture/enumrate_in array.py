n=int(input("Enter the size of the array:- "))
arr =[]


for i in range(n):
    val=int(input("Enter the values in the array:- "))
    arr.append(val)
    
print(f"the array is:- {arr}")

for i in range(len(arr)):
    print (f'the index is {i} and value is {arr[i]}')
    
print("\nBy using enumerate function")
    
for i, value in enumerate(arr):
    print(f'the index is {i} and value is {value}')
    