a, b=input(), input()
a, b=b[:2]+a[2:], a[:2]+b[2:]
a, b=a[:7]+b[7:], b[:7]+a[7:]
print(a, b, sep="\n")