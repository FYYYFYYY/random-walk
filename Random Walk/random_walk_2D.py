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

def probabilidad2D(N,q1,q2):
    q1 = abs(q1)
    q2 = abs(q2)

    if abs(q1) + abs(q2) > N or (N - abs(q1) - abs(q2))%2 != 0:
        return 0

    sumatorio = 0

    phi = int((N - abs(q1) - abs(q2)) / 2)

    for i in range(phi + 1):
        a = factorial(q1 + i) * factorial(i) * factorial(phi + q2 - i) * factorial(phi - i)
        sumatorio = sumatorio + 1 / a

    return sumatorio * factorial(N) / (4 ** N)




N = 10
x = []
y = []
z = [0 for i in range((2*N+1)**2)]
dx = [0.5 for i in range((2*N+1)**2)]
dy = [0.5 for i in range((2*N+1)**2)]
dz = []
s = 0
for i in range(-N, N+1):
    for j in range(-N, N+1):
        x.append(i)
        y.append(j)
        dz.append(probabilidad2D(N, i, j))
        s = s + probabilidad2D(N, i, j)

print(s)

fig = plt.figure()
axe = fig.add_subplot(projection="3d")

axe.bar3d(x,y,z,dx,dy,dz)
plt.show()