a = int(input("Первый день :"))
b = int(input("Второй день :"))
c = int(input("Третий день :"))
if a == b == c:
    print(3)
elif a == b or a == c or b == c:
    print(2)
else:
    print(0)