n = int(input("Enter the size of the array:- "))
arr = []

for i in range (n):
    val =int(input("Enter the values in the array:- "))
    arr.append(val)
    
print("the array is:- ",arr)

rem= int(input("enter the value to be rmoved from the array:- "))
arr.remove(rem)

print("the new array is:- ",arr)

pop= int(input("enter the index to be popped from the array:- "))
arr.pop(pop)

print("the new array is:- ",arr)

