# ==========================================================
# UNIT 3: Inheritance (Single, Multilevel, Multiple) & Method Overriding
# ==========================================================
# Inheritance allows a Child class (subclass) to reuse properties and methods
# of a Parent class (superclass).

# 1. SINGLE INHERITANCE (One Parent -> One Child)
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name} makes a sound")

class Dog(Animal):  # Dog inherits from Animal
    # METHOD OVERRIDING: Child redefines a method that already exists in Parent
    def speak(self):
        super().speak()  # super() calls the Parent's version if needed
        print(f"{self.name} barks: Woof!")

print("--- 1. Single Inheritance & Method Overriding ---")
d = Dog("Bruno")
d.speak()


# 2. MULTILEVEL INHERITANCE (Grandparent -> Parent -> Child)
class Grandparent:
    def house(self):
        print("Grandparent's house")

class Parent(Grandparent):
    def car(self):
        print("Parent's car")

class Child(Parent):
    def laptop(self):
        print("Child's laptop")

print("\n--- 2. Multilevel Inheritance ---")
c = Child()
c.house()
c.car()
c.laptop()


# 3. MULTIPLE INHERITANCE (Child inherits from TWO or more Parents)
class Father:
    def skill_math(self):
        print("Father: Good at Math")

class Mother:
    def skill_art(self):
        print("Mother: Good at Art")

class Kid(Father, Mother):  # Inherits both Father and Mother
    def skill_code(self):
        print("Kid: Good at Python")

print("\n--- 3. Multiple Inheritance ---")
k = Kid()
k.skill_math()
k.skill_art()
k.skill_code()
# MRO (Method Resolution Order): order Python searches for methods -> Kid -> Father -> Mother -> object
print("MRO of Kid:", [cls.__name__ for cls in Kid.__mro__])
