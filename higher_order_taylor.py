from sympy import sympify, symbols, diff, Function, Derivative
from math import factorial

def taylor(de, xn, x, y, h, order, vars_='x y'):
    X, Y = symbols(vars_)
    YX = Function(Y)(X)
    de = sympify(de).subs(Y, YX)
    n = round((xn-x)/h)
    
    YnXs = [de]
    for _ in range(order-1):
        YnXs.append(diff(YnXs[-1], X))
    
    print(f' itr |     {X}      |     {Y}')
    for i in range(1, n+1):
        Yn_vals = {YX: y}
        for j in range(order):
            Yn_vals[Derivative(YX, (X, j+1))] = YnXs[j].subs(Yn_vals).subs(X, x)
        x += h
        y = sum(yn*(h**n)/factorial(n) for n, yn in enumerate(Yn_vals.values()))
        print(f'{i:^5}| {x:.8f} | {y:.8f}')
    
    return y


if __name__=='__main__':
    df = input('Enter the differential: ')
    x0 = float(input('Enter the initial value of the independent variable: '))
    y0 = float(input('Enter the initial value of the dependent variable: '))
    x = float(input('Enter the value to extrapolate: '))
    h = float(input('Enter the step size: '))
    order = int(input('Enter the order of the series: '))
    vars_ = vars_ if (vars_:=input('Enter the symbols: ')) else 'x y'
    
    print(taylor(df, x, x0, y0, h, order, vars_=vars_))