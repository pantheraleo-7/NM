from math import factorial

def fnewton(x, X, Y):
    h = X[1]-X[0]
    u = (x-X[0])/h
    y = Y[0]
    perm = 1
    
    for i in range(len(X)-1):
        dy = [Y[j+1]-Y[j] for j in range(len(Y)-1)]
        perm *= (u-i)
        y += (perm*dy[0])/factorial(i+1)
        Y = dy
    
    return y

def bnewton(x, X, Y):
    h = X[1]-X[0]
    u = (x-X[-1])/h
    y = Y[-1]
    perm = 1
    
    for i in range(len(X)-1):
        dy = [Y[j+1]-Y[j] for j in range(len(Y)-1)]
        perm *= (u+i)
        y += (perm*dy[-1])/factorial(i+1)
        Y = dy
    
    return y

def dnewton(x, X, Y):
    y = Y[0]
    perm = 1
    
    for i in range(len(X)-1):
        dy = [(Y[j+1]-Y[j])/(X[j+1+i]-X[j]) for j in range(len(Y)-1)]
        perm *= (x-X[i])
        y += (perm*dy[0])
        Y = dy
    
    return y


if __name__=='__main__':
    from inputlib import input_data
    print('Independent Variables:')
    xi = input_data()
    print('Dependent Variables:')
    yi = input_data(len(xi))
    x = float(input('Enter the value to interpolate: '))
    
    print(fnewton(x, xi, yi))
    print(bnewton(x, xi, yi))
    print(dnewton(x, xi, yi))