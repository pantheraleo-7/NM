from sympy import sympify, symbols

def euler(de, xn, x, y, h, vars_='x y'):
    X, Y = symbols(vars_)
    de = sympify(de)
    n = round((xn-x)/h)
    
    print(f' itr |     {X}      |     {Y}')
    for i in range(1, n+1):
        y += h*de.subs({X: x, Y: y})
        x += h
        print(f'{i:^5}| {x:.8f} | {y:.8f}')
    
    return y

def modified_euler(de, xn, x, y, h, inner_itrs=2, vars_='x y'):
    X, Y = symbols(vars_)
    de = sympify(de)
    n = round((xn-x)/h)
    
    print(f'  i  |     {X}      | j |     {Y}')
    for i in range(1, n+1):
        yij = y + h*(de_xy:=de.subs({X: x, Y: y}))
        x += h
        
        print(f'{i:^5}| {x:.8f} | 0 | {yij:.8f}')
        for j in range(1, inner_itrs+1):
            yij = y + (h/2*(de_xy + de.subs({X: x, Y: yij})))
            print(' '*18 + f'|{j:^3}| {yij:.8f}')
        y = yij
    
    return y


if __name__=='__main__':
    df = input('Enter the differential: ')
    x0 = float(input('Enter the initial value of the independent variable: '))
    y0 = float(input('Enter the initial value of the dependent variable: '))
    x = float(input('Enter the value to extrapolate: '))
    h = float(input('Enter the step size: '))
    itr = int(itr) if (itr:=input('Enter the number of inner iterations: ')) else 2
    vars_ = vars_ if (vars_:=input('Enter the symbols: ')) else 'x y'
    
    print(euler(df, x, x0, y0, h, vars_=vars_))
    print(modified_euler(df, x, x0, y0, h, itr, vars_=vars_))