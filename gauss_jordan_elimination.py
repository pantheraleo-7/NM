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
    
    for i in reversed(range(r)):
        mat[i] /= mat[i, i]
        for prev_row in reversed(range(i)):
            above_pivot = mat[prev_row, i]
            if not isclose(above_pivot, 0, abs_tol=tol):
                mat[prev_row] -= above_pivot*mat[i]
    
    return mat[:, -1]


if __name__=='__main__':
    from inputlib import input_mat
    M = input_mat()
    
    print(solve(M))