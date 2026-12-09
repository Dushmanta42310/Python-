a=[3,5,7,4,1]
t =5

for  i in range(len(a)):
    for j in range(i+1,len(a)):
        if a[i] + a[j] == t:
            print(a[i],a[j])