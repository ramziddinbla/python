def zerocount(son:str):
    count=0
    for i in son+' ':
        if i=='0':
            count+=1
        else:
            return count
print(zerocount(input()))