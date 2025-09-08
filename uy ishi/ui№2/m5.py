a, b=int(input("yoshingizni kiriting: ")),int(input("qancha yil obuna bo'lgansiz: "))
narx=15
print(f"asosiy narx: {narx}$")
if a>=50:
    print("yosh bo'yicha chegirma: 20%")
    narx=narx*80/100
if 5>b>=3:
    print("obuna bo'yicha chegirma: 10%")
    narx=narx*90/100
elif b>=5:
    print("obuna bo'yicha chegirma: 15%")
    narx=narx*85/100
print(f"Yakuniy narx: {narx}")