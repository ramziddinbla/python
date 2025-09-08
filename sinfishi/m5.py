import json
with open('a.json') as f:
    sum=0
    for i in json.load(f):
        sum+=i['price']*i['son']
print(sum)