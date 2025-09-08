import json
with open('a.json') as f:
    for i in json.load(f):
        if 'Matematika' in i['subjects']:
            print(i)