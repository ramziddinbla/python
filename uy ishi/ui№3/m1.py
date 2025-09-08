lst, b=[[1,2,3],[4,5,6],[9,27],[2,0,10],[15],[0,1],[0],[1],[2,2,2]],[]
for i in lst:
    if(len(i))>=2:
        b.append(i)
sm, count=sum(b[0]), -1
for i in b:
    count+=1
    if sm<sum(i):
        sm=sum(i)
        ind=count
print(b[ind])
