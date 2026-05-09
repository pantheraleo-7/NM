from math import prod

def lagrange(x, X, Y):
    y = 0
    for i in range(len(X)):
        num = prod(x-X[j] for j in range(len(X)) if j!=i)
        denom = prod(X[i]-X[j] for j in range(len(X)) if j!=i)
        y += Y[i]*num/denom
    
    return y


if __name__=='__main__':
    from inputlib import input_data
    print('Independent Variables:')
    xi = input_data()
    print('Dependent Variables:')
    yi = input_data(len(xi))
    x = float(input('Enter the value to interpolate: '))
    
    print(lagrange(x, xi, yi))