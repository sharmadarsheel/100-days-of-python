# Python Exam Revision Notes — Unit 1: Introduction

> **Syllabus Coverage:** Features of Python, Installing Python & IDE setup, Basic syntax and structure of Python programs, Variables and data types, Operators in Python, Input and Output functions, Type casting.

---

## Syllabus Progress Tracker (For Tomorrow's Paper)

| Unit | Topic | Status |
| :--- | :--- | :--- |
| **1. Introduction** | Features, Setup, Syntax, Variables, Data Types, Literals, Indentation, Operators, I/O, Type Casting | **Done** (All files updated & added!) |
| **2. Control Statements, Functions & Modules** | `if/elif/else`, Loops (`for`, `while`), `break`/`continue`/`pass`, Functions (positional, keyword, default, recursion), Lists, Tuples, Dicts, Sets, Strings, Text files | **In Progress** (`if-else` done; Loops, Functions & Data Structures left) |
| **3. Python with Class & Object (OOP)** | Classes & Objects, `__init__`, Instance vs Class vars/methods, Single/Multilevel/Multiple Inheritance, Polymorphism, Encapsulation, Method Overriding | Pending |
| **4. Exception Handling & File Handling** | Errors vs Exceptions, `try/except/else/finally`, `raise`, Opening/Reading/Writing files | Pending |
| **5. Scientific Computing Modules** | NumPy, Pandas, Matplotlib, SciPy, SymPy | Pending |

---

## 1. Features of Python (Easy Exam Points)
1. **Simple & Easy to Learn:** Clean, English-like syntax. Less code than C/C++/Java.
2. **Free & Open Source:** Free to download, use, and modify.
3. **Interpreted:** Executes line-by-line using the Python interpreter (easy to debug).
4. **Dynamically Typed:** You don't write `int x = 5`; just write `x = 5`. Python figures out the type automatically at runtime.
5. **High-Level & Portable (Platform Independent):** Runs on Windows, Mac, Linux without rewriting code, and handles memory automatically.
6. **Object-Oriented & Multi-Paradigm:** Supports both procedural (functions) and OOP (classes & objects).
7. **Rich Standard Library:** Built-in modules (`math`, `keyword`, etc.) plus huge third-party ecosystem (`numpy`, `pandas`, `matplotlib`).

---

## 2. Installing Python & IDE Setup
1. Download the installer from `python.org`.
2. During installation on Windows, **tick "Add Python to PATH"** (so `python` works in terminal).
3. Check installation by running `python --version`.
4. **IDE / Editor options:**
   - **IDLE:** Built-in beginner editor that installs with Python.
   - **VS Code:** Popular code editor with the Python extension.
   - **PyCharm:** Dedicated full-featured Python IDE.
   - **Jupyter Notebook:** Interactive cell-based tool for data science / scientific computing.

---

## 3. Basic Syntax, Keywords & Identifiers
- **Case-sensitive:** `name` and `Name` are different. `True`, `False`, `None` start with capital letters (`true` causes `NameError`).
- **Indentation:** Python uses spaces (usually **4 spaces**) instead of `{ }` curly braces to mark blocks (like inside `if`, `for`, `def`). Wrong spacing causes `IndentationError`.
- **Comments:**
  - Single line: `# comment`
  - Multi-line string/docstring: `""" ... """` or `''' ... '''`
- **Keywords:** Reserved words with special meaning (`if`, `else`, `for`, `while`, `def`, `class`, `import`, `True`, `False`, `None`, `and`, `or`, `not`, `in`, `is`, `pass`, `break`, `continue`, etc.). Check all keywords using `import keyword; print(keyword.kwlist)`.
  - *Important:* `print`, `input`, `int`, `str` are **built-in functions**, NOT keywords!
- **Identifier Rules** (names for variables, functions, classes):
  - Allowed: letters (`a-z`, `A-Z`), digits (`0-9`), underscore (`_`).
  - **Cannot** start with a digit (`1num` is invalid; `num1` is valid).
  - **Cannot** have spaces or special symbols (`my-var`, `my var` are invalid).
  - **Cannot** be a Python keyword (`for = 5` is invalid).

---

## 4. Variables & Data Types
- **Dynamic Typing vs Static Typing:**
  - *Dynamic (Python):* Type is decided automatically at runtime (`x = 10`, later `x = "hello"` works — called **dynamic binding**).
  - *Static (C/C++/Java):* Type must be declared first (`int x = 10;`).
- **Multiple Assignments & Swapping:**
  - `a, b, c = 1, 2, 3`
  - `p = q = r = 10`
  - Swap without temp variable: `a, b = b, a`
- **Checking Type & Memory ID:** `type(x)` tells the data type; `id(x)` gives the memory address.

### Built-in Data Types Cheat Sheet
| Category | Type | Example | Mutable? | Notes |
| :--- | :--- | :--- | :--- | :--- |
| Numeric | `int` | `10`, `-5` | No | Whole numbers, unlimited size |
| Numeric | `float` | `3.14`, `1e309` (`inf`) | No | Decimal numbers |
| Numeric | `complex` | `3 + 4j` | No | Real + imaginary (`j`) |
| Boolean | `bool` | `True`, `False` | No | `True == 1`, `False == 0` |
| Text | `str` | `'hi'`, `"hi"`, `"""multi"""` | No | Sequence of characters |
| Special | `NoneType` | `None` | No | Represents empty / no value |
| Sequence | `list` | `[1, "a", True]` | **Yes** | Ordered, allows duplicates |
| Sequence | `tuple` | `(1, 2, 3)` | No | Ordered, allows duplicates, faster |
| Set | `set` | `{1, 2, 3}` | **Yes** | Unordered, **no duplicates** (`set()` for empty) |
| Mapping | `dict` | `{"name": "Darsheel"}` | **Yes** | Key-value pairs (`{}` for empty dict) |

> **Exam Tip (Mutable vs Immutable):**
> - **Mutable** (can be modified in place): `list`, `set`, `dict`.
> - **Immutable** (cannot be changed in place): `int`, `float`, `bool`, `complex`, `str`, `tuple`.

---

## 5. Operators in Python
1. **Arithmetic:** `+`, `-`, `*`, `/` (float division: `10 / 3 = 3.333...`), `//` (floor division: `10 // 3 = 3`), `%` (remainder: `10 % 3 = 1`), `**` (power: `2 ** 3 = 8`).
2. **Comparison (Relational):** `==`, `!=`, `>`, `<`, `>=`, `<=` (always return `True` or `False`).
3. **Logical:** `and` (both True), `or` (at least one True), `not` (flips True/False).
4. **Assignment:** `=`, `+=`, `-=`, `*=`, `/=`, `//=`, `%=`, `**=`.
5. **Bitwise:** `&` (AND), `|` (OR), `^` (XOR), `~` (NOT), `<<` (left shift = ×2), `>>` (right shift = ÷2).
6. **Membership:** `in`, `not in` (checks if item is inside a string/list/tuple/set/dict).
7. **Identity:** `is`, `is not` (checks if two variables point to the **same memory location**).
   - *Key difference:* `==` compares **values**, `is` compares **memory identity**.
8. **Precedence (High -> Low):** `()` -> `**` (right-to-left) -> unary `+ - ~` -> `* / // %` -> `+ -` -> `<< >>` -> `& ^ |` -> comparisons / `is` / `in` -> `not` -> `and` -> `or`.

---

## 6. Input & Output Functions
- **Output `print(*objects, sep=' ', end='\n')`:**
  - `sep` sets what goes between items (default `' '`).
  - `end` sets what goes at the end (default `'\n'` new line).
  - Escape characters: `\n` (new line), `\t` (tab), `\"` (quote).
  - f-strings (cleanest formatting): `print(f"Name: {name}, Age: {age}")`.
- **Input `input(prompt)`:**
  - **Always returns a `str` (string)**!
  - Use `int(input(...))` or `float(input(...))` for numbers.
  - Multiple inputs on one line: `a, b = input("Enter two: ").split()`.

---

## 7. Type Casting (Type Conversion)
- **Implicit Conversion (Automatic):** Python upgrades smaller types automatically to avoid data loss:
  - `int + float -> float` (`5 + 2.0 = 7.0`)
  - `int + complex -> complex`
  - `bool + int -> int` (`True + 5 = 6`)
  - *Note:* `5 + "2"` is a `TypeError` (Python does NOT auto-convert strings to numbers).
- **Explicit Conversion (Manual):** Done by the programmer using `int()`, `float()`, `str()`, `bool()`, `complex()`, `list()`, `tuple()`, `set()`, `ord()`, `chr()`.
  - `int(5.9)` -> `5` (cuts off decimal, does not round).
  - `int("5.5")` -> `ValueError` (convert to `float` first: `int(float("5.5"))`).
  - **Falsy values** (become `False` in `bool()`): `0`, `0.0`, `""`, `[]`, `()`, `{}`, `set()`, `None`, `False`. Everything else is `True` (even `bool("False")` is `True`!).
