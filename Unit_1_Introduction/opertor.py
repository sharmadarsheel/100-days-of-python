# Operators are special symbols used to perform operations on OPERANDS (values/variables),
# e.g., in (a + b), '+' is the operator and 'a', 'b' are the operands.

# Types of Operators in Python:
# 1. Arithmetic       (+  -  *  /  //  %  **)
# 2. Comparison       (==  !=  >  <  >=  <=)
# 3. Logical          (and  or  not)
# 4. Bitwise          (&  |  ^  ~  <<  >>)
# 5. Assignment       (=  +=  -=  *=  /=  //=  %=  **=)
# 6. Identity         (is  is not)
# 7. Membership       (in  not in)

a, b = 10, 3

# 1. Arithmetic
print("Arithmetic:", a + b, a - b, a * b, a / b, a // b, a % b, a ** b)
# Exam tip: '/' ALWAYS gives float (10/2 = 5.0), '//' gives floor/integer division (10//3 = 3)

# 2. Comparison (always returns True or False)
print("Comparison:", a == b, a != b, a > b, a < b, a >= 10, a <= 3)

# 3. Logical (combines conditions)
print("Logical:", (a > 5 and b < 5), (a < 5 or b < 5), not (a > 5))

# 4. Bitwise (works on binary bits: 5 = 0101, 3 = 0011)
print("Bitwise:", 5 & 3, 5 | 3, 5 ^ 3, ~5, 5 << 1, 5 >> 1)

# 5. Assignment (shortcut to update a variable)
x = 5
x += 2  # same as x = x + 2 -> 7
x *= 3  # same as x = x * 3 -> 21
print("Assignment x:", x)

# 6. Identity (checks if two variables point to the SAME memory location)
l1 = [1, 2]
l2 = [1, 2]
l3 = l1
print("Identity:", l1 is l2, l1 is l3, l1 == l2)
# Exam tip: '==' compares VALUES (True), 'is' compares MEMORY OBJECT (False for l1 and l2)

# 7. Membership (checks if a value exists inside a sequence like str, list, tuple, set, dict)
print("Membership:", 'p' in 'python', 'z' not in 'python')

# Bonus: Ternary (Conditional) Operator -> one-line if-else
age = 19
result = "Adult" if age >= 18 else "Minor"
print("Ternary:", result)
