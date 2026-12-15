# ==========================================================
# UNIT 3: Classes, Objects, Constructor (__init__), Variables & Methods
# ==========================================================
# OOP = Object Oriented Programming (organizing code around real-world objects).
# Class = Blueprint / template (e.g., "Car" design).
# Object = Actual thing created from the class (e.g., "my_car").

class Student:
    # CLASS VARIABLE (shared by ALL objects of this class)
    college_name = "ABC Engineering College"

    # CONSTRUCTOR (__init__) - runs automatically when a new object is created
    def __init__(self, name, marks):
        # INSTANCE VARIABLES (unique for each object, attached to 'self')
        self.name = name
        self.marks = marks

    # INSTANCE METHOD (works with object's own data via 'self')
    def display(self):
        print(f"Name: {self.name}, Marks: {self.marks}, College: {Student.college_name}")

    # CLASS METHOD (works with the class itself via 'cls')
    @classmethod
    def change_college(cls, new_name):
        cls.college_name = new_name

    # STATIC METHOD (helper function inside class; needs neither self nor cls)
    @staticmethod
    def is_pass(marks):
        return marks >= 40


# Creating Objects (Instantiation)
s1 = Student("Darsheel", 92)
s2 = Student("Rohan", 35)

s1.display()
s2.display()

# Updating class variable via class method (affects all objects)
Student.change_college("XYZ Institute of Tech")
s1.display()
s2.display()

print("Did Rohan pass?", Student.is_pass(s2.marks))
