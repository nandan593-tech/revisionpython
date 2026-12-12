with open("restaurants.txt","w") as f:
    f.write("hello")

with open("restaurants.txt","r") as f:
    data=f.read()
print(data)
with open("restaurants.txt","a") as f:
    f.write("nandan")
with open("restaurants.txt","r") as f:
    data=f.readlines()
    print(data)
with open("restaurants.txt","a") as f:
    f.write("hero")
with open("restaurants.txt","r") as f:
    data=f.readlines()
    print(data)
