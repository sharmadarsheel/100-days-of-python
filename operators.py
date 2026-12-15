# ==========================================================
# UNIT 1: Operators in Python
# ==========================================================
# Operators are special symbols that perform operations on values/variables (operands).

a = 10
b = 3

# 1. ARITHMETIC OPERATORS (Math)
print("--- 1. Arithmetic Operators ---")
print("a + b =", a + b)    # Addition -> 13
print("a - b =", a - b)    # Subtraction -> 7
print("a * b =", a * b)    # Multiplication -> 30
print("a / b =", a / b)    # Division (ALWAYS returns float) -> 3.3333...
print("a // b =", a // b)  # Floor Division (cuts off decimal, returns whole number) -> 3
print("a % b =", a % b)    # Modulus (remainder after division) -> 1
print("a ** b =", a ** b)  # Exponentiation (power: 10^3) -> 1000


# 2. COMPARISON (RELATIONAL) OPERATORS (Always return True or False)
print("\n--- 2. Comparison Operators ---")
print("a == b:", a == b)   # Equal to -> False
print("a != b:", a != b)   # Not equal to -> True
print("a > b:", a > b)     # Greater than -> True
print("a < b:", a < b)     # Less than -> False
print("a >= 10:", a >= 10) # Greater than or equal -> True
print("a <= 10:", a <= 10) # Less than or equal -> True


# 3. LOGICAL OPERATORS (Combine conditions -> return True or False)
print("\n--- 3. Logical Operators ---")
x = True
y = False
print("x and y:", x and y) # True only if BOTH are True -> False
print("x or y:", x or y)   # True if AT LEAST ONE is True -> True
print("not x:", not x)     # Flips True <-> False -> False


# 4. ASSIGNMENT OPERATORS (Assign & update values)
print("\n--- 4. Assignment Operators ---")
c = 5       # Assign 5 to c
c += 3      # Same as c = c + 3  -> 8
c -= 2      # Same as c = c - 2  -> 6
c *= 4      # Same as c = c * 4  -> 24
c /= 6      # Same as c = c / 6  -> 4.0
c //= 2     # Same as c = c // 2 -> 2.0
c **= 3     # Same as c = c ** 3 -> 8.0
c %= 5      # Same as c = c % 5  -> 3.0
print("Final c:", c)


# 5. BITWISE OPERATORS (Work bit-by-bit on binary numbers)
# Example: 5 in binary = 0101, 3 in binary = 0011
print("\n--- 5. Bitwise Operators ---")
print("5 & 3 (AND):", 5 & 3)     # 0001 -> 1 (1 only if both bits are 1)
print("5 | 3 (OR):", 5 | 3)      # 0111 -> 7 (1 if either bit is 1)
print("5 ^ 3 (XOR):", 5 ^ 3)     # 0110 -> 6 (1 if bits are different)
print("~5 (NOT):", ~5)           # -(5 + 1) -> -6 (inverts bits)
print("5 << 1 (Left shift):", 5 << 1)   # 1010 -> 10 (multiplies by 2)
print("5 >> 1 (Right shift):", 5 >> 1)  # 0010 -> 2 (divides by 2)


# 6. MEMBERSHIP OPERATORS (in, not in) - check if item exists in a sequence
print("\n--- 6. Membership Operators ---")
fruits = ["apple", "banana", "mango"]
print("'apple' in fruits:", "apple" in fruits)         # True
print("'grape' not in fruits:", "grape" not in fruits) # True
print("'Py' in 'Python':", "Py" in "Python")           # True


# 7. IDENTITY OPERATORS (is, is not) - check if two variables point to the SAME memory object
print("\n--- 7. Identity Operators ---")
list1 = [1, 2, 3]
list2 = [1, 2, 3]
list3 = list1
print("list1 == list2:", list1 == list2) # True (values are equal)
print("list1 is list2:", list1 is list2) # False (two different objects in memory!)
print("list1 is list3:", list1 is list3) # True (both point to the exact same object)


# 8. OPERATOR PRECEDENCE (Order in which operators run - Highest to Lowest)
# 1. ()          Parentheses
# 2. **          Exponentiation (right-to-left: 2**3**2 = 2**9 = 512)
# 3. +x, -x, ~x  Unary plus/minus/bitwise NOT
# 4. *, /, //, % Multiplication & Division (left-to-right)
# 5. +, -        Addition & Subtraction (left-to-right)
# 6. <<, >>      Bitwise shifts
# 7. &, ^, |     Bitwise AND, XOR, OR
# 8. ==, !=, >, <, >=, <=, is, in  Comparisons/Membership/Identity
# 9. not         Logical NOT
# 10. and        Logical AND
# 11. or         Logical OR
print("\n--- 8. Precedence Example ---")
print("2 + 3 * 4 =", 2 + 3 * 4)       # 14 (multiplication happens before addition)
print("(2 + 3) * 4 =", (2 + 3) * 4)   # 20 (parentheses happen first)
print("2 ** 3 ** 2 =", 2 ** 3 ** 2)   # 512 (right-to-left for **)
