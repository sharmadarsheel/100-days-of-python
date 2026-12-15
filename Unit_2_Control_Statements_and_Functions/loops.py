# ==========================================================
# UNIT 2: Looping Statements & Loop Control (while, for, break, continue, pass)
# ==========================================================
# Python has TWO loops: 'while' and 'for' (no do-while loop in Python).

# 1. WHILE LOOP (repeats as long as a condition is True)
# Remember 3 parts: initialization (i=1), condition (i<11), update (i+=1)
num = int(input("Enter a number for multiplication table: "))
i = 1
while i < 11:
    print(f"{num} x {i} = {num * i}")
    i += 1


# 2. FOR LOOP & range(start, stop, step)
# Note: Your earlier 'for' loops were accidentally indented inside the 'while' loop above,
# and the second loop printed 'a' instead of 'b' — fixed below!
print("\nrange(1, 11) as list:", list(range(1, 11)))  # 1 to 10 (stop is excluded!)

print("0 to 10 (step 1):")
for a in range(0, 11, 1):
    print(a, end=" ")
print()

print("0 to 10 (step 3):")
for b in range(0, 11, 3):
    print(b, end=" ")
print()

# Looping directly over a string or list:
for ch in "Python":
    print(ch, end="-")
print()


# 3. LOOP CONTROL STATEMENTS: break, continue, pass
print("\n--- break (stops the loop completely) ---")
for n in range(1, 10):
    if n == 5:
        break  # exits the loop when n becomes 5
    print(n, end=" ")
print()

print("--- continue (skips ONLY the current iteration) ---")
for n in range(1, 8):
    if n == 4:
        continue  # skips 4, continues with 5, 6, 7
    print(n, end=" ")
print()

print("--- pass (does nothing; empty placeholder) ---")
for n in range(3):
    pass  # prevents syntax error when loop body is not written yet
print("pass loop finished cleanly")


# 4. LOOP WITH ELSE (unique Python feature!)
# The 'else' block runs ONLY if the loop finished normally (NOT stopped by 'break').
print("\n--- for-else ---")
for n in [2, 4, 6]:
    if n == 5:
        print("Found 5!")
        break
else:
    print("5 was NOT found in the list")


# 5. NESTED LOOPS (loop inside a loop - e.g. star pattern for exams)
print("\n--- Nested Loop Pattern ---")
for row in range(1, 5):
    for col in range(row):
        print("*", end=" ")
    print()
