"""1
23
345
4567
"""
n=int(input())
for i in range(n):
    for j in range(i):
        print(j+i,end="")
    print()