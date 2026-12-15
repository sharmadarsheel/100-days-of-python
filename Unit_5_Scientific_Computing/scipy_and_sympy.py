# ==========================================================
# UNIT 5: SciPy & SymPy
# ==========================================================

# 1. SciPy (Scientific Python) - built on top of NumPy
# Used for advanced math: integration, optimization, linear algebra, statistics, signal processing.
from scipy import integrate, linalg
import numpy as np

# Definite integral of f(x) = x^2 from 0 to 3 (exact answer = 3^3 / 3 = 9.0)
area, error = integrate.quad(lambda x: x ** 2, 0, 3)
print("SciPy integral of x^2 from 0 to 3:", area)

# Solving linear equations: 2x + y = 5, x + 3y = 10
A = np.array([[2, 1], [1, 3]])
b = np.array([5, 10])
solution = linalg.solve(A, b)
print("SciPy linear equation solution [x, y]:", solution)


# 2. SymPy (Symbolic Python) - Computer Algebra System (CAS)
# Works with EXACT math symbols (x, y) instead of decimal approximations!
import sympy as sp

x = sp.Symbol("x")
expr = x ** 3 + 2 * x ** 2 - 5 * x + 1

print("\nSymPy Expression:", expr)
print("Derivative d/dx:", sp.diff(expr, x))
print("Indefinite Integral:", sp.integrate(expr, x))

# Solving algebraic equation x^2 - 5x + 6 = 0
eq = x ** 2 - 5 * x + 6
print("Roots of x^2 - 5x + 6 = 0:", sp.solve(eq, x))
print("Factorized:", sp.factor(eq))
