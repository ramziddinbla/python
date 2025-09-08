import json
with open('a.json') as f:
    sm=0
    a=json.load(f)
    for i in a:
        sm+=i['age']
    print(sm/len(a))
    