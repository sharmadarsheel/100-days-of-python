# ==========================================================
# UNIT 2: Dictionaries and Sets
# ==========================================================

# 1. DICTIONARIES -> Key:Value pairs, Ordered (Python 3.7+), Mutable, No duplicate keys
student = {
    "name": "Darsheel",
    "age": 19,
    "marks": 92
}
print("Student dict:", student)

# Accessing & Updating:
print("Name:", student["name"])
print("Safe get (grade):", student.get("grade", "Not Assigned"))  # avoids KeyError!

student["age"] = 20          # update existing key
student["course"] = "Python" # add new key-value pair
removed = student.pop("marks")
print("Updated dict:", student, "| Removed marks:", removed)

# Useful dictionary loops & methods:
print("Keys:", list(student.keys()))
print("Values:", list(student.values()))
for k, v in student.items():
    print(f"  {k} -> {v}")


# 2. SETS -> Unordered, Mutable, NO duplicate values, uses { } (or set() for empty)
A = {1, 2, 3, 4, 4, 2}
B = {3, 4, 5, 6}
print("\nSet A (duplicates removed):", A)
print("Set B:", B)

# Adding & Removing:
A.add(10)
A.discard(99)  # discard() doesn't crash if item isn't found (remove() raises KeyError)
print("After add(10):", A)

# Mathematical Set Operations (Very common in exams!):
print("Union (A | B):", A | B)                 # all unique elements from both
print("Intersection (A & B):", A & B)          # common elements
print("Difference (A - B):", A - B)            # in A but not in B
print("Symmetric Diff (A ^ B):", A ^ B)        # in A or B, but NOT both
