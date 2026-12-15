print("Darsheellllllll")

print("Darsheel", 5 , True)

print("h1" "my" "name" "is" "don")

print("h1", "my", "name", "is", "don")

print("h1", "my", "name", "is", "don", sep="/")
# sep = separator
print("h1", "my", "name", "is", "don" , sep="*", end="")
print("h1", "my", "name", "is", "don")

print("h1", "my", "name", "is", "don")

# --- Extra Notes: Output Function print() ---
# Syntax: print(*objects, sep=' ', end='\n')
# - sep = separator between multiple items (default is a single space ' ')
# - end = what is printed at the end (default is '\n', which moves to a new line)

print()  # prints an empty blank line

# Escape Characters (special characters starting with \)
print("Hello\nWorld")      # \n = new line
print("Name:\tDarsheel")   # \t = tab space
print("He said \"Hi!\"")   # \" = double quote inside double quotes
print(r"C:\new\test")      # r"..." = raw string (ignores \n, \t)

# Formatted Output (very useful for exams and clean printing)
name = "Darsheel"
marks = 95
print(f"Student {name} scored {marks} marks")               # f-string (modern & easiest)
print("Student {} scored {} marks".format(name, marks))     # .format() method
