for i in range(100, 1000):
    if i%10==i//10%10 and i%10!=i//100 and i//10%10!=i//100:
        print(i, end=' ')
    elif i%10==i//100 and i%10!=i//10%10 and i//10%10!=i//100:
        print(i, end=' ')
    elif i//10%10==i//100 and i//10%10!=i%10 and i//100!=i%10:
        print(i, end=' ')