# basic types = integer , float , string , boolean , complex , NoneType
# container types = list , tuple , set , dictionary
# user defined = class 


#integer (whole numbers, positive/negative/zero, unlimited size in Python)
print(4)
print(1e309) # infinity (float)
print(-1e309) # -infinity (float)

#float (decimal numbers)
print(4.3)

#boolean (True or False - first letter MUST be capital)
print(True)

#complex (real + imaginary part, written with 'j')
c = 3 + 4j
print(c, type(c))

#strings - " " , ' ' , """ """ (for multi-line strings)
s1 = 'Hello'
s2 = "Python"
s3 = """This is a
multi-line string"""
print(s1, s2, type(s1))

#NoneType (represents absence of a value / empty)
nothing = None
print(nothing, type(nothing))


# --- Container (Collection) Data Types ---
#list = [1,2,3,4,5] , ordered, allows duplicates, MUTABLE (can be changed)
my_list = [1, 2, 3, "apple", True]
my_list[0] = 99
print("List:", my_list, type(my_list))

#tuple = (1,2,3,4,5) , ordered, allows duplicates, IMMUTABLE (cannot be changed)
my_tuple = (1, 2, 3, 4, 5)
print("Tuple:", my_tuple, type(my_tuple))

#set = {1,2,3,4,5} , unordered, NO duplicates, MUTABLE
# Note: {} creates an empty dictionary, NOT an empty set! Use set() for an empty set.
my_set = {1, 2, 2, 3, 4}
print("Set (duplicates removed):", my_set, type(my_set))

#dictionary = {"name":"Darsheel", "age": 20} , MUTABLE, stores data in key:value pairs
my_dict = {"name": "Darsheel", "age": 20}
print("Dict:", my_dict, type(my_dict))

# --- Checking Data Type: type() and isinstance() ---
x = 10
print("Type of x:", type(x))             # <class 'int'>
print("Is x an int?", isinstance(x, int)) # True

# --- Mutable vs Immutable (IMPORTANT FOR EXAM!) ---
# Immutable (cannot change in-place; modifying creates a new object):
#   int, float, bool, complex, str, tuple, NoneType
# Mutable (can change items in-place without creating a new object):
#   list, set, dict


