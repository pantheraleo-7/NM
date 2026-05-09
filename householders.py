import numpy as np

def householder(A):
    A = np.asarray(A)
    for i in range(len(A)-2):
        v = A[:, i].copy()
        v[:i+1] = 0
        v[i+1] += np.linalg.norm(v)*(-1 if v[i+1]<0 else 1)
        B = np.eye(len(A)) - 2/np.dot(v, v)*(v*np.transpose([v]))
        A = B@A@B
    
    return A.round(14)


if __name__=='__main__':
    from inputlib import input_mat
    M = input_mat()
    
    print(householder(M))