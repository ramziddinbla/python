import json
with open('oyin.json') as f:
    srtd=sorted(json.load(f), key=lambda x:x['ball'], reverse=True)
    count=0
    for i in srtd:
        count+=1
        if count<4:
            print(f'top {count}: {i['name']}, ball: {i['ball']}')
with open('oyin.json', 'w') as f:
    srtd.pop()
    json.dump(srtd, f, indent=4)
