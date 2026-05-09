from sympy import symbols, sympify, diff, integrate, roots, solve, Poly, cos, sin, E

def comp_func(roots_dict, C, X):
    Yc = 0
    conj_set = set()
    for root, mul in roots_dict.items():
        real, imag = root.as_real_imag()
        exp = E**(real*X)

        if imag==0:
            for i in range(mul):
                Yc += exp*next(C)*X**i
        elif (real, -imag) not in conj_set:
            for i in range(mul):
                Yc += exp*(next(C)*cos(imag*X)+next(C)*sin(abs(imag)*X))*X**i
            conj_set.add((real, imag))

    return Yc

def part_soln(rhs, Yc, Cs, X):
    eqns = [Yc]
    for _ in range(len(Cs)-1):
        eqns.append(diff(eqns[-1], X))
    eqns[-1] -= rhs

    soln = solve(eqns, Cs, simplify=True)
    terms = [Yc.coeff(Ci) for Ci in Cs]
    
    Yp = 0
    for du, yi in zip(soln.values(), terms):
        uy = integrate(du, X)*yi
        if not Yc.has(uy, -uy):
            Yp += uy
    
    return Yp

def general_soln(lhs, rhs, *conds, vars_='x y'):
    poly = Poly(lhs, symbols('D'))
    roots_dict = roots(poly)
    X, Y = symbols(vars_)
    Cs = symbols(f'c1:{poly.degree()+1}')
    Yc = comp_func(roots_dict, iter(Cs), X)
    Yp = part_soln(rhs, Yc, Cs, X) if (rhs:=sympify(rhs))!=0 else 0
    y = Yc+Yp

    if conds:
        Yns = [y]
        eqs = []
        for i, xn, yn in conds:
            while i>=len(Yns):
                Yns.append(diff(Yns[-1], X))
            eqs.append(Yns[i].subs(X, xn) - yn)

        Cs_dict = solve(eqs, Cs)

        return y.subs(Cs_dict)

    return y


if __name__=='__main__':
    # IVPs
    print(general_soln('D^2*y + D*y - 2*y', 0, (0, 0, 3), (1, 0, 0)))
    print(general_soln('D^2*y - 6*D*y + 9*y', 0, (0, 0, 2), (1, 0, 1)))
    print(general_soln('D^2*y - 10*D*y + 28*y', 0, (0, 0, 1), (1, 0, 0)))
    print(general_soln('3*D^3*y + 5*D^2*y - 5*D*y + 7*y', 0, (0, 1, 0), (1, 1, 0), (2, 1, 3)).evalf())
    print(general_soln('D^2*y - 4*D*y - 12*y', 0, (0, 0, 18/7), (1, 0, -1/7)))
    # BVPs
    from sympy import pi
    print(general_soln('D^2*y + 4*y', 0, (0, 0, -2), (0, pi/4, 10)))
    print(general_soln('D^2*y + 4*y', 0, (0, 0, 0), (0, 2*pi, 0)))
    print(general_soln('D^2*y + 9*y', 0, (1, 0, 5), (0, pi/2, -5/3)))
    print(general_soln('D^2*y + 3*y', 0, (0, 0, 0), (0, 2*pi, 0)))
