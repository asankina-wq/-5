num = int (input("Введите число: "))
first_num = num // 1000
second_num = (num // 100) % 10
third_num = (num // 10) % 10
fourth_num = num % 10

if first_num == fourth_num and second_num == third_num:
    print("настоящее")
else:
    print("кривое")
