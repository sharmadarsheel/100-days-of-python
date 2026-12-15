# ==========================================================
# UNIT 2: Functions, Arguments, Recursion & Modules
# ==========================================================
# A function is a reusable block of code that runs only when called.
# Syntax: def function_name(parameters):

# 1. TYPES OF FUNCTIONS
# A) Built-in functions: already provided by Python -> print(), len(), input(), type(), max(), sum()
# B) User-defined functions: created by us using 'def'
def greet(name):
    """Returns a greeting message."""
    return f"Hello, {name}!"

print(greet("Darsheel"))


# 2. FUNCTION ARGUMENTS (Very important for exams!)
# A) Positional Arguments (order matters!)
def student_info(name, age):
    print(f"Positional -> Name: {name}, Age: {age}")

student_info("Darsheel", 19)

# B) Keyword Arguments (pass by parameter name -> order doesn't matter)
student_info(age=19, name="Darsheel")

# C) Default Arguments (uses default value if caller doesn't pass one)
def power(base, exp=2):
    return base ** exp

print("Default exp=2 -> power(5):", power(5))       # 25
print("Custom exp=3  -> power(5, 3):", power(5, 3)) # 125

# D) Variable-length Arguments (*args and **kwargs)
def total_sum(*nums):  # *args collects extra positional args into a TUPLE
    return sum(nums)

def show_profile(**details):  # **kwargs collects extra keyword args into a DICT
    print("Profile (**kwargs):", details)

print("*args sum:", total_sum(10, 20, 30, 40))
show_profile(name="Darsheel", branch="CSE", year=1)


# 3. LAMBDA (ANONYMOUS) FUNCTION - one-line function with no name
square = lambda x: x * x
print("Lambda square(6):", square(6))


# 4. RECURSIVE FUNCTIONS (a function that calls ITSELF)
# Must have a BASE CASE (stopping condition), otherwise RecursionError!
def factorial(n):
    if n == 0 or n == 1:  # Base case
        return 1
    return n * factorial(n - 1)  # Recursive call

print("Factorial of 5 (recursion):", factorial(5))  # 120

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print("First 6 Fibonacci numbers:", [fibonacci(i) for i in range(6)])


# 5. MODULES IN PYTHON
# A module is simply a .py file containing functions/variables that we can import.
import math
from random import randint

print("math.sqrt(49):", math.sqrt(49))
print("math.pi:", math.pi)
print("Random number 1-10:", randint(1, 10))
