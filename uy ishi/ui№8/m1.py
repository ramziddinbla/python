f=open('moshina.txt', 'r')
a={}
for i in f.read().split('\n'):
    if i.split(',')[4]  in a:
        a[i.split(',')[4]]+=1
    else:
        a[i.split(',')[4]]=1
b=max(a, key=a.get)
f.close()

j=open('moshina.txt', 'r')
c={}
for i in j.read().split('\n'):
    i=i.split(',')
    if max(a, key=a.get) in i[4]:
        if i[-1] in c:
            c[i[-1]]+=1
        else:
            c[i[-1]]=1
print(f"{b}ning eng ko'p moshinalari {max(c, key=c.get)}-da")
print(f"{b}ning eng kam moshinalari {min(c, key=c.get)}-da")

j.close()