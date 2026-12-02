import numpy as np

A = np.array([
        [ 1,  2],
        [ 3,  1],
    ])

b = np.array([
    [1],
    [2]
])

# len(b) == 2
# n -1 == 2 - 1 = 1

import numpy as np

def solveUpper(A, b):
    n = len(b)
    x = np.zeros(n)

    # über alle zeilen iter
    for i in range(n - 1, -1, -1):

        s = 0

        # summe aus der formel. iter über die spalten bzw mult mit bekannten x außer beim 1. durchlauf
        for j in range(i + 1, n):
            s += A[i, j] * x[j]

        # neues x berechnen 
        x[i] = (b[i] - s) / A[i, i]

    return x

def myQRSolver(A, b):
    Q, R = np.linalg.qr(A)
    b_new = Q.T @ b

    return solveUpper(R, b_new)

if __name__ == '__main__':
    solveUpper(A, b)


