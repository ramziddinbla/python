def unic(txt:str, count:int=0):
    txt=txt.lower()
    for i in txt:
        if i.isalpha() and i not in lst:
            lst.append(i)
            count+=1
    return count
lst=[]
nat=unic('Python is great and Python is fun. Learning Python is a great experience.')
print(f'{lst}\nunikal harflar soni: {nat}')