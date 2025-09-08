lst, a=[9,9,9,9], 0
for i in lst:
    a=a*10+i
a+=1
lst.clear()
while True:
    if a==0:
        break
    lst.append(a%10)
    a//=10
lst.reverse()
print(lst)