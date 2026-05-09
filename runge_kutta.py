from sympy import sympify, symbols

def rk2(de, xn, x, y, h, vars_='x y'):
    X, Y = symbols(vars_)
    de = sympify(de)
    n = round((xn-x)/h)
    
    print(f' itr |     {X}      |     {Y}')
    for i in range(1, n+1):
        k1 = h*de.subs({X: x, Y: y})
        x += h
        k2 = h*de.subs({X: x, Y: y+k1})
        y += (k1+k2)/2
        print(f'{i:^5}| {x:.8f} | {y:.8f}')
    
    return y

def rk4(de, xn, x, y, h, vars_='x y'):
    X, Y = symbols(vars_)
    de = sympify(de)
    n = round((xn-x)/h)
    
    print(f' itr |     {X}      |     {Y}')
    for i in range(1, n+1):
        k1 = h*de.subs({X: x, Y: y})
        x += h/2
        k2 = h*de.subs({X: x, Y: y+(k1/2)})
        k3 = h*de.subs({X: x, Y: y+(k2/2)})
        x += h/2
        k4 = h*de.subs({X: x, Y: y+k3})
        y += (k1+(2*k2)+(2*k3)+k4)/6
        print(f'{i:^5}| {x:.8f} | {y:.8f}')
    
    return y


if __name__=='__main__':
    df = input('Enter the differential: ')
    x0 = float(input('Enter the initial value of the independent variable: '))
    y0 = float(input('Enter the initial value of the dependent variable: '))
    x = float(input('Enter the value to extrapolate: '))
    h = float(input('Enter the step size: '))
    vars_ = vars_ if (vars_:=input('Enter the symbols: ')) else 'x y'
    
    print(rk2(df, x, x0, y0, h, vars_=vars_))
    print(rk4(df, x, x0, y0, h, vars_=vars_))