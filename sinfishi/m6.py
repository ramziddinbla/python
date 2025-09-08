import json
with open('a.json') as f:
    a=max(json.load(f), key=lambda x: x['son'])
    print(a['name'])
