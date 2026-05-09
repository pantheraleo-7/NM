from sympy import sympify, diff

def newton_raphson(f, x, iterations=3):
    f = sympify(f)
    var, = f.free_symbols
    df = diff(f)
    
    print(f' itr |     {var}')
    for i in range(1, iterations+1):
        fx = f.subs(var, x)
        dfx = df.subs(var, x)
        x = x-(fx/dfx)
        
        print(f'{i:^5}| {x:.8f}')
    
    return x


if __name__=='__main__':
    f = input('Enter the function: ')
    x0 = float(input('Enter the initial guess: '))
    itr =  int(itr) if (itr:=input('Enter the number of iterations: ')) else 3
    
    print(newton_raphson(f, x0, itr))