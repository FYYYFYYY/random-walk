import matplotlib.pyplot as plt
import numpy as np



def factorial(x):
    x = int(x)
    for i in range(x - 1, 1, -1):
        x = i * x
    if x == 0:
        return 1
    return x


def probabilidad3D(N: int, q1: int, q2: int, q3: int):
    q1 = abs(q1)
    q2 = abs(q2)
    q3 = abs(q3)

    if q1 + q2 + q3 > N or (N - q1 - q2 - q3) % 2 != 0:
        return 0

    sumatorio = 0

    phi = int((N - q1 - q2 - q3) / 2)

    for j1 in range(phi + 1):
        for j2 in range(phi - j1 + 1):
            j3 = phi - j1 - j2
            a = factorial(q1 + j1)*factorial(j1)*factorial(q2 + j2)*factorial(j2)*factorial(q3 + j3)*factorial(j3)

            sumatorio = sumatorio + 1/a

    return sumatorio * factorial(N) / (6 ** N)


N = 10
s = 0

for i in range(-N, N + 1):
    matriz = np.eye(2*N + 1, 2*N + 1)
    for j in range(-N, N + 1):
        for k in range(-N, N + 1):
            valor = probabilidad3D(N,i,j,k)
            s = s + valor
            matriz[k+N][j+N] = ("%.5f" %valor)

    print(matriz)
    print()

print(s)

print(probabilidad3D(2,0,0,0))
