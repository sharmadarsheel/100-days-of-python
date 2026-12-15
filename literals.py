#literals - raw fixed data/values given directly to a variable
#types - numeric , string, boolean, special (None), and literal collections

# 1. NUMERIC LITERALS
a = 100        # decimal (base 10)
b = 0b101010   # binary (base 2, starts with 0b -> 42)
c = 0o310      # octal (base 8, starts with 0o -> 200)
d = 0x12f      # hexadecimal (base 16, starts with 0x -> 303)
x = 3.13j      # complex literal (imaginary part ends with j)
float1 = 10.5
float2 = 1.5e2 # scientific notation (1.5 * 10^2 = 150.0)
big_num = 1_000_000 # underscore makes big numbers easy to read (1000000)

print(a, b, c, d)
print(float1, float2, big_num)
print("Complex:", x, "Real:", x.real, "Imaginary:", x.imag)


# 2. STRING LITERALS
strings1 = "this is python"
strings2 = 'this is python'
strings3 = """this is python
written in multiple lines"""
raw_str = r"C:\new\test"       # raw literal: ignores \n and \t
unicode_str = "\u0061 \u2764"  # unicode literal: 'a ❤'

print(strings3)
print(strings2)
print(strings1)
print("Raw:", raw_str, "| Unicode:", unicode_str)


# 3. BOOLEAN LITERALS
q = True + 1  # True means 1 (implicit type conversion -> 2)
w = False + 0 # False means 0 (-> 0)

print(q)
print(w)


# 4. SPECIAL LITERAL
# None represents "no value" or "empty" (NOT 0, NOT False, NOT "")
t = None
print(t, type(t))
print("Is None == False?", None == False) # False


# 5. LITERAL COLLECTIONS (Missed in notes — often asked in exams!)
fruits_list = ["apple", "mango", "orange"]   # List literal (mutable, ordered)
numbers_tuple = (1, 2, 3)                    # Tuple literal (immutable, ordered)
alphabets_dict = {'a': 'apple', 'b': 'ball'} # Dictionary literal (key:value)
vowels_set = {'a', 'e', 'i', 'o', 'u'}       # Set literal (unique, unordered)

print("List:", fruits_list)
print("Tuple:", numbers_tuple)
print("Dict:", alphabets_dict)
print("Set:", vowels_set)
