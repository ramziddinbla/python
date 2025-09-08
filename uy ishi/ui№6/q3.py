def onlyused(txt:str):
    txt=txt.lower()
    for i in txt.split():
        i=i.replace('.', '').replace(',', '')
        if len(i)>1:
            if txt.count(i)==1:
                lst.append(i)
        elif len(i)==1:
            if txt.count(f' {i} ')==1:
                lst.append(i)
lst=[]
onlyused('Python is great and Python is fun. Learning Python is a great experience.')
print(lst)
