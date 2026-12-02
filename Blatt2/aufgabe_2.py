import numpy as np

A = np.array([
        [ 1,  2],
        [ 3,  1],
    ])

b = np.array([
    [1],
    [2]
])


import numpy as np

def solveUpper(A, b):
    #       j=0  j=1    b
    #
    # i=0    1    2  |  1     x1
    # i=1    0    3  |  2     x2     =>  (x2 = 2/3)

    #

    n = len(b)

    x = [None] * n

    # n == len(A) == len(b) == 2
    # x2 direkt berechnen:
    x[n-1] = b[n-1] / A[n-1][n-1]

    # über alle zeilen iter
    for i in range(n - 2, -1, -1):

        s = 0

        # summe aus der formel. iter über die spalten bzw mult mit bekannten x außer beim 1. durchlauf
        for j in range(i + 1, n):
            s += A[i][j] * x[j]

        # neues x berechnen 
        x[i] = (b[i] - s) / A[i][i]

    return x

def myQRSolver(A, b):
    Q, R = np.linalg.qr(A)
    b_new = Q.T @ b

    return solveUpper(R, b_new)

if __name__ == '__main__':

    print(myQRSolver(A, b))
    print(np.linalg.solve(A, b))

