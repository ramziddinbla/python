lst=['alik','found','ation','782134562','arsenal']
a=len(lst[0])
count=-1
for i in lst:
    count+=1
    if a<len(i):
        a=len(i)
        ind=count
print(lst[ind])
