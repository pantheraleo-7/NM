from sympy import sympify

def simpsons13(f, a, b, n):
    f = sympify(f)
    syms = f.free_symbols
    var, = syms if syms else {'x'}
    h = (b-a)/n
    
    sm = f.subs(var, a)+f.subs(var, b)
    sm += sum(2*(2**(i%2))*f.subs(var, a+(i*h)) for i in range(1, n))
    
    return (h/3)*sm

def simpsons38(f, a, b, n):
    f = sympify(f)
    syms = f.free_symbols
    var, = syms if syms else {'x'}
    h = (b-a)/n
    
    sm = f.subs(var, a)+f.subs(var, b)
    sm += sum((2+((i**2)%3))*f.subs(var, a+(i*h)) for i in range(1, n))
    
    return (3*h/8)*sm


if __name__=='__main__':
    f = input('Enter the function: ')
    a = float(input('Enter the lower limit: '))
    b = float(input('Enter the upper limit: '))
    n = int(input('Enter the number of strips: '))
    
    print(simpsons13(f, a, b, n))
    print(simpsons38(f, a, b, n))