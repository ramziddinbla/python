import json
with open('product_material.json') as f:
    a=input('material nomini kiriting: ')
    lst=[]
    for i in json.load(f):
        if i['is_available']==True and a==i['material']:
            lst.append(i['price'])
    lst=sorted(lst)
    for i in lst:
        print(f'${i}')