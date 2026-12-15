# ==========================================================
# UNIT 1: Features of Python, Setup & Basic Program Structure
# ==========================================================

# 1. FEATURES OF PYTHON (Easy points for exam answers!)
# - Simple & Easy to Learn: Reads almost like plain English, very little boilerplate code.
# - Free & Open Source: Anyone can download, use, and share Python for free.
# - High-Level Language: You don't need to manage memory manually (unlike C/C++).
# - Interpreted Language: Code runs line-by-line (no separate compile step needed first).
# - Platform Independent (Portable): Write once, run on Windows, Mac, or Linux.
# - Dynamically Typed: No need to declare variable types (x = 5 automatically becomes int).
# - Object-Oriented & Procedural: Supports both functions and classes/objects.
# - Huge Standard Library & Packages: Ready-made tools (math, random, NumPy, Pandas, etc.).

# 2. INSTALLING PYTHON & IDE SETUP (Short steps)
# - Download Python from python.org -> Run installer -> IMPORTANT: Check "Add Python to PATH".
# - Verify installation in terminal/CMD:  python --version
# - Common IDEs / Editors:
#     * IDLE (comes built-in with Python)
#     * VS Code (lightweight editor + Python extension)
#     * PyCharm (full Python IDE)
#     * Jupyter Notebook (great for scientific computing / data science)

# 3. BASIC SYNTAX & STRUCTURE OF A PYTHON PROGRAM
# A) Comments: Notes for humans, ignored by Python.
#    - Single-line comment starts with #
"""
   - Multi-line comment / docstring uses triple quotes (''' or \"\"\").
"""

# B) Statements & Line Structure:
#    - Usually 1 statement per line (no ';' needed at the end).
#    - Long statements can be split using backslash (\) or parentheses ().
total = (10 + 20 +
         30 + 40)
print("Total:", total)

# C) Indentation (VERY IMPORTANT in Python!):
#    - Python uses spaces (usually 4 spaces) instead of { } curly braces to group code blocks.
#    - Wrong indentation gives IndentationError.
score = 80
if score >= 50:
    print("Pass")     # Inside the 'if' block (indented by 4 spaces)
    print("Good job") # Still inside the 'if' block
print("Done")         # Outside the 'if' block (no indentation)

# D) Case Sensitivity:
#    - 'Name' and 'name' are two different things.
#    - True, False, None must start with a capital letter.
name = "Darsheel"
Name = "Sharma"
print("Case sensitive check:", name, Name)
