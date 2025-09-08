def get_top_user(data: list[tuple[str, int]]) -> str:
    a={}
    for i in data:
        if i[0] in a:
            a[i[0]]+=i[1]
        else:
            a[i[0]]=i[1]
    print(a)
    return max(a, key=lambda x: tuple(x)[1])
data = [("u1", 100),
        ('u2', 100)
]
print(get_top_user(data))