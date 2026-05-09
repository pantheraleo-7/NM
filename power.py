import numpy as np

def dominant(A, v=None, iterations=4):
    v = np.random.random(len(A)) if v is None else np.asarray(v)
    for i in range(1, iterations+1):
        Av = A@v
        λ = max(Av, key=abs)
        v = Av/λ
        print(f'itr {i} | {λ=:.8f} | {v=!s}')
    
    return λ, v

def smallest(A, v=None, iterations=4):
    λ, v = dominant(np.linalg.inv(A), v, iterations)
    return 1/λ, v

def nearest(α, A, v=None, iterations=4):
    λ, v = smallest(A-α*np.eye(len(A)), v, iterations)
    return λ+α, v


if __name__=='__main__':
    from inputlib import input_mat, input_data
    M = input_mat(square=True)
    val = float(val) if (val:=input('Enter the value nearest to which the eigenvalue is to be found: ')) else 0
    ivec = input_data(len(M))
    itr = int(itr) if (itr:=input('Enter the number of iterations: ')) else 4
    
    print(dominant(M, ivec, itr))
    print(smallest(M, ivec, itr))
    print(nearest(val, M, ivec, itr))