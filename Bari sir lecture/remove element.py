a =[1,5,3,6,7,8]
t = 3
k =0
for i in range(len(a)):
    if a[i] != t:
        a[k] = a[i]
        k=k+1

    print(a[:k])
    print(k)


