# Python Exam Revision Notes — Literals, Indentation & Unit 2 (Conditionals)

> **Covered so far:** Literals (`literals.py`), Indentation (`identation.py`), Operators (`opertor.py`), and Conditional Statements (`if-else.py`).
> **Still Left in Unit 2:** Looping statements (`for`, `while`), `break` / `continue` / `pass`, Functions & Arguments (positional, keyword, default, recursion), Lists, Tuples, Dictionaries, Sets, Strings, Text file manipulation.

---

## 1. Literals in Python (`literals.py`)
A **literal** is a fixed raw value written directly in code and stored in a variable (e.g., in `x = 10`, `10` is an integer literal).

1. **Numeric Literals:**
   - **Decimal:** `100`
   - **Binary (`0b`):** `0b101010` (= 42)
   - **Octal (`0o`):** `0o310` (= 200)
   - **Hexadecimal (`0x`):** `0x12f` (= 303)
   - **Float:** `10.5`, or scientific notation `1.5e2` (= 150.0)
   - **Complex:** `3.13j` (access parts via `.real` and `.imag`)
2. **String Literals:**
   - Single `'hi'`, Double `"hi"`, Multi-line `"""hi"""`
   - **Raw string (`r"..."`):** Ignores escape sequences like `\n` (useful for Windows file paths: `r"C:\new\test"`).
   - **Unicode string:** `"\u2764"` (special symbols / emojis).
3. **Boolean Literals:** `True` (`1`) and `False` (`0`). Python lets you do math with them (`True + 1 == 2`).
4. **Special Literal (`None`):** Means "nothing / no value". Note: `None` is **not** `0`, **not** `False`, and **not** `""`.
5. **Literal Collections:**
   - List: `[1, 2, 3]`
   - Tuple: `(1, 2, 3)`
   - Dict: `{"a": 1}`
   - Set: `{1, 2, 3}`

---

## 2. Indentation (`identation.py`)
- Python does **not** use `{ }` curly braces to define code blocks. It uses **leading spaces (indentation)** — usually **4 spaces**.
- Every line inside the same block (inside `if`, `elif`, `else`, `for`, `while`, `def`, `class`) must align at the same number of spaces.
- Never mix **Tabs** and **Spaces** (`TabError`), and never forget indentation after `:` (`IndentationError`).
- If you want an empty block temporarily, put `pass` inside it.

---

## 3. Conditional Statements (`if-else.py`)

### A. Simple `if`
Runs the block **only if** the condition is `True`.
```python
if age >= 18:
    print("Adult")
```

### B. `if - else`
Chooses **one** of two paths:
```python
if n % 2 == 0:
    print("Even")
else:
    print("Odd")
```

### C. `if - elif - else` Ladder
Used when there are **3 or more choices**. Python checks top-to-bottom and runs **only the first `True` block**:
```python
if marks >= 90:
    print("A+")
elif marks >= 75:
    print("A")
elif marks >= 40:
    print("Pass")
else:
    print("Fail")
```

### D. Nested `if`
An `if` placed **inside** another `if` (e.g., checking two conditions step-by-step, or finding the largest of 3 numbers).

### E. Short-hand (Ternary) `if - else`
One-line conditional expression:
```python
result = "Pass" if marks >= 40 else "Fail"
```

### F. `match - case` (Python 3.10+)
Clean switch-case style matching, where `case _:` acts as the default `else`.

### Exam Traps to Watch Out For!
- Always put a colon `:` after `if`, `elif`, and `else`.
- Use `elif`, **never** `else if`.
- Use `==` for comparison, **not** `=` (assignment).
- Only `0`, `0.0`, `""`, `[]`, `()`, `{}`, `None`, and `False` are **Falsy**; everything else is **Truthy** in an `if` check.
