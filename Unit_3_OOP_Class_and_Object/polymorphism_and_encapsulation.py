# ==========================================================
# UNIT 3: Polymorphism, Encapsulation & Abstraction
# ==========================================================

# 1. POLYMORPHISM ("many forms" - same function/method name behaves differently)
# A) Built-in polymorphism: len() works on strings, lists, and dictionaries!
print("len('Python'):", len("Python"))
print("len([1, 2, 3]):", len([1, 2, 3]))

# B) Polymorphism with classes (same method name 'area()' on different shapes)
class Circle:
    def __init__(self, r):
        self.r = r
    def area(self):
        return 3.14 * self.r * self.r

class Rectangle:
    def __init__(self, w, h):
        self.w = w
        self.h = h
    def area(self):
        return self.w * self.h

for shape in (Circle(5), Rectangle(4, 6)):
    print("Area:", shape.area())

# C) Operator Overloading (+ works on ints, strings, or custom objects via __add__)
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y
    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)
    def __str__(self):
        return f"Point({self.x}, {self.y})"

print("Adding two Points:", Point(1, 2) + Point(3, 4))


# 2. ENCAPSULATION (Hiding internal data & protecting it from direct modification)
# - Public:    self.name      (accessible everywhere)
# - Protected: self._branch   (convention: internal use / subclasses)
# - Private:   self.__balance (name-mangled: cannot access directly as obj.__balance)
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner          # public
        self.__balance = balance    # private

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):          # getter method to read private data safely
        return self.__balance

acc = BankAccount("Darsheel", 1000)
acc.deposit(500)
print("\nOwner:", acc.owner, "| Balance:", acc.get_balance())
# print(acc.__balance) -> AttributeError! (Protected by encapsulation)
