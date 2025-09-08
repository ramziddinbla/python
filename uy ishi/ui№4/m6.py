tpl=("Ada", 212,False,4567,"aziza")
for i in tpl:
    if not isinstance(i, str):
        i=str(i)
    x=i.lower()
    if x[::-1]==x:
        print(f"{i} -> polindrom")
    else:
        print(f"{i} -> polindrom emas")