import json

f=open('a.json', 'w')
lst=[]
for i in range(3):
    dct={
        'name':input(),
        'surname':input(),
        'age':int(input())
    }
    lst.append(dct)
json.dump(lst,f,indent=4)
f.close()