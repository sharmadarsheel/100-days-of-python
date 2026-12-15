# Unit 4: Exception Handling & File Handling — Exam Theory & Revision Notes

> **Syllabus:** Errors and exceptions, Raising exceptions, Opening files, Reading and writing files.

---

## Part A: Errors and Exception Handling (`exception_handling.py`)

### 1. Errors vs Exceptions *(Common 2–5 Mark Question)*
| Feature | Syntax Error (Compile-time) | Exception (Runtime Error) |
| :--- | :--- | :--- |
| When it occurs | Before program starts running | While program is executing |
| Cause | Violation of Python grammar (missing `:`, wrong indentation) | Unexpected situation (divide by 0, missing file, bad input) |
| Can it be handled? | **No** — must be fixed in code | **Yes** — using `try-except` blocks |

**Common Built-in Exceptions:**
- `ZeroDivisionError`: Dividing a number by zero (`10 / 0`).
- `ValueError`: Right type, wrong value (`int("abc")`).
- `TypeError`: Operation on incompatible types (`5 + "hi"`).
- `IndexError`: Accessing an out-of-range list index.
- `KeyError`: Accessing a missing key in a dictionary.
- `FileNotFoundError`: Trying to read a file that does not exist.

### 2. Exception Handling Blocks (`try - except - else - finally`)
- **`try`:** Contains risky code that might raise an exception.
- **`except`:** Catches and handles the exception gracefully so the program does not crash. (You can write multiple `except` blocks for specific errors.)
- **`else`:** Executes **only if** the `try` block succeeded with **no** exceptions.
- **`finally`:** **Always executes** whether an exception occurred or not — ideal for cleanup tasks like closing files or database connections.

### 3. Raising Exceptions (`raise`) & Custom Exceptions
- **`raise` keyword:** Lets the programmer trigger an exception intentionally when a business/validation rule fails (e.g., `if age < 0: raise ValueError("Age cannot be negative")`).
- **Custom (User-Defined) Exceptions:** Created by inheriting from Python's built-in `Exception` class:
  ```python
  class LowBalanceError(Exception):
      pass
  ```

---

## Part B: File Handling (`file_handling.py`)

**Why File Handling?** Variables in RAM disappear when a program ends. File handling lets programs store, read, and update data permanently on disk.

### 1. Opening a File & File Modes *(Important Exam Table!)*
Syntax: `file_obj = open("filename.txt", "mode")`

| Mode | Meaning | If File Exists | If File Does Not Exist |
| :--- | :--- | :--- | :--- |
| `'r'` | Read (default) | Opens from start | Raises `FileNotFoundError` |
| `'w'` | Write | **Overwrites** old content | Creates new file |
| `'a'` | Append | Keeps old content, writes at end | Creates new file |
| `'x'` | Exclusive create | Raises `FileExistsError` | Creates new file |
| `'r+'` | Read & Write | Opens for both | Raises `FileNotFoundError` |
| `'rb'` / `'wb'` | Binary Read/Write | Used for images, PDFs, etc. | Same as `'r'`/`'w'` |

### 2. Reading & Writing Methods
- **Reading:**
  - `f.read(n)` — reads entire file (or `n` characters) as one string.
  - `f.readline()` — reads a single line at a time.
  - `f.readlines()` — returns a `list` of all lines in the file.
- **Writing:**
  - `f.write(str)` — writes a single string.
  - `f.writelines(list_of_strings)` — writes multiple strings from a list.
- **File Pointer Navigation:**
  - `f.tell()` — returns current cursor byte position.
  - `f.seek(offset)` — moves cursor to a specific position (e.g., `f.seek(0)` returns to start).
- **Best Practice (`with` statement):**
  ```python
  with open("data.txt", "r") as f:
      data = f.read()
  ```
  The `with` context manager **automatically closes** the file even if an error happens inside the block (prevents memory leaks and file corruption).
