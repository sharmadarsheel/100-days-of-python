# Unit 1: Introduction to Python — Exam Theory & Revision Notes

> **Syllabus:** Features of Python, Installing Python and IDE setup, Basic syntax and structure of Python programs, Variables and data types, Operators in Python, Input and Output functions, Type casting.

---

## 1. What is Python & Features of Python? *(Common 5–10 Mark Question)*
**Definition:** Python is a high-level, interpreted, general-purpose, and object-oriented programming language created by **Guido van Rossum** in 1991. It focuses on code readability using clean English-like syntax and indentation.

**Key Features (write these headings + 2 lines each in the exam):**
1. **Simple and Easy to Learn:** Python uses minimal syntax and reads almost like plain English, making programs shorter than C, C++, or Java.
2. **Free and Open Source:** Python is freely available to download (`python.org`) and anyone can view, modify, and distribute its source code.
3. **High-Level Language:** Programmers do not need to manage system architecture or memory manually (Python has automatic garbage collection).
4. **Interpreted Language:** Python executes code line-by-line at runtime using an interpreter, which makes debugging easier.
5. **Platform Independent (Portable):** A Python program written on Windows runs on Linux or macOS without modification.
6. **Dynamically Typed:** Variable types are decided automatically at runtime (`x = 5` needs no `int` declaration).
7. **Object-Oriented & Multi-Paradigm:** Supports procedural programming (functions), object-oriented programming (classes and objects), and functional styles.
8. **Extensive Standard Library & Packages:** Comes with built-in modules (`math`, `os`, `random`) and external scientific libraries (`NumPy`, `Pandas`, `Matplotlib`).

---

## 2. Installing Python & IDE Setup *(2–5 Mark Question)*
1. Download the official installer from `https://www.python.org/downloads/`.
2. Run the installer and **check "Add Python to PATH"** (this allows running `python` from the command prompt/terminal).
3. Verify installation by running `python --version` in CMD/PowerShell.
4. **IDE (Integrated Development Environment):** Software that helps write, run, and debug code.
   - **IDLE:** Default editor bundled with Python.
   - **VS Code / Antigravity:** Lightweight editor with Python extension & integrated terminal.
   - **PyCharm:** Dedicated professional Python IDE.
   - **Jupyter Notebook:** Browser-based cell editor widely used in data science.

---

## 3. Basic Syntax, Structure, Keywords, Identifiers & Indentation
- **Structure of a Python Program:** Python needs no `main()` function or `#include` headers. Statements execute top-to-bottom, one statement per line (no `;` required).
- **Comments:** Non-executable lines ignored by Python (`#` for single line; `"""..."""` for multi-line/docstrings).
- **Indentation:** Python uses leading spaces (standard **4 spaces**) instead of `{ }` curly braces to define code blocks inside `if`, `for`, `while`, `def`, and `class`. Wrong spacing throws `IndentationError`.
- **Case Sensitivity:** `Age` and `age` are treated as two distinct names. `True`, `False`, `None` start with capital letters.
- **Keywords:** Reserved words with fixed special meaning (`if`, `else`, `elif`, `for`, `while`, `def`, `class`, `return`, `import`, `True`, `False`, `None`, `and`, `or`, `not`, `in`, `is`, `pass`, `break`, `continue`, `try`, `except`). View all 35 via `import keyword; print(keyword.kwlist)`. *(Note: `print`, `input`, `int` are built-in functions, NOT keywords.)*
- **Identifiers:** Names given to variables, functions, classes, and modules.
  - Rules: May use letters, digits, and `_`; **cannot** start with a digit; **cannot** contain spaces or symbols (`@`, `-`, `$`); **cannot** be a keyword.

---

## 4. Variables, Literals & Data Types
**Variable:** A named memory reference used to store a value. Created automatically upon assignment (`x = 10`).
- **Dynamic Typing vs Static Typing:** In Python (dynamic), variable type is determined at runtime and can even change later (**dynamic binding**, e.g. `x = 10`, then `x = "hi"`). In C/C++ (static), types must be declared beforehand.
- **Multiple Assignment & Swapping:** `a, b, c = 1, 2, 3`, `p = q = 10`, swap via `a, b = b, a`.
- **Literal:** A fixed raw constant written directly in code — Numeric (`10`, `0b101`, `0o10`, `0x1F`, `3.5`, `2+3j`), String (`"hi"`, `r"raw"`), Boolean (`True`, `False`), Special (`None`), and Collection literals (`[]`, `()`, `{}`, `{1,2}`).

### Built-in Data Types & Mutable vs Immutable *(Very Important Exam Topic!)*
| Category | Type | Example | Mutable? | Description |
| :--- | :--- | :--- | :--- | :--- |
| Numeric | `int`, `float`, `complex` | `10`, `3.14`, `2+3j` | Immutable | Whole numbers, decimals, complex numbers |
| Boolean | `bool` | `True`, `False` | Immutable | Logical truth values (`1` and `0`) |
| Text | `str` | `"Python"` | Immutable | Sequence of Unicode characters |
| Special | `NoneType` | `None` | Immutable | Represents absence of value |
| Sequence | `list` | `[1, "a", 3]` | **Mutable** | Ordered, changeable, allows duplicates |
| Sequence | `tuple` | `(1, 2, 3)` | Immutable | Ordered, unchangeable, allows duplicates |
| Set | `set` | `{1, 2, 3}` | **Mutable** | Unordered, unique elements only (`set()` for empty) |
| Mapping | `dict` | `{"name": "Don"}` | **Mutable** | Key-value pairs (`{}` for empty dict) |

> **Exam Definition — Mutable vs Immutable:**
> - **Mutable objects** can be modified in-place at the same memory location (`list`, `set`, `dict`).
> - **Immutable objects** cannot be altered after creation; assigning a new value creates a new object in memory (`int`, `float`, `bool`, `str`, `tuple`).

---

## 5. Operators in Python
1. **Arithmetic:** `+`, `-`, `*`, `/` (float division: `5/2 = 2.5`), `//` (floor division: `5//2 = 2`), `%` (modulus/remainder), `**` (exponent).
2. **Comparison (Relational):** `==`, `!=`, `>`, `<`, `>=`, `<=` (return `bool`).
3. **Logical:** `and`, `or`, `not`.
4. **Assignment:** `=`, `+=`, `-=`, `*=`, `/=`, `//=`, `%=`, `**=`.
5. **Bitwise:** `&` (AND), `|` (OR), `^` (XOR), `~` (NOT), `<<` (left shift), `>>` (right shift).
6. **Membership:** `in`, `not in` (tests whether an element exists inside a sequence).
7. **Identity:** `is`, `is not` (tests whether two variables point to the **same memory object**).
   - **`==` vs `is`:** `==` checks equality of **values**, whereas `is` checks equality of **memory identity (`id()`)**.

---

## 6. Input/Output & Type Casting
- **`print(*objects, sep=' ', end='\n')`:** Displays output to console. `sep` separates items; `end` sets the ending character. Supports escape sequences (`\n`, `\t`) and f-strings (`f"Marks: {m}"`).
- **`input(prompt)`:** Reads user input from keyboard and **always returns a `str`**.
- **Type Casting (Type Conversion):** Converting one data type into another.
  - **Implicit Conversion:** Done automatically by Python without data loss (`int + float -> float`, e.g., `5 + 2.0 = 7.0`; `True + 1 = 2`).
  - **Explicit Conversion:** Done manually by the programmer using `int()`, `float()`, `str()`, `bool()`, `list()`, `tuple()`, `set()`, `ord()`, `chr()`.
  - **Falsy values in `bool()`:** `0`, `0.0`, `""`, `[]`, `()`, `{}`, `set()`, `None`, `False`.
