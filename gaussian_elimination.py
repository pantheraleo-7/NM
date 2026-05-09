import numpy as np
from math import isclose

def solve(mat, tol=1e-08):
    mat = np.array(mat, dtype=float)
    r, c = mat.shape
    
    for i in range(r):
        pivot = mat[i, i]
        for next_row in range(i+1, r):
            below_pivot = mat[next_row, i]
            if not isclose(below_pivot, 0, abs_tol=tol):
                if not isclose(pivot, 0, abs_tol=tol):
                    mat[next_row] -= (below_pivot/pivot)*mat[i]
                else:
                    mat[[i, next_row]] = mat[[next_row, i]]
                    pivot = below_pivot
    
    A, b = mat[::-1, -2::-1], mat[::-1, -1]
    x = []
    
    for eq, val in zip(A, b):
        sm = 0
        for i, coeff in enumerate(eq):
            if i==len(x):
                x.append((val-sm)/coeff)
                break
            sm += coeff*x[i]
    
    return x[::-1]


if __name__=='__main__':
    from inputlib import input_mat
    M = input_mat()
    
    print(solve(M))