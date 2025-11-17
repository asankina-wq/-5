num = int(input("Введите количество попугаев: "))
if 11 <= num <= 14:
    print(num, "попугаев")
elif num % 10 == 1:
    print(num, "попугай")
elif 2 <= num % 10 <= 4:
    print(num, "попугая")
else:
    print(num, "попугаев")