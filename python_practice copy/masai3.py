import json
"""restaurant={"Name":"pistaHouse","Item":"Coffee","price":50}
with open("restaurants.json","w") as f:
    json.dump(restaurant,f)"""
with open("restaurants.json","r") as f:
    t=json.load(f)
print(t)