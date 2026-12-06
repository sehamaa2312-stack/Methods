def modified_secant(fun,x0,delta,num_iteration):

    best_root = None
    best_error = float("inf")
    fun = fun.replace("^", "**")
    f = lambda x: eval(fun)

    for i in range(num_iteration):

        y0 = f(x0)
        y1 = f(x0 + delta * x0)

        if y1 == y0:
            print("Division by zero!")
            break

        x1 = x0 - ((delta * x0 * y0) / (y1 - y0))
        error = abs(x1 - x0)

        if error < best_error:
            best_error = error
            best_root = x1

        if error < 0.0001:
            break

        x0 = x1

    end=f"Iteration:{i+1}\t Root:{x1}\t Error:{error}\t Best Root:{best_root}"
    return end

def secant_method(fun,x0,x1,num_iteration):

    fun = fun.replace("^", "**")
    f = lambda x: eval(fun)

    for i in range(num_iteration):
        x = x0
        y0 = f(x)

        x = x1
        y1 = f(x)

        if y1 == y0:
            print("Error")
            break

        x2 = x1 - ( (y1 * (x1 - x0)) / (y1 - y0) )
        error=abs(x2 - x1)
        x0 = x1
        x1 = x2

    end=f"Iteration:{i+1}\t ROOT:{x2}\t Error:{error}"
    return end 

import statistics as st
def linear_regression(x,y):
    sum_x=sum(x)
    sum_y=sum(y)
    sum_xy=sum(x[i]*y[i] for i in range(len(x)))
    sum_x2=sum(i**2 for i in x)
    n=len(x)
    if n !=len(y):
        return "Error: Arrays must have the same length" 

    else:
        a1=( (n*sum_xy - sum_x*sum_y) / (n*sum_x2 - sum_x**2) )

        mean_x=st.mean(x)
        mean_y=st.mean(y)
        a0=mean_y-(a1*mean_x)

        fx=f"{a0} + {a1} * x"
        return fx



def bisection(xl,xu,fun,num_iteration):
    fun = fun.replace("^", "**")
    f = lambda x: eval(fun)
    x = 0
    xr=0
    fxr=0
    fxl=0
    fxu=0
    current_iteration=0

    con=True
    while con:
        # find f(xl),f(xu),xr,f(xr),current_error
        x=xl
        fxl=f(x)
        x=xu
        fxu=f(x)

        xr=(xl+xu)/2
        x=xr
        fxr=f(x)
        current_iteration+=1

        # assign xr to the appropriate variable
        if fxr<0 and fxu<0 or fxr>0 and fxu>0:
            xu=xr

        else:
            xl=xr


        #con algorithm
        if current_iteration>=num_iteration:
            con=False
            end =f"xl={xl},xu={xu}"
            return end



def solve(n):
    # n = int(input("Number of variables: "))
    A, b = [], []

    for i in range(n):
        row = list(map(float, input(
            f"Coefficients of equation {i+1}: ").split()))
        A.append(row)
        b.append(float(input("Right side: ")))

    x = list(map(float, input(
        "Initial values: ").split()))
    tol = float(input("Tolerance: "))
    limit = int(input("Maximum iterations: "))
    method = input("Method (Jacobi/Gauss-Seidel): ").lower()

    for k in range(limit):
        old = x[:]
        for i in range(n):
            if A[i][i] == 0:
                print("Diagonal coefficient cannot be zero")
                return
            s = sum(A[i][j] * (
                old[j] if method == "jacobi" else x[j])
                for j in range(n) if j != i)
            x[i] = (b[i] - s) / A[i][i]

        error = max(abs(x[i] - old[i]) for i in range(n))
        if error < tol:
            break

    print("\nBest Root:")
    for i in range(n):
        print(f"X{i+1} = {x[i]:.6f}")
    print("Iterations =", k+1)
    print("Max Error =", error)
