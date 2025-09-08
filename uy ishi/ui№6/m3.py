count=0
lst=[]
def half(a:int, b:int):
    global count
    if a<b:
        return
    else:
        lst.append(str(a))
        count+=1
        half(a/2, b)
half(int(input()), int(input()))
print(f'{count}\n{' -> '.join(lst)}')
