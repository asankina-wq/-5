a, b, c = map(int, input("Введите высоты: ").split())
if a < b:
    a, b = b, a
if a < c:
    a, c = c, a
if b < c:
    b, c = c, b
print(a, b, c)