lst=[4,3,2,2]
lst1=lst.copy()
lst1.sort()
if lst==lst1:
    print("O'sish tartib")
lst1.sort(reverse=True)
if lst==lst1:
    print("Kamayish tartib")
else:
    print("tartibsiz")