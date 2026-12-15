name = "don"
age = 19


print("****** Let's Start the guessing game ******")

# Note: input() already returns a string, so str(...) around input() is optional
nameinp = input("Enter a name: ")
ageinp = int(input("Enter the age: "))

if name == nameinp and age == ageinp:
    print("Congrats, you guessed it right")
else:
    print("WRONG")


# =====================================================================
# EXTRA NOTES: All Conditional Statements in Python (Unit 2)
# =====================================================================

# 1. Simple 'if' statement (runs ONLY when condition is True)
num = 10
if num > 0:
    print("\n1. Simple if:", num, "is positive")


# 2. 'if - else' statement (two choices: True block OR False block)
n = 7
if n % 2 == 0:
    print("2. if-else:", n, "is Even")
else:
    print("2. if-else:", n, "is Odd")


# 3. 'if - elif - else' ladder (multiple conditions; checks top-to-bottom, stops at first True)
# Example: Student Grading System (classic exam question!)
marks = 82
if marks >= 90:
    print("3. if-elif-else: Grade A+")
elif marks >= 75:
    print("3. if-elif-else: Grade A")
elif marks >= 60:
    print("3. if-elif-else: Grade B")
elif marks >= 40:
    print("3. if-elif-else: Grade C")
else:
    print("3. if-elif-else: Fail")


# 4. Nested 'if' (an 'if' inside another 'if')
# Example: Find largest of 3 numbers (or check login step-by-step)
a, b, c = 15, 42, 27
if a >= b:
    if a >= c:
        print("4. Nested if: Largest is", a)
    else:
        print("4. Nested if: Largest is", c)
else:
    if b >= c:
        print("4. Nested if: Largest is", b)
    else:
        print("4. Nested if: Largest is", c)


# 5. Short-hand / Ternary if-else (one-line decision)
# Syntax: <value_if_true> if <condition> else <value_if_false>
status = "Eligible to vote" if age >= 18 else "Not eligible"
print("5. Ternary:", status)


# 6. Truthy / Falsy in 'if' conditions
# Python treats 0, "", [], {}, (), None, False as False; everything else is True.
user_text = "hello"
if user_text:
    print("6. Truthy check: user_text is not empty!")


# 7. match-case statement (Python 3.10+ alternative to switch-case)
day = 2
match day:
    case 1:
        print("7. match-case: Monday")
    case 2:
        print("7. match-case: Tuesday")
    case _:
        print("7. match-case: Other day")  # '_' is the default case (like 'else')

# Common Exam Mistakes to Avoid:
# - Forgetting the colon ':' at the end of if / elif / else.
# - Using '=' (assignment) instead of '==' (comparison) inside a condition.
# - Writing 'else if' instead of 'elif'.
