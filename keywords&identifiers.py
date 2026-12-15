# keyword - keywords are the special words which are reserved by the language because they have a special meaning.
# NOTE: 'print' is a BUILT-IN FUNCTION, NOT a keyword!
# Real keyword examples: if, else, elif, for, while, def, class, return, import, True, False, None, and, or, not, in, is, pass, break, continue

import keyword
print(keyword.kwlist) # list of all keywords in python
print("Total keywords:", len(keyword.kwlist))

# identifiers - identifiers are the names given to variables, functions, classes, modules and other objects in python.
# EX - name of a variable (like `age` or `student_name`) is an identifier.

# keywords cannot be identifiers , identifiers cannot be keywords

# rules for identifiers:
# 1. Can contain letters (a-z, A-Z), digits (0-9), and underscore (_).
# 2. Cannot start with a digit (e.g., 1var is INVALID, var1 is VALID).
# 3. Cannot contain spaces or special symbols like @, $, %, - (e.g., my-name is INVALID).
# 4. Cannot be a keyword (e.g., for = 10 is INVALID).
# 5. Identifiers are case-sensitive (age, Age, and AGE are 3 different variables).
# 6. Good practice: Don't name variables the same as built-in functions (like print, list, str, int) or it hides them!

# Valid identifier examples:
student_name = "Darsheel"
_private_var = 10
age2 = 20

# Invalid identifier examples (commented out so file runs):
# 2age = 20       -> SyntaxError (starts with number)
# my-age = 20     -> SyntaxError (contains hyphen '-')
# my age = 20     -> SyntaxError (contains space)
# if = 10         -> SyntaxError ('if' is a keyword)


