pin = int(input("Введите PIN код: "))
if pin < 1000 or pin > 9999:
    print("ERROR")
else:
    a = pin // 1000
    b = (pin // 100) % 10
    c = (pin // 10) % 10
    d = pin % 10
    if a == b or a == c or a == d or b == c or b == d or c == d:
        print("ERROR")
    elif 1900 <= pin <= 2050:
        print("ERROR")
    else:
        print("OK")