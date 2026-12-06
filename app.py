import streamlit as st
import methods
from unittest.mock import patch
from contextlib import redirect_stdout
from io import StringIO
import ast

st.title('Numerical Methods')
method = st.selectbox('Choose a method', ['Secant', 'Modified Secant', 'Bisection', 'Linear Regression', 'Jacobi', 'Gauss-Seidel'])

# Only allow arithmetic expressions in x, since methods.py uses eval.
def check_function(fun):
    tree = ast.parse(fun.replace('^', '**'), mode='eval')
    allowed = (ast.Expression, ast.BinOp, ast.UnaryOp, ast.Add, ast.Sub,
               ast.Mult, ast.Div, ast.Pow, ast.UAdd, ast.USub,
               ast.Name, ast.Load, ast.Constant)
    for node in ast.walk(tree):
        if not isinstance(node, allowed):
            raise ValueError('Enter an arithmetic expression in x only.')
        if isinstance(node, ast.Name) and node.id != 'x':
            raise ValueError('Use x as the variable.')
        if isinstance(node, ast.Constant) and type(node.value) not in (int, float):
            raise ValueError('Use numeric constants only.')

if method in ['Secant', 'Modified Secant', 'Bisection']:
    fun = st.text_input('f(x)', 'x^2 - 2')
    if method == 'Bisection':
        xl = st.number_input('XL', value=1.0)
        xu = st.number_input('XU', value=2.0)
    else:
        x0 = st.number_input('X0', value=1.0)
        if method == 'Secant':
            x1 = st.number_input('X1', value=2.0)
        else:
            delta = st.number_input('Delta', value=0.01, format='%.6f')
    num = st.number_input('Number of iterations', min_value=1, value=5, step=1)
    if st.button('Run'):
        try:
            check_function(fun)
            if method == 'Secant':
                result = methods.secant_method(fun, x0, x1, num)
            elif method == 'Modified Secant':
                result = methods.modified_secant(fun, x0, delta, num)
            else:
                result = methods.bisection(xl, xu, fun, num)
            st.text(result.replace('\t', '\n'))
        except Exception as e:
            st.error(str(e))

elif method == 'Linear Regression':
    x_text = st.text_input('X values (separated by spaces)', '1 2 3')
    y_text = st.text_input('Y values (separated by spaces)', '2 4 6')
    if st.button('Run'):
        try:
            x = list(map(float, x_text.split()))
            y = list(map(float, y_text.split()))
            if len(x) != len(y) or len(x) < 2:
                raise ValueError('Enter at least two X and Y values of equal length.')
            st.write('y =', methods.linear_regression(x, y))
        except Exception as e:
            st.error(str(e))

else:
    n = st.number_input('Number of variables', min_value=1, value=2, step=1)
    rows = []
    for i in range(n):
        row = st.text_input(f'Coefficients of equation {i+1} (spaces)', key=f'row{i}')
        b = st.number_input(f'Right side of equation {i+1}', key=f'b{i}')
        rows.append((row, b))
    initial = st.text_input('Initial values (spaces)', ' '.join(['0'] * n))
    tol = st.number_input('Tolerance', min_value=0.0, value=0.0001, format='%.8f')
    limit = st.number_input('Maximum iterations', min_value=1, value=20, step=1)
    if st.button('Run'):
        try:
            answers = []
            for row, b in rows:
                if len(list(map(float, row.split()))) != n:
                    raise ValueError('Each equation must have n coefficients.')
                answers.extend([row, str(b)])
            if len(list(map(float, initial.split()))) != n:
                raise ValueError('Enter n initial values.')
            answers.extend([initial, str(tol), str(limit), method])
            output = StringIO()
            # Supply GUI values to the original input() calls and capture print().
            with patch.object(methods, 'input', side_effect=answers, create=True):
                with redirect_stdout(output):
                    methods.solve(n)
            st.text(output.getvalue())
        except Exception as e:
            st.error(str(e))
