name = "don"

#no variable declaration needed in python , just assign a value to a variable and it will be created automatically

#dynamic typing - we dont have to declare the type of variable , python will automatically assign the type based on the value assigned to it

#static typing - we have to declare the type of variable before assigning a value to it

name = 3.2
name = 9
print(name)

#dynamic binding = a varibale can be assigned to different types of values at different times during the execution of a program , upar example hai 
#static binding = a variable can only be assigned to a single type of value during the execution of a program , jaise ki c++ me hota hai


#special syntax

a,b,c = 1,2,3

x=1;y=0;z=5

print(x,y,z)
print(a,b,c)

# --- Extra Notes on Variables ---
# Same value to multiple variables in one line:
p = q = r = 10
print("p, q, r:", p, q, r)

# Swapping two variables in Python (no third temp variable needed!):
a, b = b, a
print("After swap a, b:", a, b)

# id() gives the memory address (identity) of the object a variable points to
num = 42
print("Value:", num, "Memory ID:", id(num))

# Constants in Python:
# Python does NOT have a strict 'const' keyword.
# By convention, we write constant names in ALL CAPS to tell others "don't change this".
PI = 3.14159
MAX_SCORE = 100

# Deleting a variable using 'del':
temp = 50
del temp
# print(temp) -> NameError: name 'temp' is not defined
