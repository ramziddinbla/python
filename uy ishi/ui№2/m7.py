while True:
    nm, a=input("kompaniyani nomini kiriting: "), int(input("aksiyani narxini kiriting: "))
    if a>100:
        print(f"{nm} ning aksiyasi qimmat")
    elif 50<a<100:
        print(f"{nm} ning aksiyasi o'rtacha")
    elif a>0:
        print(f"{nm} ning aksiyasi arzon")
    else:
        print("aksiyaning narxi musbat bo'lishi shart")