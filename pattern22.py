n=int(input())
for i in range(1,n+1):
    for j in range(n-i):
        if i==n:
            print("*",end="")
        else:
            print(" ",end="")
    for k in range(i):
        if k==0:
            print("*",end="")
        elif i==n:
            print("*",end="")
        else: 
            print(" ",end="")
    for l in range(1,i):
        if l==i-1:
            print("*",end="")
        elif i==n:
            print("*",end="")
        else:
            print(" ",end="")
    print()