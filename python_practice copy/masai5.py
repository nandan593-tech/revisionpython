import sqlite3
import pandas as pd
conn=sqlite3.connect("restaurant.db")
def create(query):
    return conn.execute(query)
create("""CREATE TABLE IF NOT EXISTS RESTAURANTS(RESTAURANTNAME TEXT,ITEM TEXT,PRICE INTEGER , RATING INTEGER)""")