import numpy as np

A = np.array([
        [ 1,  2],
        [ 3,  1],
    ])

B = np.array([
    [2, -1],
    [-1, 4]
])

    
def print_results(A_iter, U):
    np.set_printoptions(precision=6, suppress=True, linewidth=120)

    print("\n" + "=" * 50)
    print("              QR ALGORITHM RESULTS")
    print("=" * 50)

    for i, matrix in enumerate(A_iter):
        print(f"\nIteration {i}:")
        print("-" * 50)
        print(matrix)

    print("\n" + "=" * 50)
    print("Final matrix A':")
    print("=" * 50)
    print(A_iter[-1])

    print("\n" + "=" * 50)
    print("Transformation matrix U:")
    print("=" * 50)
    print(U)

    print("\n" + "=" * 50)
    print("Diagonal entries of A':")
    print("=" * 50)
    print(np.diag(A_iter[-1]))




if __name__ == '__main__':
    
    q,r = qr(A)
    print(qr_test_matmul(q,r))
    print("\n")
    A_iter, U =qr_alg(A)
    print_results(A_iter, U)
    
    B_iter, U =qr_alg(B)
    print_results(B_iter, U)
    print("\n\n\n\n erg: \n", U@B_iter[-1]@U.T)

    print("test verg. Eig; " ,np.linalg.eigvals(B))

