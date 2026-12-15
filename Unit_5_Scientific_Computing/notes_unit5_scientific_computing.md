# Unit 5: Scientific Computing Packages in Python — Exam Theory & Notes

> **Syllabus:** Different modules and packages for scientific computing in Python (`NumPy`, `Pandas`, `Matplotlib`, `SciPy`, `SymPy`, etc.).

---

## Overview Table (Quick 2-Mark Definitions!)
| Package | Full Name / Purpose | Key Data Structure / Module | Main Use Case |
| :--- | :--- | :--- | :--- |
| **NumPy** | Numerical Python | `ndarray` | Fast N-D arrays, matrices, linear algebra |
| **Pandas** | Panel Data | `Series` (1D), `DataFrame` (2D) | Tabular data cleaning, CSV/Excel analysis |
| **Matplotlib** | Mathematical Plotting Library | `pyplot` (`plt`) | Line, bar, scatter, pie, histogram charts |
| **SciPy** | Scientific Python | `integrate`, `linalg`, `optimize`, `stats` | Scientific math (calculus, stats, ODEs) |
| **SymPy** | Symbolic Python | `Symbol`, `diff`, `integrate`, `solve` | Exact algebraic & symbolic calculus |

---

## 1. NumPy (`numpy_basics.py`)
**Definition:** NumPy is the foundational Python package for numerical and scientific computing. Its core object is the **`ndarray`** (N-dimensional homogeneous array).

**Why NumPy Array is Better than Python List *(Common Exam Question)*:**
1. **Speed:** NumPy arrays are stored in contiguous C-style memory blocks and execute operations in compiled C, making them up to 50x faster than Python lists.
2. **Memory Efficient:** Stores elements of the **same data type**, using far less RAM.
3. **Vectorization & Broadcasting:** Lets you write `arr + 5` or `arr * 2` directly without writing `for` loops.

**Key Functions to Write in Exam:**
- Creation: `np.array([1, 2, 3])`, `np.zeros((2, 3))`, `np.ones((2, 2))`, `np.arange(0, 10, 2)`, `np.linspace(0, 1, 5)`.
- Attributes: `.shape`, `.ndim`, `.size`, `.dtype`.
- Operations: `.reshape()`, `.sum()`, `.mean()`, `.std()`, matrix multiplication `A @ B`.

---

## 2. Pandas (`pandas_basics.py`)
**Definition:** Pandas is an open-source data analysis and manipulation library built on top of NumPy, ideal for structured/tabular data.

**Core Data Structures:**
1. **`Series` (1D):** A one-dimensional labeled array (like a single column in Excel).
2. **`DataFrame` (2D):** A two-dimensional labeled table with rows and columns (like a spreadsheet or SQL table).

**Common Operations:**
- Load/Save CSV: `pd.read_csv("file.csv")`, `df.to_csv("out.csv")`.
- Inspect data: `df.head()`, `df.tail()`, `df.info()`, `df.describe()`.
- Filter & Group: `df[df["Marks"] > 80]`, `df.groupby("Department").mean()`.

---

## 3. Matplotlib (`matplotlib_basics.py`)
**Definition:** Matplotlib is Python's primary 2D (and basic 3D) data visualization library used to produce publication-quality graphs and charts via `import matplotlib.pyplot as plt`.

**Common Plot Types:**
- `plt.plot(x, y)` — Line chart (trends over time).
- `plt.bar(x, y)` — Bar chart (comparing categories).
- `plt.scatter(x, y)` — Scatter plot (correlation between two variables).
- `plt.hist(data)` — Histogram (frequency distribution).
- `plt.pie(sizes, labels=labels)` — Pie chart (percentage share).
- Labels & Display: `plt.title()`, `plt.xlabel()`, `plt.ylabel()`, `plt.legend()`, `plt.show()`.

---

## 4. SciPy & SymPy (`scipy_and_sympy.py`)
- **SciPy (Scientific Python):** Built on NumPy; provides high-level numerical algorithms for **integration** (`scipy.integrate.quad`), **optimization** (`scipy.optimize`), **linear algebra** (`scipy.linalg.solve`), **interpolation**, and **statistics** (`scipy.stats`).
- **SymPy (Symbolic Python):** A Computer Algebra System (CAS) for **symbolic mathematics**. Unlike NumPy/SciPy (which give decimal approximations), SymPy gives **exact symbolic results**:
  - Define symbol: `x = sp.Symbol('x')`
  - Derivative: `sp.diff(x**3, x)` -> `3*x**2`
  - Integral: `sp.integrate(x**2, x)` -> `x**3/3`
  - Solve equation: `sp.solve(x**2 - 5*x + 6, x)` -> `[2, 3]`

---

## 5. Other Popular Scientific Packages *(Good for "etc." in Exam!)*
- **Scikit-learn:** Machine learning (classification, regression, clustering).
- **Statsmodels:** Statistical modeling and hypothesis testing.
- **Seaborn:** High-level statistical visualization built on Matplotlib.
