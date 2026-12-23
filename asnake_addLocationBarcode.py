import pandas as PD
import json
from asnake.client import ASnakeClient
import asnake.logging as logging
import datetime
import time

today_date = datetime.datetime.today().strftime('%Y-%m-%d')
logging.setup_logging(filename=f"location_barcode_{str(today_date)}.log", filemode="a")

client = ASnakeClient()

def row_converter(row, listy):
    count = 1
    pictionary = {}
    pictionary['Index'] = row[0]
    for item in listy:
        pictionary[item] = str(row[count])
        count += 1
    #print(pictionary)
    return pictionary

location_barcodes = input("excel file with barcode:")

df = PD.read_excel(location_barcodes, dtype=object)
listy = df.columns
for row in df.itertuples():
    valuables = row_converter(row, listy)
    my_location = client.get(f"{valuables['location_url']}").json()
    print(my_location)
    if "error" not in my_location.keys():
        if "barcode" not in my_location.keys():
            my_location['barcode'] = valuables['location_barcode']
            response = client.post(f"{valuables['location_url']}", json=my_location)
            if response.status_code == 200:
                print("Successfully inserted location barcode")
            else:
                print(response.status_code)
        else:
            print("Location barcode already exists")