from sympy import sympify
from scipy.special import roots_legendre

def gaussian(f, a, b, n):
    f = sympify(f)
    syms = f.free_symbols
    var, = syms if syms else {'s'}
    s = f'({b-a}*x+{b+a})/2'
    f = f.subs(var, s)*(b-a)/2
    
    return sum(c*f.subs('x', x) for x, c in zip(*roots_legendre(n)))


if __name__=='__main__':
    f = input('Enter the function: ')
    a = float(input('Enter the lower limit: '))
    b = float(input('Enter the upper limit: '))
    n = int(input('Enter the number of strips: '))
    
    print(gaussian(f, a, b, n))