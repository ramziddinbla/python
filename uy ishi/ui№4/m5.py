lst=[(1,2),(2,3),(3,4)]
lst=[list(i) if isinstance(i, tuple) else i for i in lst ]
print(lst)