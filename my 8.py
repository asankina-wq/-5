N = int(input("Введите количество кнатов: "))
galleons = N // (17 * 29)
remainder = N % (17 * 29)
sickles = remainder // 29
knuts = remainder % 29          
if galleons > 0:
    print(galleons, "галлеон(ов)")
if sickles > 0:
    print(sickles, "сикль(ей)")
if knuts > 0:
    print(knuts, "кнат(ов)")