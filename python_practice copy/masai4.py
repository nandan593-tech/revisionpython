import csv 
import json
with open("restaurant.csv","r") as f:
    orders=csv.DictReader(f)
    for order in orders:
        print(order)