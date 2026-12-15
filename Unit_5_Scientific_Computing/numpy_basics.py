# ==========================================================
# UNIT 5: NumPy (Numerical Python)
# ==========================================================
# NumPy is used for fast mathematical and array/matrix operations.
# Core object: ndarray (N-dimensional array) - much faster & uses less memory than Python lists.
import numpy as np

# 1. Creating Arrays
arr1d = np.array([10, 20, 30, 40])
arr2d = np.array([[1, 2, 3], [4, 5, 6]])
print("1D Array:", arr1d)
print("2D Array:\n", arr2d)

# Useful array generators:
print("Zeros (2x3):\n", np.zeros((2, 3)))
print("Ones (2x2):\n", np.ones((2, 2)))
print("Arange 0 to 10 step 2:", np.arange(0, 10, 2))
print("Linspace (5 values from 0 to 1):", np.linspace(0, 1, 5))

# 2. Array Attributes
print("\nShape:", arr2d.shape, "| Dimensions:", arr2d.ndim, "| Size:", arr2d.size, "| Dtype:", arr2d.dtype)

# 3. Vectorized Operations & Broadcasting (no loop needed!)
print("arr1d + 5:", arr1d + 5)
print("arr1d * 2:", arr1d * 2)

# 4. Useful Statistics & Reshaping
print("Sum:", arr1d.sum(), "| Mean:", arr1d.mean(), "| Max:", arr1d.max(), "| Std:", arr1d.std())
reshaped = np.arange(1, 7).reshape(2, 3)
print("Reshaped 2x3:\n", reshaped)

# 5. Matrix Multiplication
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
print("Matrix dot product (A @ B):\n", A @ B)
