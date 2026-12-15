# Unit 3: Python with Class & Object (OOP) — Exam Theory & Revision Notes

> **Syllabus:** Concept of Object Oriented Programming, Classes and Objects, Constructor (`__init__`), Instance variables and methods, Class variables and methods, Single inheritance, Multilevel inheritance, Multiple inheritance, Polymorphism, Encapsulation, Method overriding.

---

## 1. Concept of Object-Oriented Programming (OOP)
**Definition:** OOP is a programming paradigm that organizes software design around **objects** (combining data/attributes and behavior/methods) rather than standalone functions and logic.

**Advantages of OOP over Procedural Programming:**
- Models real-world entities naturally (e.g., Student, BankAccount, Car).
- **Code Reusability** through inheritance.
- **Data Security** through encapsulation.
- Easier to maintain, scale, and debug large projects.

**Four Pillars of OOP:** Inheritance, Polymorphism, Encapsulation, and Abstraction.

---

## 2. Classes, Objects & Constructor (`__init__`) (`classes_objects_constructor.py`)
- **Class:** A logical blueprint or template that defines attributes (variables) and behaviors (methods). Occupies no memory for objects until instantiated.
- **Object:** A real-world **instance** of a class that has actual state and occupies memory (e.g., `s1 = Student("Darsheel", 92)`).
- **`self` keyword:** Refers to the current object instance calling the method so Python knows which object's variables to access.
- **Constructor (`__init__`):** A special dunder (double-underscore) method that runs **automatically** whenever a new object is created. Its main purpose is to initialize the object's instance variables.

### Instance Variables/Methods vs Class Variables/Methods *(Exam Comparison)*
| Feature | Instance Variable / Method | Class Variable / Method |
| :--- | :--- | :--- |
| Scope | Separate copy for **each object** | **Shared** across all objects of the class |
| Defined using | `self.var` inside `__init__` or methods | Directly inside the class body |
| Method decorator | None (takes `self`) | `@classmethod` (takes `cls`) |
| Static Method | `@staticmethod` — utility method inside class; takes neither `self` nor `cls` |

---

## 3. Inheritance & Its Types (`inheritance_and_overriding.py`)
**Definition:** Inheritance is the mechanism by which a **child class (subclass / derived class)** acquires the properties and methods of a **parent class (superclass / base class)**, enabling code reuse.

1. **Single Inheritance:** One child class inherits from one parent class.
   - `Parent -> Child` (e.g., `Animal -> Dog`).
2. **Multilevel Inheritance:** A chain of inheritance across generations.
   - `Grandparent -> Parent -> Child`.
3. **Multiple Inheritance:** One child class inherits from **two or more** parent classes simultaneously.
   - `Father, Mother -> Kid` (`class Kid(Father, Mother):`).
   - Python resolves conflicts in multiple inheritance using **MRO (Method Resolution Order)** (left-to-right depth-first search, C3 linearization), viewable via `ClassName.__mro__`.

*(Also note: **`super()`** is used inside a child class to call methods or the constructor `__init__` of its parent class.)*

---

## 4. Method Overriding & Polymorphism (`polymorphism_and_encapsulation.py`)
- **Method Overriding:** When a child class defines a method with the **exact same name and parameters** as a method in its parent class, replacing/extending the parent's behavior at runtime (runtime polymorphism).
- **Polymorphism ("Many Forms"):** The ability of the same function name, method name, or operator to behave differently depending on the object/data type.
  - *Examples in Python:*
    1. Built-in `len()` works on strings, lists, and dictionaries.
    2. Different classes (`Circle`, `Rectangle`) both having an `area()` method.
    3. **Operator Overloading:** Same `+` operator adds numbers, concatenates strings, or adds custom objects via `__add__`.
    4. **Method Overriding** in inheritance.

---

## 5. Encapsulation (and Abstraction)
- **Encapsulation:** Wrapping data (variables) and code (methods) together into a single unit (class) and **restricting direct access** to sensitive internal data.
  - **Access Modifiers in Python:**
    - **Public (`self.name`):** Accessible everywhere.
    - **Protected (`self._branch`):** Single underscore convention; meant for internal class and subclasses.
    - **Private (`self.__balance`):** Double underscore triggers **name mangling** (`_ClassName__balance`), preventing direct accidental access (`obj.__balance` fails); accessed safely via getter/setter methods.
- **Abstraction:** Showing only essential features to the user while hiding complex internal implementation details (in Python, achieved via `abc` module / `ABC` abstract base classes).
