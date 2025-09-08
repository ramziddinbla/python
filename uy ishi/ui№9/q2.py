import json
with open('product_material.json') as f:
    for i in json.load(f):
        if i['is_available']==False and i['price']<1000:
            print(i['material'])