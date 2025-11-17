height = int(input("Введите рост: "))
weight = int(input("Введите вес: "))
imt = weight / ((height / 100) ** 2)
print("ИМТ:", round(imt, 2))
if imt < 16:
    print("Выраженный дефицит массы тела")
elif 16 <= imt <= 18.49:
    print("Недостаточная масса тела")
elif 18.5 <= imt <= 24.99:
    print("Норма")
elif 25 <= imt <= 29.99:
    print("Избыточная масса тела")
elif 30 <= imt <= 34.99:
    print("Ожирение первой степени")
elif 35 <= imt <= 39.99:
    print("Ожирение второй степени")
else:
    print("Ожирение третьей степени")