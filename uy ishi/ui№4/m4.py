lst=[(0,2,0,0), (0,3,2,2), (1,3,2,4,3), (4,1,2,4)]
lst1=[]
for i in lst:
    smt=[]
    for x in i:
        smt.append(i.count(x))
    lst1.append(tuple(smt))
print(lst1)