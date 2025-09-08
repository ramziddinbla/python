import re

while True:
    d=0
    a=input("parol: ")
    if len(a)<8:
        d+=1
        print("parol kamida 8 belgidan iborat bo'lishi kerak")
    x=re.search('[A-Z]', a)
    if x==None:
        d+=1
        print("parolda kamida bitta katta harf bo'lishi kerak")
    x=re.search('[0-9]', a)
    if x==None:
        d+=1
        print("parolda kamida bitta raqam bo'lishi kerak")
    x=re.search('[^a-zA-Z0-9]', a)
    if x==None:
        d+=1
        print("parolda kamida bitta maxsus belgi (masalan: @, #, $) bo'lishi kerak")
    if d==0:
        print("parol kuchli")
        break