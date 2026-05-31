import matplotlib.pyplot as plt
import numpy as np
from math import *
from math import log10, log, e, sqrt, sin


# функция ввода требуемой точности вычислений с проверкой корректности
def accuracy():
    while True:
        try:
            toch = float(input("Введите точность вычислений = "))
            if 0 < toch < 1:
                break
            else:
                print(
                    "Некорректный ввод точности вычисления."
                    "Введите десятичное число в интервале от (0,1)."
                )
        except ValueError:
            print(
                "Некорректный ввод точности вычисления."
                "Введите десятичное число через точку."
            )
    return int(abs(log10(toch))), toch


# Реализация метода Гаусса для решения системы нормальных уравнений
def gaussian_elimination(matrix):
    augmented_matrix = np.array(matrix, dtype=float)
    rows, cols = augmented_matrix.shape

    for i in range(rows):
        # Приведение к верхнетреугольному виду
        for j in range(i + 1, rows):
            factor = augmented_matrix[j, i] / augmented_matrix[i, i]
            augmented_matrix[j, i:] -= factor * augmented_matrix[i, i:]

    # Обратный ход
    solution = np.zeros(rows)
    for i in range(rows - 1, -1, -1):
        solution[i] = augmented_matrix[i, -1] / augmented_matrix[i, i]
        for j in range(i + 1, rows):
            solution[i] -= augmented_matrix[i, j] * solution[j] / augmented_matrix[i, i]
    return solution


# Функции для аппроксимации (только те, что указаны в задании)
def function1(x, a, b, c):
    return a * (x ** 2) + b * x + c


def function2(x, a, b, c):
    return a * log(x) + b * (e ** x) + c


# функция составления системы нормальных уравнений
def matrix_result(nom_func, n, x, y):  # n - количество параметров функции
    matrix = np.zeros((n, n + 1))

    # Выбор функции для аппроксимации
    functions = {
        1: [lambda x: x ** 2, lambda x: x, lambda x: 1],
        2: [lambda x: log(x), lambda x: e ** x, lambda x: 1]
    }
    f = functions[nom_func]

    # Составление системы нормальных уравнений
    for i in range(n):
        for j in range(n):
            matrix[i][j] = sum([f[i](k) * f[j](k) for k in x])
        matrix[i][n] = sum([y[k] * f[i](x[k]) for k in range(len(x))])
    return matrix


# функция вывода результатов
def Conclusion(nom_func, n, function, formula_func, str_f, x, y, kol_zn):
    print(f"\n\n{formula_func}")

    # Вычисление коэффициентов системы нормальных уравнений
    matrix = matrix_result(nom_func, n, x, y)

    # Вывод нормальной системы уравнений
    print("Система нормальных уравнений:")
    for i in range(n):
        equation = " + ".join([f"{round(matrix[i][j], kol_zn)} * {str_f[j]}" for j in range(n)])
        print(f"{equation} = {round(matrix[i][n], kol_zn)}")

    # Вычисление решения методом Гаусса
    solution = gaussian_elimination(matrix)

    # Вывод вида аналитической функции
    print("Аналитический вид функции:")
    print("y =", " + ".join([f"{round(coef, kol_zn)} * {func}" for coef, func in zip(solution, str_f)]))

    # Вычисление значений y по построенной функции
    yf = [function(i, *solution) for i in x]

    # Вычисление и вывод невязки
    nevazka = sqrt(sum([(yf[i] - y[i]) ** 2 for i in range(len(x))]))
    print(f"Невязка = {round(nevazka, kol_zn)}")

    # Визуализация результатов
    plt.scatter(x, y, label="Исходные данные")
    plt.plot(x, yf, label=f"Аппроксимирующая функция {formula_func}", color='black')
    plt.ylabel("y")
    plt.xlabel("x")
    plt.legend()
    plt.show()


def main():
    # ВАШИ ИСХОДНЫЕ ДАННЫЕ
    x = np.array([0.235, 0.569, 0.903, 1.237, 1.571, 1.906, 2.240, 2.574, 2.908])
    y = np.array([1.082, 1.563, 2.182, 3.078, 3.816, 4.500, 5.443, 6.209, 7.082])

    # Вывод исходных данных в виде графика
    plt.scatter(x, y, label="Исходные данные")
    plt.legend()
    plt.ylabel("y")
    plt.xlabel("x")
    plt.title("Исходные данные")
    plt.show()

    # Вызов функции задания точности вычислений
    kol_zn, toch = accuracy()

    # Аппроксимация только двумя функциями из задания
    Conclusion(1, 3, function1, "y = a*x^2 + b*x + c", ['x^2', 'x', '9'], x, y, kol_zn)
    Conclusion(2, 3, function2, "y = a*ln(x) + b*e^x + c", ['ln(x)', 'e^x', '9'], x, y, kol_zn)


if __name__ == "__main__":
    print("Аппроксимация функции методом наименьших квадратов")
    main()