# ==========================================================
# UNIT 2: Lists and Tuples
# ==========================================================

# 1. LISTS -> Ordered, Mutable (changeable), Allows duplicates, uses [ ]
nums = [10, 20, 30, 40, 50]
print("Original list:", nums)

# Indexing & Slicing: list[start:stop:step]
print("First item:", nums[0], "| Last item:", nums[-1])
print("Slice [1:4]:", nums[1:4])   # [20, 30, 40]
print("Reverse [::-1]:", nums[::-1])

# Common List Methods (modify in place):
nums.append(60)        # adds at end
nums.insert(1, 15)     # inserts 15 at index 1
nums.remove(30)        # removes first occurrence of 30
popped = nums.pop()    # removes and returns last item
nums.sort()            # sorts ascending
print("After methods:", nums, "| Popped:", popped)

# List Comprehension (short way to create lists):
squares = [x ** 2 for x in range(1, 6)]
evens = [x for x in range(1, 11) if x % 2 == 0]
print("Squares:", squares, "| Evens:", evens)


# 2. TUPLES -> Ordered, Immutable (CANNOT change), Allows duplicates, uses ( )
t = (10, 20, 30, 20)
print("\nTuple:", t)
print("Count of 20:", t.count(20), "| Index of 30:", t.index(30))

# Single-item tuple MUST have a trailing comma!
single_not_tuple = (5)    # int
single_tuple = (5,)       # tuple
print("Types:", type(single_not_tuple), type(single_tuple))

# Tuple unpacking:
a, b, c, d = t
print("Unpacked:", a, b, c, d)

# Note: Trying t[0] = 99 raises TypeError because tuples are immutable!
