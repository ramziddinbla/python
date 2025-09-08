lst1=[1,1,2,3,4,5,8,13,21,34,55,89]
lst2=[1,2,3,4,5,6,7,8,9,10,11,12,13]
new=[]
c=0
for i in lst1:
    if lst2.count(i)>=1 and new.count(i)==0:
        new.append(i)
print(new)