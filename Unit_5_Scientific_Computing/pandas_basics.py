# ==========================================================
# UNIT 5: Pandas (Data Analysis & Manipulation)
# ==========================================================
# Pandas provides two main data structures:
# 1. Series    -> 1D labeled array (like a single column in Excel)
# 2. DataFrame -> 2D labeled table with rows & columns (like an Excel sheet / SQL table)

try:
    import pandas as pd

    # 1. Creating a Series
    marks = pd.Series([85, 92, 78], index=["Math", "Python", "Physics"])
    print("--- Pandas Series ---")
    print(marks)

    # 2. Creating a DataFrame from a Dictionary
    data = {
        "Name": ["Darsheel", "Rohan", "Priya", "Aman"],
        "Age": [19, 20, 19, 21],
        "Marks": [92, 78, 88, 65]
    }
    df = pd.DataFrame(data)
    print("\n--- DataFrame ---")
    print(df)

    # 3. Common DataFrame Operations (Very important for exams!)
    print("\nFirst 2 rows (head):\n", df.head(2))
    print("\nSummary statistics (describe):\n", df.describe())
    print("\nFilter Marks > 80:\n", df[df["Marks"] > 80])

    # Adding a new column
    df["Passed"] = df["Marks"] >= 40
    print("\nWith Passed column:\n", df)

    # Reading/Writing CSV (syntax for exams):
    # df = pd.read_csv("students.csv")
    # df.to_csv("output.csv", index=False)

except ImportError:
    print("Pandas is not installed on this system right now.")
    print("Install it using: pip install pandas")
    print("Review the code & notes_unit5_scientific_computing.md for exam examples!")
