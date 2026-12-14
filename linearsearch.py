t=int(input())
arr=[]
for i in range(t):
    x=input()
    arr.append(x)
target=input()

for j in range(len(arr)):
    if arr[j]==target:
        print("target Found")
    else:
        print("target not found")