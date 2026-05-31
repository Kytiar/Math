from prettytable import PrettyTable
from math import *
import numpy as np
import matplotlib.pyplot as plt


# Система функций нелинейных уравнений
def F(x):
    return np.array([sin(x[0]) + 2 * x[1] - 2,
                     cos(x[0]) + x[1] - 1.5])


# Матрица Якоби
def J(x):
    return np.array([[cos(x[0]), 2],
                     [-sin(x[0]), 1]])


# Градиент функции Φ(x1,x2)
def grad(x):
    f1 = sin(x[0]) + 2 * x[1] - 2
    f2 = cos(x[0]) + x[1] - 1.5
    return np.array([
        2 * f1 * cos(x[0]) + 2 * f2 * (-sin(x[0])),
        2 * f1 * 2 + 2 * f2 * 1
    ])


# Функция ввода точности вычислений
def input_accuracy():
    while True:
        try:
            toch = float(input("Введите точность вычислений = "))
            if 0 < toch < 1:
                break
            else:
                print("Некорректный ввод. Введите число в интервале (0,1).")
        except ValueError:
            print("Некорректный ввод. Введите десятичное число через точку.")
    return int(abs(log10(toch))) + 1, toch


# Функция ввода шагового множителя
def input_alpha():
    while True:
        try:
            a = float(input("Введите шаговый множитель α = "))
            if 0 < a < 1:
                break
            else:
                print("Число должно быть в интервале (0, 1).")
        except ValueError:
            print("Некорректный ввод. Введите число через точку.")
    return a


# Функция вычисления нормы вектора
def norm(x):
    return np.max(np.abs(x))


# Локализация корня системы уравнений
def plot_function():
    x = np.linspace(0.5, 0.8, 400)
    y = np.linspace(0.6, 0.8, 400)
    X, Y = np.meshgrid(x, y)
    f1 = np.sin(X) + 2 * Y - 2
    f2 = np.cos(X) + Y - 1.5

    plt.figure(figsize=(8, 6))
    plt.contour(X, Y, f1, levels=[0], colors="r", linewidths=2)
    plt.contour(X, Y, f2, levels=[0], colors="b", linewidths=2)
    plt.xlabel("x1")
    plt.ylabel("x2")
    plt.title("Локализация корня системы: sin(x1)+2x2=2, cos(x1)+x2=1.5")
    plt.grid(True)
    plt.show()


# Метод Ньютона
def Newton(x):
    inverse_J = np.linalg.inv(J(x))
    x -= inverse_J @ F(x)
    return x


# Метод наискорейшего спуска
def Spusk(x):
    x -= a * grad(x)
    return x


# Реализация методов
def realization(x1, x2, method, method_name):
    x = np.array([x1, x2])
    x_old = np.copy(x)
    dx = 10.0
    k = 0
    mytable = PrettyTable()
    mytable.field_names = ["k", "x1", "x2", "Норма"]
    mytable.add_row([k, round(x[0], kol_zn), round(x[1], kol_zn), "-"])

    while dx > toch:
        x = method(x)
        k += 1
        dx = norm(x - x_old)
        x_old = np.copy(x)
        mytable.add_row(
            [k, round(x[0], kol_zn), round(x[1], kol_zn), round(dx, kol_zn)]
        )
    print(f"\n{method_name}:")
    print(mytable)
    return x


def main():
    global a, toch, kol_zn

    print("Локализация корня системы уравнений:")
    plot_function()

    # Начальное приближение
    x1 = float(input("Введите начальное приближение x1 = ") or "0.6")
    x2 = float(input("Введите начальное приближение x2 = ") or "0.7")

    kol_zn, toch = input_accuracy()
    a = input_alpha()

    x_Newton = realization(x1, x2, Newton, "Метод Ньютона")
    print(f"Результат: x1 = {x_Newton[0]:.{kol_zn}f} x2 = {x_Newton[1]:.{kol_zn}f}")

    x_Spusk = realization(x1, x2, Spusk, "Метод наискорейшего спуска")
    print(f"Результат: x1 = {x_Spusk[0]:.{kol_zn}f} x2 = {x_Spusk[1]:.{kol_zn}f}")


if __name__ == "__main__":
    main()