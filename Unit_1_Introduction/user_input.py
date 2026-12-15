name = input("What is your name? ")  # Note: input() takes a string prompt directly; str(...) around the prompt isn't needed
print(name)

why = input("Why is your name" + " " + name + "? ")

but_why = input("But why is your name" + " " + name + "? ")

okay = input("Okay, but why is your name" + " " + name + "? ")

fine = input("Fine, but why is your 🤣🤣🤣 ")

print("Ragbaited successfulll")

# --- Notes on input() ---
# 1. input() ALWAYS returns a string (str), even if the user types digits like 25.
# 2. To get numbers, wrap input() with int() or float():
#      age = int(input("Enter age: "))
#      price = float(input("Enter price: "))
# 3. Exam trap: bool(input("Enter False: ")) -> If user types "False", bool("False") is STILL True
#    because ANY non-empty string is True! Only pressing Enter without typing gives "".

num1 = int(input("Enter a number: "))
num2 = int(input("Enter another number: "))
result = num1 + num2
print("The sum of", num1, "and", num2, "is", result)

# Taking multiple inputs on a single line using .split():
# Example: if user types "10 20", split() breaks it at spaces into ["10", "20"]
a, b = input("Enter two numbers separated by space: ").split()
print("First:", int(a), "Second:", int(b))


