import numpy as np

def decompose(A):
    r, c = A.shape
    L = np.zeros((r, c))
    U = np.zeros((r, c))
    
    for i in range(r):
        for j in range(i, c):
            sm = sum(L[i, k]*U[k, j] for k in range(i))
            U[i, j] = A[i, j]-sm
        for j in range(i, c):
            if i==j:
                L[i, i] = 1
                continue
            sm = sum(L[j, k]*U[k, i] for k in range(i))
            L[j, i] = (A[j, i]-sm)/U[i, i]
    
    return L, U

def substitute(A, b, backward=False):
    if backward: A, b = A[::-1, ::-1], b[::-1]
    x = []
    for eq, val in zip(A, b):
        sm = 0
        for i, coeff in enumerate(eq):
            if i==len(x):
                x.append((val-sm)/coeff)
                break
            sm += coeff*x[i]
    
    return x[::-1] if backward else x

def solve(mat):
    A, b = mat[:, :-1], mat[:, -1]
    L, U = decompose(A)
    
    y = substitute(L, b)
    x = substitute(U, y, backward=True)
    
    return x


if __name__=='__main__':
    from inputlib import input_mat
    M = np.asarray(input_mat())
    
    print(*decompose(M[:, :-1]), sep='\n')
    print(solve(M))