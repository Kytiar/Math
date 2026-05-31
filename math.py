import numpy as np
from prettytable import PrettyTable

# Исходные данные
A = np.array([
    [4.855, 1.239, 0.272, 0.258],
    [1.491, 4.954, 0.124, 0.236],
    [0.456, 0.285, 4.354, 0.254],
    [0.412, 0.335, 0.158, 2.874]
], dtype=float)

b = np.array([1.192, 0.256, 0.852, 0.862], dtype=float)

# Ввод точности
toch = float(input("Введите точность вычислений: "))

# Метод Зейделя
def seidel_method(A, b, toch):
    n = len(A)
    x = np.zeros(n)
    k = 0

    table = PrettyTable()
    table.field_names = ["k", "x1", "x2", "x3", "x4", "Норма"]
    table.add_row([k, *[round(x[i], 4) for i in range(n)], "-"])

    w = toch + 1

    while w > toch:
        x_old = np.copy(x)

        for i in range(n):
            sum1 = sum(A[i, j] * x[j] for j in range(i))
            sum2 = sum(A[i, j] * x_old[j] for j in range(i + 1, n))
            x[i] = (b[i] - sum1 - sum2) / A[i, i]

        k += 1
        w = max(abs(x_old - x))
        table.add_row([k, *[round(x[i], 4) for i in range(n)], round(w, 4)])

    print(table)
    return x


# Проверка условия сходимости
print("Проверка условия сходимости:")
convergence_ok = True
for i in range(len(A)):
    sum_row = sum(abs(A[i, j]) for j in range(len(A)) if i != j)
    sum_row_rounded = round(sum_row, 3)
    condition = A[i, i] > sum_row
    print(f"{A[i, i]} > {sum_row_rounded} : {condition}")
    if not condition:
        convergence_ok = False

# Проверяем условие и прерываем программу
if not convergence_ok:
    print("\nУсловие сходимости не выполнено!")
    exit()


print("\nМетод Зейделя:")
x_seidel = seidel_method(A, b, toch)

print(f"\nРезультат:")
for i in range(len(x_seidel)):
    print(f"x{i + 1} = {x_seidel[i]:.3f}")