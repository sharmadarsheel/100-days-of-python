# ==========================================================
# UNIT 4: Exception Handling (Errors, try-except-else-finally, raise)
# ==========================================================
# Error vs Exception:
# - SyntaxError: code violates Python grammar; detected BEFORE running.
# - Exception: runtime error that occurs WHILE the program is running (crashes unless handled).
#   Common built-in exceptions: ZeroDivisionError, ValueError, TypeError, IndexError, KeyError, FileNotFoundError.

# 1. try - except - else - finally
def divide_numbers(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Error: Cannot divide by zero!")
    except TypeError:
        print("Error: Please provide numbers only!")
    else:
        # Runs ONLY if NO exception happened inside 'try'
        print("Division successful! Result =", result)
    finally:
        # ALWAYS runs (whether error happened or not) - used for cleanup
        print("Finally block executed.\n")

divide_numbers(10, 2)
divide_numbers(10, 0)
divide_numbers(10, "a")


# 2. Catching any exception & inspecting its message
try:
    num = int("abc")
except ValueError as e:
    print("Caught ValueError:", e)


# 3. RAISING EXCEPTIONS MANUALLY ('raise' keyword)
def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative!")
    print("Valid age:", age)

try:
    check_age(-5)
except ValueError as err:
    print("Raised error caught:", err)


# 4. CUSTOM (USER-DEFINED) EXCEPTION
class LowBalanceError(Exception):
    pass

def withdraw(balance, amount):
    if amount > balance:
        raise LowBalanceError("Insufficient funds for withdrawal!")
    return balance - amount

try:
    withdraw(500, 1000)
except LowBalanceError as e:
    print("Custom Exception:", e)
