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

def solveUpper(A, b):
    # xi = 1/rii (bi - für j=i+1 bis n: rij*xj
    n = len(b)

    x = np.zeros(n)
    x[n-1,0] = b[n-1,0] / A[n-1, n-1]

    for i in range(n-2, -1, -1):
        s = 0
        for j in range(i+1, n):
            s += A[i, j] * x[j]
        x[i,0] = (b[i,0] - s) / A[i, i]
    return x

def myQRSolver(A, b):
    Q, R = np.linalg.qr(A)
    b_new = Q.T @ b

    return solveUpper(R, b_new)

if __name__ == '__main__':
    solveUpper(A, b)


