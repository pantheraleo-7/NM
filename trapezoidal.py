from sympy import sympify

def trapezoid(f, a, b, n):
    f = sympify(f)
    syms = f.free_symbols
    var, = syms if syms else {'x'}
    h = (b-a)/n
    
    sm = f.subs(var, a)+f.subs(var, b)
    sm += 2*sum(f.subs(var, a+(i*h)) for i in range(1, n))
    
    return (h/2)*sm


if __name__=='__main__':
    f = input('Enter the function: ')
    a = float(input('Enter the lower limit: '))
    b = float(input('Enter the upper limit: '))
    n = int(input('Enter the number of strips: '))
    
    print(trapezoid(f, a, b, n))