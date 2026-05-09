from trapezoidal import trapezoid

def romberg(f, a, b, levels):
    Ih = [trapezoid(f, a, b, 2**i) for i in range(1, levels+1)]
    for i in range(1, levels):
        Ih = [((4**i)*Ih[j+1]-Ih[j])/(4**i-1) for j in range(len(Ih)-1)]
    
    return Ih[0]


if __name__=='__main__':
    f = input('Enter the function: ')
    a = float(input('Enter the lower limit: '))
    b = float(input('Enter the upper limit: '))
    n = int(input('Enter the number of levels: '))
    
    print(romberg(f, a, b, n))