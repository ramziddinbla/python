def bigpr(son:int):
    ls=(sorted(lst, key=lambda value: value['price'], reverse=True))
    for i in range(son):
        print(ls[i])
lst=[
    {'name':'bread', 'price': 100},
    {'name':'wine', 'price': 138},
    {'name':'meat', 'price': 15},
    {'name':'water', 'price': 1}
    ]
bigpr(int(input()))