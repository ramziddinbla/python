lst=[(1,2,3),(2,2),(3,0,0)]
lst=[sorted(lst, key=lambda x: sum(x))]
print(lst)