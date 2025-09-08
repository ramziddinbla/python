import random
a=random.randint(1, n:=int(input()))
b=0
for i in range(3):
    b+=1
    if int(input())==a:
        print("winner")
        break
    elif b==3:
        print("looser")