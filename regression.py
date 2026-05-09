import numpy as np

def fit(X, Y, deg):
    X, Y = np.asarray(X), np.asarray(Y)
    A, b = [], []
    for i in range(deg+1):
        A.append([np.sum(X**(i+j)) for j in range(deg+1)])
        b.append(np.sum((X**i)*Y))
    
    return np.linalg.solve(A, b)


if __name__=='__main__':
    from inputlib import input_data
    print('Independent Variables:')
    xi = input_data()
    print('Dependent Variables:')
    yi = input_data(len(xi))
    deg = int(input('Enter the degree of the curve: '))
    
    print(fit(xi, yi, deg))