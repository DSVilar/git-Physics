from sympy import *

p = symbols('p')
x = symbols('x')

print(
    integrate(exp(I*x*p**2), (x, -oo, +oo)).simplify()
)