import matplotlib.pyplot as plt
import math
import numpy as np


def factorial(x):
    x = int(x)
    for i in range(x-1,1,-1):
        x = i*x
    if x == 0:
        return 1
    return x


def probabilidad1D(N,p):
    a = factorial((N - p)/2)
    b = factorial((N + p)/2)
    return factorial(N)/a/b/2**N


numero_de_pasos_total = 21

puntos = [i for i in range(-numero_de_pasos_total, numero_de_pasos_total + 1, 2)]

lista_probabilidad = []

for i in puntos:
    lista_probabilidad.append(probabilidad1D(numero_de_pasos_total, i))



desviacion_cuadratica_media = 0
for i in puntos:
    a = factorial((numero_de_pasos_total - i) / 2)
    b = factorial((numero_de_pasos_total + i) / 2)
    desviacion_cuadratica_media = desviacion_cuadratica_media + (i**2)/a/b

desviacion_cuadratica_media = factorial(numero_de_pasos_total)*desviacion_cuadratica_media/(2**numero_de_pasos_total)
print(desviacion_cuadratica_media)

def normal(x,sigma2,media = 0):
    a = math.exp(-((x-media)**2)/2/sigma2)
    return 2*a/((2*math.pi*sigma2)**0.5)


x = np.linspace(-numero_de_pasos_total,numero_de_pasos_total,1000)
y = []
for i in x:
    y.append(normal(i,desviacion_cuadratica_media))



plt.scatter(puntos, lista_probabilidad)
plt.plot(x, y)
plt.show()


print(probabilidad1D(10, 4))
