# ==========================================================
# UNIT 4: File Handling (Opening, Reading, Writing, Modes & File Pointer)
# ==========================================================
import os

demo_file = os.path.join(os.path.dirname(__file__), "demo_notes.txt")

# FILE MODES (Very important for exam table questions!):
# 'r'  -> Read (default). Error if file doesn't exist.
# 'w'  -> Write. Creates new file OR overwrites existing content.
# 'a'  -> Append. Creates new file OR adds to the end without deleting old data.
# 'x'  -> Exclusive creation. Fails if file already exists.
# 'r+' -> Read and Write (file must exist).
# 'b'  -> Binary mode (e.g., 'rb', 'wb' for images/PDFs).

# 1. Writing & Writelines
with open(demo_file, "w") as f:
    f.write("First line\n")
    f.writelines(["Second line\n", "Third line\n"])

# 2. Appending
with open(demo_file, "a") as f:
    f.write("Fourth line (appended)\n")

# 3. Reading Methods: read(), readline(), readlines()
print("--- read() (whole file as one string) ---")
with open(demo_file, "r") as f:
    print(f.read())

print("--- readline() (one line at a time) ---")
with open(demo_file, "r") as f:
    print("Line 1:", f.readline().strip())
    print("Line 2:", f.readline().strip())

print("--- readlines() (list of all lines) ---")
with open(demo_file, "r") as f:
    lines = f.readlines()
    print(lines)

# 4. File Pointer: tell() and seek()
with open(demo_file, "r") as f:
    print("\nInitial cursor position:", f.tell())
    print("Read 5 chars:", f.read(5))
    print("Cursor now at:", f.tell())
    f.seek(0)  # moves cursor back to the beginning
    print("After seek(0), first 5 chars again:", f.read(5))

# Clean up temporary demo file
os.remove(demo_file)
