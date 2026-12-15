# Indentation - the blank spaces at the start of a line in Python.
# Why it matters:
# - Languages like C, C++, and Java use curly braces { } to group blocks of code.
# - Python uses INDENTATION (usually 4 spaces) instead of { }.
# - Every statement inside the same block MUST have the exact same indentation.
# - Missing or uneven indentation causes an IndentationError!

# Example 1: Correct indentation (4 spaces)
age = 20
if age >= 18:
    print("You can vote")      # inside the 'if' block (4 spaces)
    print("Welcome!")          # still inside the 'if' block (4 spaces)
print("Outside the if block")  # no leading spaces -> runs no matter what


# Example 2: Nested indentation (block inside another block -> 4 spaces, then 8 spaces)
marks = 85
if marks >= 50:
    print("Passed")            # 4 spaces (outer if)
    if marks >= 80:
        print("Distinction!")  # 8 spaces (inner if)


# Example 3: Rules to remember for exams
# 1. Standard rule (PEP 8): Use 4 spaces per indentation level.
# 2. Do NOT mix tabs and spaces in the same file (causes TabError).
# 3. After a colon (:), the next line MUST be indented (if, elif, else, for, while, def, class).
# 4. If you want an empty block for now, write 'pass' so Python doesn't give an IndentationError:
if age < 0:
    pass  # placeholder (does nothing)
