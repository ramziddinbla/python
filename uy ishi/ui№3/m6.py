lst=[[1,2],[6,0,2],[7,0],[2,1]]
sm=sum(lst[0])
count=-1
for i in lst:
    count+=1
    if sm<sum(i):
        sm=sum(i)
        ind=count
print(lst[ind])