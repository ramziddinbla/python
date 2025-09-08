def wordcount(txt:str):
    txt=txt.lower()
    for i in txt.split():
        i=i.replace('.', '').replace(',', '')
        if i not in dct:
            if len(i)>1:
                dct[i]=txt.count(i)
            else:
                dct[i]=txt.count(f' {i} ')
dct={}
wordcount('Python is great A and Python is fun. Learning Python is a great experience.')
print(dct)