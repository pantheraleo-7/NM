from sympy import sympify

def first_derivative(f, x, h, method='central'):
    f = sympify(f)
    var, = f.free_symbols

    if method=='central':
        return (f.subs(var, x+h)-f.subs(var, x-h))/(2*h)
    elif method=='forward':
        return (f.subs(var, x+h)-f.subs(var, x))/h
    elif method=='backward':
        return (f.subs(var, x)-f.subs(var, x-h))/h
    else:
        raise ValueError("method must be 'backward', 'central' or 'forward'")

def second_derivative(f, x, h, method='central'):
    f = sympify(f)
    var, = f.free_symbols

    if method=='central':
        return (f.subs(var, x+h)-2*f.subs(var, x)+f.subs(var, x-h))/h**2
    elif method=='forward':
        return (f.subs(var, x+2*h)-2*f.subs(var, x+h)+f.subs(var, x))/h**2
    elif method=='backward':
        return (f.subs(var, x)-2*f.subs(var, x-h)+f.subs(var, x-2*h))/h**2
    else:
        raise ValueError("method must be 'backward', 'central' or 'forward'")


if __name__=='__main__':
    f = input('Enter the function: ')
    x = float(input('Enter the value to find the derivative at: '))
    h = float(input('Enter the step size: '))
    method = method if (method:=input('Enter the method: ')) else 'central'

    print(first_derivative(x, h, f, method))
    print(second_derivative(x, h, f, method))