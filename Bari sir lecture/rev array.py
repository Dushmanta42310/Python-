a =[4,3,7,6,3]
left =0
right = len(a)-1
while left <right:
    a[left],a[right] = a[right],a[left]
    print (a)
    left +=1
    right-=1

