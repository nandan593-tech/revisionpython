import csv
"""with open("restaurant.csv","w",newline="") as f:
    up=csv.writer(f)
    up.writerow([["restaurantName"],["item"],["price"],["rating"]])
    up.writerow([["pistahousee"],["chocolate"],["30"],["4"]])
    up.writerow([["turf"],["coffee"],["55"],["3"]])
    up.writerow([["hyderabadchefs"],["tea"],["50"],["5"]])
with open("restaurant.csv","r",newline="") as f:
    up=csv.reader(f)
    for row in up:
        print(row)"""
with open("restaurant.csv","r") as f:
    up=csv.DictReader(f)
    up=list(up)
    print(up[0])
