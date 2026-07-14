# keywords -> in programming a keyword in a word that is reserved and have a secific meaning to the compiler or interpreter. Keywords are used to define the syntax and structure of a programming language. In Python, keywords are case-sensitive and cannot be used as identifiers (names for variables, functions, etc.).

import keyword
print(keyword.kwlist)  # prints the list of all keywords in Python

# ['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 'break', 'class','continue', 'def', 'del', 'elif', 'else', 'except', 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'try', 'while', 'with', 'yield']