from sympy import sympify

def regula_falsi(f, a, b, iterations=3):
    f = sympify(f)
    var, = f.free_symbols
    fa = f.subs(var, a)
    fb = f.subs(var, b)
    
    if fa*fb>=0:
        raise ValueError(f'the root does not lie in the open interval ({a}, {b})')
    
    print(f' itr |     a      |     b      |     {var}')
    for i in range(1, iterations+1):
        x = (a*fb-b*fa)/(fb-fa)
        fx = f.subs(var, x)
        
        print(f'{i:^5}| {a:.8f} | {b:.8f} | {x:.8f}')
        
        if fx==0:
            print('Root found: further iterations not possible')
            break
        elif fx*fa>0:
            a, fa = x, fx
        else:
            b, fb = x, fx
    
    return x


if __name__=='__main__':
    f = input('Enter the function: ')
    a = float(input('Enter the lower limit: '))
    b = float(input('Enter the upper limit: '))
    itr =  int(itr) if (itr:=input('Enter the number of iterations: ')) else 3
    
    print(regula_falsi(f, a, b, itr))