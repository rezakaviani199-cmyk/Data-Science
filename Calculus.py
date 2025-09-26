import sympy as sp
x = sp.Symbol('x')
f = x3 + 2*x2
print("f'(x) =", sp.diff(f, x))
