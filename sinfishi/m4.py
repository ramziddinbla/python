import json
dct={}
with open('a.json') as f:
    for i in json.load(f):
        for x in i['subjects']:
            if x not in dct:
                dct[x]=[i['name']]
            else:
                dct[x].append(i['name'])
with open('b.json', 'w') as f:
    json.dump(dct, f, indent=4)