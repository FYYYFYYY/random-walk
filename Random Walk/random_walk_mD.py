import numpy as np
import math
from math import factorial



def probabilidad(x: int, N: int, q: np.ndarray)-> float:
    q = np.abs(q)

    q_ = q[:-1].copy()
    qf = q[-1]

    if np.sum(q_) + np.abs(2*qf - N + np.sum(q_)) > N or (N - np.sum(q_) - np.abs(2*qf - N + np.sum(q_))) % 2 != 0:
        return 0

    phi = int((N - np.sum(q_) - np.abs(2*qf + np.sum(q_) - N))/2)
    
    index = np.zeros(x-1, dtype=int)

    def f(x, N, index):
        v = 1
        for j in range(x-1):
            v *= math.factorial(q[j] + index[j]) * math.factorial(index[j])

        return math.factorial(N) / (math.factorial(np.abs(2*qf - N + np.sum(q_)) + phi - np.sum(index)) * math.factorial(phi - np.sum(index)) * v)
    
    def suma_index(index, i):
        try:
            index[i] += 1
            if np.sum(index) > phi:
                index[i] = 0
                return suma_index(index, i-1)
            else:
                return index
        except IndexError:
            return None


    suma = f(x, N, index)
    condition = True
    while condition:
        index = suma_index(index, -1)
        if index is None:
            condition = False
            continue

        suma += f(x, N, index)

    return suma


x, N = (2, 4)
suma = 0
for i in range(-N, N + 1):
    # for j in range(-N + abs(i), N - abs(i) + 1):
        for k in range(0, N - abs(i)+ 1):  #  - abs(j) 
            
            a = probabilidad(x, N, np.array([i, k]))
            print(f"a = {a} | i = {i}, k = {k}, {2*k + abs(i) - N}")
            suma += a

print(suma)
print((2*x)**N)


def sum_arr(x, N, arr: np.ndarray, i):
    try:
        arr[i] += 1
    except IndexError:
        return None
    
    for j in range(-1, i, -1):
        arr[j] = arr[i]

    if np.sum(arr) > N:
        return sum_arr(x, N, arr, i-1)
    
    return arr



def probabilidad_2(x, N, q):
    phi = (N - np.sum(q))//2

    index = np.zeros(x-1, dtype=int)

    def f(x, N, index):
        v = 1
        for j in range(x-1):
            v *= math.factorial(q[j] + index[j]) * math.factorial(index[j])

        return math.factorial(N) / (math.factorial(q[-1] + phi - np.sum(index)) * math.factorial(phi - np.sum(index)) * v)
    
    def suma_index(index, i):
        try:
            index[i] += 1
            if np.sum(index) > phi:
                index[i] = 0
                return suma_index(index, i-1)
            else:
                return index
        except IndexError:
            return None

    suma = f(x, N, index)
    condition = True
    while condition:
        index = suma_index(index, -1)
        if index is None:
            condition = False
            continue

        suma += f(x, N, index)

    return suma


s = 0
q = np.zeros(x, dtype=int)
condition = True
while condition:
    print(q)

    p = probabilidad_2(x, N, q)
    print(p)
    print()

    s += p

    q = sum_arr(x, N, q, -1)
    if q is None:
        condition = False

print(s)