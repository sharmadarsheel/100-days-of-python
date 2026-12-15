# Unit 2: Control Statements, Functions & Data Structures — Exam Theory & Notes

> **Syllabus:** Conditional statements, Looping statements, Control statements (`break`, `continue`, `pass`); Functions in Python, Types of functions, Function arguments (positional, keyword, default), Recursive functions; Lists, Tuples, Dictionaries, Sets, Strings, and Text file manipulation (reading & writing).

---

## Part A: Control Statements (`if-else.py`, `loops.py`)

Control statements decide the **flow of execution** in a program. They are of three types: **Decision-making (Conditional)**, **Iterative (Looping)**, and **Jump/Loop-control** statements.

### 1. Conditional Statements
1. **`if` statement:** Executes a block only if the condition evaluates to `True`.
2. **`if-else` statement:** Two-way branching — executes `if` block when `True`, otherwise executes `else` block.
3. **`if-elif-else` ladder:** Checks multiple conditions sequentially from top to bottom and executes only the first `True` branch.
4. **Nested `if`:** Placing an `if` statement inside another `if`/`else` block for multi-level checks.
5. **Ternary operator:** `val = a if a > b else b`.

### 2. Looping Statements
Loops repeat a block of code until a condition becomes `False` or a sequence ends.
- **`while` loop (Condition-controlled):** Repeats as long as the given condition is `True`. Used when the number of iterations is **not known** in advance.
- **`for` loop (Sequence-controlled):** Iterates over items of a sequence (`range()`, `list`, `str`, `tuple`, `dict`). Used when iterations are **known**.
- **`range(start, stop, step)`:** Generates integers from `start` up to `stop - 1`.
- **`else` with loops:** Runs only if the loop completes naturally without hitting `break`.

### 3. Loop Control Statements: `break` vs `continue` vs `pass` *(Exam Favorite!)*
| Statement | Purpose | Effect on Loop |
| :--- | :--- | :--- |
| **`break`** | Terminates loop immediately | Control jumps **outside** the loop |
| **`continue`** | Skips remaining code in current iteration | Control jumps to the **next iteration** |
| **`pass`** | Null statement (does nothing) | Acts as a **placeholder** for empty blocks |

---

## Part B: Functions & Modules (`functions_and_modules.py`)

**Definition:** A function is a named, reusable block of code designed to perform a specific task. Functions reduce code repetition, improve readability, and make debugging easier (modular programming).

```python
def add(a, b):
    return a + b
```

### 1. Types of Functions
1. **Built-in Functions:** Predefined in Python (`print()`, `len()`, `input()`, `type()`, `sum()`, `max()`).
2. **User-Defined Functions:** Created by the programmer using the `def` keyword.
3. **Anonymous / Lambda Functions:** Single-line unnamed functions created using `lambda` (e.g., `sq = lambda x: x * x`).

### 2. Types of Function Arguments *(Very Important 5–10 Mark Question)*
1. **Positional Arguments:** Passed in the exact order of parameters (`def info(name, age)` called as `info("Don", 19)`).
2. **Keyword Arguments:** Passed using `parameter=value` pairs (`info(age=19, name="Don")`), so order does not matter.
3. **Default Arguments:** Parameter has a fallback value (`def power(base, exp=2)`). If omitted in the call, the default is used. *(Rule: default parameters must come AFTER non-default parameters.)*
4. **Variable-Length Arguments:** `*args` accepts any number of positional arguments as a **tuple**; `**kwargs` accepts any number of keyword arguments as a **dictionary**.

### 3. Recursive Functions
**Definition:** A function that calls **itself** directly or indirectly to solve a smaller sub-problem.
- Every recursive function needs:
  1. **Base Case:** Condition where recursion stops (prevents infinite recursion / `RecursionError`).
  2. **Recursive Case:** Function calls itself with a smaller input (e.g., `factorial(n) = n * factorial(n - 1)`).
- **Pros:** Clean, short code for factorial, Fibonacci, tree traversal. **Cons:** Uses extra stack memory and can be slower than loops.

### 4. Modules
**Definition:** A module is a `.py` file containing Python functions, classes, and variables that can be reused in other programs using `import` (e.g., `import math`, `from math import sqrt`).

---

## Part C: Built-in Data Structures & Text Files

### 1. List vs Tuple *(Common Exam Comparison)*
| Feature | List `[...]` | Tuple `(...)` |
| :--- | :--- | :--- |
| Mutability | **Mutable** (can add/remove/update) | **Immutable** (cannot be modified) |
| Speed & Memory | Slower, uses more memory | Faster, uses less memory |
| Methods | Many (`append`, `insert`, `pop`, `sort`) | Few (`count`, `index`) |
| Single item | `[5]` | `(5,)` *(comma required)* |

### 2. Dictionary vs Set
- **Dictionary (`{key: value}`):** Mutable, ordered mapping of **unique keys** to values. Fast lookup by key (`d.get()`, `d.keys()`, `d.values()`, `d.items()`).
- **Set (`{1, 2, 3}`):** Mutable, unordered collection of **unique** items (no duplicates). Supports math operations: Union (`|`), Intersection (`&`), Difference (`-`), Symmetric Difference (`^`).

### 3. Strings & Text File Manipulation (`strings_and_text_files.py`)
- **Strings:** Immutable sequence of characters supporting indexing (`s[0]`), slicing (`s[start:stop:step]`), and methods (`strip()`, `lower()`, `upper()`, `replace()`, `split()`, `find()`).
- **Text File Manipulation:** Storing and reading persistent data on disk using `open(filename, mode)` with modes `'r'` (read), `'w'` (write/overwrite), `'a'` (append). Using `with open(...) as f:` automatically closes the file.
