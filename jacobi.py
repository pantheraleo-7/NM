def jacobi(mat, initial_vec=None, iterations=3):
    eqs = []
    for i, row in enumerate(mat):
        var = -row.pop(i)
        row[-1] *= -1
        eqs.append([elem/var for elem in row])
    
    x = [0]*len(eqs) if initial_vec is None else initial_vec
    for k in range(1, iterations+1):
        xi = []
        for i, eq in enumerate(eqs):
            rest = x+[1]
            rest.pop(i)
            xi.append(sum(coeff*var for coeff, var in zip(eq, rest)))
        x = xi
        print(f'itr {k} | {x=}')
    
    return x


if __name__=='__main__':
    from inputlib import input_mat, input_data
    M = input_mat()
    ivec = ivec if (ivec:=input_data()) else None
    itr = int(itr) if (itr:=input('Enter the number of iterations: ')) else 3
    
    print(jacobi(M, ivec, itr))