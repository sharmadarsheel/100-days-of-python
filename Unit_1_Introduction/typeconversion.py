#type conversion (type casting) - converting one data type to another data type
# types of type conversion - implicit type conversion , explicit type conversion

# 1. Implicit type conversion (automatic) -
# Python automatically converts a smaller/simpler type to a larger/more general type
# (like int -> float -> complex) so no data is lost.
print(5 + 2.0)   # int + float -> float (7.0)
print(5 + 2j)    # int + complex -> complex (5+2j)
print(2.0 + 3j)  # float + complex -> complex (2+3j)
print(True + 5)  # bool + int -> int (1 + 5 = 6, because True == 1 and False == 0)

# Note: Python does NOT implicitly convert between int and str!
# print(5 + "2") -> TypeError: unsupported operand type(s) for +: 'int' and 'str'


# 2. Explicit type conversion (manual / type casting) -
# Programmer manually converts one type to another using built-in functions:
# int(), float(), str(), bool(), complex(), list(), tuple(), set()
print(int(5.9))      # float to int -> 5 (cuts off decimal, does NOT round!)
print(float(5))      # int to float -> 5.0
print(str(100))      # int to str -> "100"
print(complex(3, 4)) # -> (3+4j)

# bool() conversion (Falsy values become False; everything else is True):
# Falsy values: 0, 0.0, "", [], (), {}, set(), None, False
print(bool(0), bool(""), bool(10), bool("hi"))  # False False True True

# Container conversions:
print(list("abc"))       # ['a', 'b', 'c']
print(tuple([1, 2, 3]))  # (1, 2, 3)
print(set([1, 1, 2, 3])) # {1, 2, 3}

# Character <-> ASCII/Unicode integer:
print(ord('A'))  # 65
print(chr(65))   # 'A'

# Common error to remember for exams:
# int("abc") -> ValueError (non-numeric string cannot be converted to int)
# int("5.5") -> ValueError (use int(float("5.5")) -> 5)

num1 = input("Enter a number: ")
num2 = input("Enter another number: ")
# Note: input() returns strings, so num1 + num2 does STRING CONCATENATION (e.g., "5" + "3" = "53"), NOT math addition!
concat_result = num1 + num2
print("Without casting (string concatenation):", concat_result)
result = int(num1) + int(num2)
print("With int() casting (math addition):", result)


