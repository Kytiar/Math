# Подключение библиотек
import matplotlib.pyplot as plt
import numpy as np
from math import *

# Исходные данные
x = np.array([0.092, 0.772, 1.385, 2.108, 2.938])
y = np.array([3.161, 1.357, -0.158, -0.129, -4.438])


# Функция ввода требуемой точности вычислений с проверкой корректности
def accuracy_input():
    while True:
        try:
            toch = float(input("Введите точность вычислений = "))
            if 0 < toch < 1:
                break
            else:
                print("Некорректный ввод точности вычисления. Введите десятичное число в интервале от (0,1).")
        except ValueError:
            print("Некорректный ввод точности вычисления. Введите десятичное число через точку.")
    return int(abs(log10(toch))), toch


# Построение точек исходных данных
def plot_initial_data():
    plt.scatter(x, y, label="Исходные данные", color='red', zorder=5)
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title("Исходные данные")
    plt.grid(True, alpha=0.3)
    plt.legend()


# Вычисление коэффициентов полинома Лагранжа
def basis_polynomial():
    basis = []
    for i in range(len(x)):
        b = 1
        for j in range(len(x)):
            if i != j:
                b *= x[i] - x[j]
        basis.append((1 / b) * y[i])
    return basis


# Построение полинома Лагранжа
def lagrange_poly(x0, basis):
    result = 0
    formula = "L4(x) = "
    for i in range(len(x)):
        row = 1
        s = ""
        for j in range(len(x)):
            if i != j:
                row *= x0 - x[j]
                if s:
                    s += " * "
                s += f"(x - {x[j]:.3f})"
        result += basis[i] * row
        if i == 0:
            formula += f"{round(basis[i], kol_zn)} * {s}\n"
        else:
            formula += f" + {round(basis[i], kol_zn)} * {s}\n"
    return result, formula


# Вычисление конечных разностей
def finite_diff(table, i, j):
    return table[i + 1, j - 1] - table[i, j - 1]


# Вычисление разделённых разностей
def divided_diff(table, i, j):
    return (table[i + 1, j - 1] - table[i, j - 1]) / (x[i + j - 1] - x[i])


# Вычисление таблицы разностей
def diff_table(diff_func):
    n = len(y)
    table = np.zeros((n, n + 1))
    table[:, 0] = x
    table[:, 1] = y
    for j in range(2, n + 1):
        for i in range(n - j + 1):
            table[i, j] = diff_func(table, i, j)
    return table


# Построение полинома Ньютона
def newton_poly(x0, table):
    result = table[0, 1]
    formula = f"N4(x) = {table[0, 1]:.{kol_zn}f}"

    for i in range(1, len(x)):
        product = 1
        product_str = ""
        for j in range(i):
            product *= (x0 - x[j])
            if product_str:
                product_str += " * "
            product_str += f"(x - {x[j]:.3f})"

        coeff = table[0, i + 1]
        result += coeff * product
        formula += f" + {coeff:.{kol_zn}f} * {product_str}"

    return result, formula


# Построение линейного сплайна
def linear_spline(x0):
    result = 0
    formula = "φ(x) = "
    a = []
    b = []

    # Вычисляем коэффициенты для каждого отрезка
    for i in range(len(x) - 1):
        a_i = (y[i + 1] - y[i]) / (x[i + 1] - x[i])
        b_i = y[i] - a_i * x[i]
        a.append(a_i)
        b.append(b_i)

    found_interval = False
    for i in range(len(x) - 1):
        if x[i] <= x0 <= x[i + 1]:
            result = a[i] * x0 + b[i]
            found_interval = True
        if i > 0:
            formula += "\n"
        formula += f"{a[i]:.{kol_zn}f}*x + {b[i]:.{kol_zn}f},  {x[i]:.3f} ≤ x ≤ {x[i + 1]:.3f}"

    if not found_interval:
        print("Точка x0 выходит за границы интерполяционного отрезка.")
        return None, formula

    return result, formula


# Построение графика полинома Лагранжа
def plot_lagrange():
    x_values = np.linspace(min(x) - 0.1, max(x) + 0.1, 1000)
    basis = basis_polynomial()
    y_values = []
    for point in x_values:
        result = 0
        for i in range(len(x)):
            row = 1
            for j in range(len(x)):
                if i != j:
                    row *= point - x[j]
            result += basis[i] * row
        y_values.append(result)

    plt.plot(x_values, y_values, label="Полином Лагранжа", linewidth=2)
    plt.title('Полином Лагранжа')
    plot_initial_data()


# Построение графика полинома Ньютона
def plot_newton():
    x_values = np.linspace(min(x) - 0.1, max(x) + 0.1, 1000)
    table = diff_table(divided_diff)
    y_values = []
    for point in x_values:
        result = table[0, 1]
        for i in range(1, len(x)):
            product = 1
            for j in range(i):
                product *= (point - x[j])
            result += table[0, i + 1] * product
        y_values.append(result)

    plt.plot(x_values, y_values, label="Полином Ньютона", linewidth=2)
    plt.title('Полином Ньютона')
    plot_initial_data()


def plot_linear_spline():
    x_values = np.linspace(min(x) - 0.1, max(x) + 0.1, 1000)
    y_values = []
    for point in x_values:
        for i in range(len(x) - 1):
            if x[i] <= point <= x[i + 1]:
                a_i = (y[i + 1] - y[i]) / (x[i + 1] - x[i])
                b_i = y[i] - a_i * x[i]
                y_values.append(a_i * point + b_i)
                break
        else:
            if point < min(x):
                a_i = (y[1] - y[0]) / (x[1] - x[0])
                b_i = y[0] - a_i * x[0]
                y_values.append(a_i * point + b_i)
            else:
                a_i = (y[-1] - y[-2]) / (x[-1] - x[-2])
                b_i = y[-2] - a_i * x[-2]
                y_values.append(a_i * point + b_i)

    plt.plot(x_values, y_values, label="Линейный сплайн", linewidth=2)
    plt.title('Линейный сплайн')
    plot_initial_data()


def main():
    global kol_zn

    print("=" * 60)
    print("ИНТЕРПОЛЯЦИЯ ТАБЛИЧНО ЗАДАННЫХ ФУНКЦИЙ")
    print("=" * 60)
    print("Исходные данные:")
    for i in range(len(x)):
        print(f"x{i} = {x[i]:.3f}, y{i} = {y[i]:.3f}")
    print()

    # Вызов функции задания точности вычислений
    kol_zn, toch = accuracy_input()
    print(f"Точность вычислений: {toch} (знаков после запятой: {kol_zn})")
    print()

    # Вывод исходных данных в виде графика
    plt.figure(figsize=[10, 6])
    plot_initial_data()
    plt.title("Исходные данные")
    plt.show()

    # Ввод точки x0
    while True:
        try:
            x0 = float(input("Введите точку x0 = "))
            if min(x) <= x0 <= max(x):
                break
            else:
                print(f"Точка x0 должна находиться в интервале [{min(x):.3f}, {max(x):.3f}]")
        except ValueError:
            print("Некорректный ввод точки. Введите число")

    print("\n" + "=" * 50)
    print("ПОЛИНОМ ЛАГРАНЖА")
    print("=" * 50)
    basis = basis_polynomial()
    result_lagrange, formula_lagrange = lagrange_poly(x0, basis)
    print("Формула полинома Лагранжа:")
    print(formula_lagrange)
    print(f"Значение полинома Лагранжа L4({x0:.3f}) = {result_lagrange:.{kol_zn}f}")

    print("\n" + "=" * 50)
    print("ТАБЛИЦА РАЗДЕЛЁННЫХ РАЗНОСТЕЙ")
    print("=" * 50)
    divided_table = diff_table(divided_diff)
    print("Таблица разделённых разностей:")

    # Красиво выводим таблицу
    headers = ["x", "y"] + [f"Δ^{i}y" for i in range(1, len(x))]
    print(f"{headers[0]:<8} {headers[1]:<8} ", end="")
    for i in range(2, len(headers)):
        print(f"{headers[i]:<12}", end="")
    print()

    for i in range(len(x)):
        for j in range(len(x) + 1):
            if j <= len(x) - i:
                if j == 0:
                    print(f"{divided_table[i, j]:<8.3f}", end=" ")
                elif j == 1:
                    print(f"{divided_table[i, j]:<8.3f}", end=" ")
                else:
                    print(f"{divided_table[i, j]:<12.{kol_zn}f}", end=" ")
            else:
                print(f"{'':<12}", end=" ")
        print()

    print("\n" + "=" * 50)
    print("ПОЛИНОМ НЬЮТОНА")
    print("=" * 50)
    result_newton, formula_newton = newton_poly(x0, divided_table)
    print("Формула полинома Ньютона:")
    print(formula_newton)
    print(f"Значение полинома Ньютона N4({x0:.3f}) = {result_newton:.{kol_zn}f}")

    print("\n" + "=" * 50)
    print("ЛИНЕЙНЫЙ СПЛАЙН")
    print("=" * 50)
    result_linear_spline, formula_linear_spline = linear_spline(x0)
    print("Формулы линейного сплайна по отрезкам:")
    print(formula_linear_spline)
    if result_linear_spline is not None:
        print(f"Значение линейного сплайна φ({x0:.3f}) = {result_linear_spline:.{kol_zn}f}")

    # Сравнение результатов
    print("\n" + "=" * 50)
    print("СРАВНЕНИЕ РЕЗУЛЬТАТОВ")
    print("=" * 50)
    print(f"Полином Лагранжа: L4({x0:.3f}) = {result_lagrange:.{kol_zn}f}")
    print(f"Полином Ньютона:  N4({x0:.3f}) = {result_newton:.{kol_zn}f}")
    if result_linear_spline is not None:
        print(f"Линейный сплайн:  φ({x0:.3f}) = {result_linear_spline:.{kol_zn}f}")

    # Проверка точности в узлах
    print(f"\nПроверка в узле x0 = {x0:.3f}:")
    if abs(x0 - x[0]) < 1e-10:
        print(f"Точное значение в узле: y = {y[0]:.{kol_zn}f}")
        print(f"Отклонение полинома Лагранжа: {abs(result_lagrange - y[0]):.2e}")
        print(f"Отклонение полинома Ньютона: {abs(result_newton - y[0]):.2e}")

    # Вывод графиков на экран
    print("\nПостроение графиков...")
    plt.figure(figsize=[18, 5])
    plt.suptitle('ГРАФИКИ ИНТЕРПОЛЯЦИОННЫХ ФУНКЦИЙ', fontsize=14, fontweight='bold')

    plt.subplot(1, 3, 1)
    plot_lagrange()

    plt.subplot(1, 3, 2)
    plot_newton()

    plt.subplot(1, 3, 3)
    plot_linear_spline()

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()