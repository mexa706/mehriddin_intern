def addition():
    a = int(input("Введите первое число: "))
    b = int(input("Введите второе число: "))
    print(a," + ",b," = ",a+b)

def subtraction():
    a = int(input("Введите первое число: "))
    b = int(input("Введите второе число: "))
    print(a, " - ", b, " = ", a - b)


def multiplication():
    a = int(input("Введите первое число: "))
    b = int(input("Введите второе число: "))
    print(a, " * ", b, " = ", a * b)


def division():
    a = int(input("Введите первое число: "))
    b = int(input("Введите второе число: "))
    print(a, " / ", b, " = ", a / b)

def menu():
    print("*---------------*")
    print("|1---Сложение---|")
    print("|2---Вычитание--|")
    print("|3---Умножение--|")
    print("|4---Деление----|")
    print("|0---Выход------|")
    print("*---------------*")

stop = True
while stop:
    menu()
    a = int(input("Выберите команду: "))
    match a:
        case 1:
            addition()
        case 2:
            subtraction()
        case 3:
            multiplication()
        case 4:
            division()
        case 0:
            stop=False
        case _:
            print("Ввод не корректный, попробуйте заново ")


