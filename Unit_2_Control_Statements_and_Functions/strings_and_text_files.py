# ==========================================================
# UNIT 2: Strings and Text File Manipulation
# ==========================================================
import os

# 1. STRINGS -> Sequence of characters, IMMUTABLE (cannot change individual chars)
text = "  Python Programming  "
print("Original:", repr(text))
print("Length:", len(text))
print("Strip spaces:", text.strip())
print("Upper / Lower:", text.strip().upper(), "|", text.strip().lower())
print("Replace:", text.strip().replace("Python", "Core Python"))
print("Split into words:", text.strip().split())
print("Starts with 'Py'?", text.strip().startswith("Py"))

# Slicing strings: s[start:stop:step]
word = "Python"
print("Slice [0:4]:", word[0:4], "| Reverse:", word[::-1])


# 2. TEXT FILE MANIPULATION (Reading & Writing Files)
# Always use 'with open(...) as f:' so Python closes the file automatically!
sample_path = os.path.join(os.path.dirname(__file__), "sample_unit2.txt")

# Writing to a text file ('w' creates file or overwrites old content)
with open(sample_path, "w") as f:
    f.write("Line 1: Python is easy to learn.\n")
    f.write("Line 2: Text files store data permanently.\n")

# Appending to a text file ('a' adds at the end without deleting existing lines)
with open(sample_path, "a") as f:
    f.write("Line 3: Appended line!\n")

# Reading from a text file ('r' mode)
with open(sample_path, "r") as f:
    content = f.read()

print("\n--- Content read from sample_unit2.txt ---")
print(content)

# Clean up the temporary demo file so folder stays neat
os.remove(sample_path)
