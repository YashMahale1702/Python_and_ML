Here’s a **concise OOP (Object-Oriented Programming) Cheatsheet** for Python, covering **key concepts, principles, and code examples**.

---

# **Python OOP Cheatsheet** 🚀

## **1. OOP Principles**

| Principle         | Description                                                          | Example                                  |
| ----------------- | -------------------------------------------------------------------- | ---------------------------------------- |
| **Encapsulation** | Hides implementation details; restricts direct access to attributes. | Private `_var`, `__var`                  |
| **Abstraction**   | Hides complexity; exposes only necessary features.                   | Abstract class & methods                 |
| **Inheritance**   | One class derives attributes and methods from another.               | `class SubClass(ParentClass)`            |
| **Polymorphism**  | Methods behave differently based on the object.                      | Method Overriding & Operator Overloading |

---

## **2. Class & Object**

```python
class Car:
    def __init__(self, brand, model):  # Constructor
        self.brand = brand
        self.model = model

    def info(self):  # Instance method
        return f"{self.brand} {self.model}"

car1 = Car("Tesla", "Model S")  # Object creation
print(car1.info())  # Tesla Model S
```

### **Instance vs. Class vs. Static Methods**

| Method Type         | Defined Using                  | Accesses                   | Use Case                     |
| ------------------- | ------------------------------ | -------------------------- | ---------------------------- |
| **Instance Method** | `def method(self)`             | `self` (object attributes) | Modifies object state        |
| **Class Method**    | `@classmethod def method(cls)` | `cls` (class attributes)   | Works on class, not instance |
| **Static Method**   | `@staticmethod def method()`   | No `self` or `cls`         | Utility functions            |

```python
class MathOps:
    factor = 10  # Class variable

    @classmethod
    def set_factor(cls, value):
        cls.factor = value  # Modifies class variable

    @staticmethod
    def multiply(a, b):
        return a * b  # Utility function
```

---

## **3. Encapsulation (Private & Protected Members)**

```python
class BankAccount:
    def __init__(self, balance):
        self._balance = balance  # Protected attribute
        self.__secret = "Hidden"  # Private attribute

    def get_balance(self):  # Public method
        return self._balance

    def __private_method(self):  # Private method
        print("This is private")

acc = BankAccount(1000)
print(acc.get_balance())  # ✅ 1000
print(acc._balance)  # ✅ Works, but not recommended
print(acc.__secret)  # ❌ AttributeError
```

- `_var`: Protected (convention, accessible but shouldn't be modified)
- `__var`: Private (name mangled, `_ClassName__var`)

---

## **4. Inheritance (Single & Multiple)**

### **Single Inheritance**

```python
class Animal:
    def speak(self):
        return "Animal speaks"

class Dog(Animal):
    def speak(self):  # Method Overriding
        return "Bark"

dog = Dog()
print(dog.speak())  # Bark
```

### **Multiple Inheritance**

```python
class A:
    def method_A(self):
        return "A"

class B:
    def method_B(self):
        return "B"

class C(A, B):  # Inherits from A & B
    pass

obj = C()
print(obj.method_A())  # ✅ A
print(obj.method_B())  # ✅ B
```

---

## **5. Method Resolution Order (MRO) & `super()`**

```python
class A:
    def show(self):
        print("A")

class B(A):
    def show(self):
        super().show()  # Calls parent method
        print("B")

b = B()
b.show()
# Output:
# A
# B
```

- MRO: **`C -> B -> A -> object`** (Depth-first, left-to-right)

---

## **6. Polymorphism**

### **Method Overriding**

```python
class Parent:
    def show(self):
        print("Parent")

class Child(Parent):
    def show(self):  # Overriding method
        print("Child")

Child().show()  # Child
```

### **Operator Overloading**

```python
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __add__(self, other):  # Overloads +
        return Vector(self.x + other.x, self.y + other.y)

v1 = Vector(1, 2)
v2 = Vector(3, 4)
result = v1 + v2  # Uses __add__()
print(result.x, result.y)  # 4 6
```

---

## **7. Abstract Classes & Interfaces (`abc` Module)**

```python
from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def speak(self):  # Must be implemented in child
        pass

class Dog(Animal):
    def speak(self):
        return "Bark"

dog = Dog()
print(dog.speak())  # Bark
```

- **Abstract Class**: Cannot be instantiated
- **Abstract Method**: Must be implemented by subclasses

---

## **8. Properties & Getters/Setters (`@property`)**

```python
class Person:
    def __init__(self, age):
        self._age = age  # Protected

    @property
    def age(self):  # Getter
        return self._age

    @age.setter
    def age(self, value):  # Setter
        if value < 0:
            raise ValueError("Age cannot be negative")
        self._age = value

p = Person(25)
p.age = 30  # ✅ Allowed
print(p.age)  # 30
```

- **`@property`** → Makes a method act like an attribute
- **Getter (`@property`)** → Allows controlled attribute access
- **Setter (`@x.setter`)** → Allows validation before assignment

---

## **9. `__slots__` (Memory Optimization)**

```python
class Car:
    __slots__ = ["brand", "model"]  # Restricts attributes

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

c = Car("Tesla", "Model S")
c.year = 2022  # ❌ AttributeError
```

- **`__slots__`** reduces memory usage by preventing the creation of `__dict__`

---

## **10. Dataclasses (Alternative to Classes)**

```python
from dataclasses import dataclass

@dataclass
class Point:
    x: int
    y: int

p = Point(2, 3)
print(p)  # Point(x=2, y=3)
```

- **Dataclasses** automatically generate `__init__`, `__repr__`, and `__eq__`.

---

## **Summary Table**

| Concept                    | Explanation                                  |
| -------------------------- | -------------------------------------------- |
| **Class**                  | Blueprint for objects                        |
| **Object**                 | Instance of a class                          |
| **Encapsulation**          | Restricts direct access to data              |
| **Abstraction**            | Hides implementation details                 |
| **Inheritance**            | One class acquires properties of another     |
| **Polymorphism**           | Methods behave differently based on context  |
| **Overriding**             | Redefining method in a subclass              |
| **Overloading**            | Using special methods (`__add__`, `__str__`) |
| **Abstract Class**         | Contains at least one abstract method        |
| **Property (`@property`)** | Controls access to attributes                |
| **`__slots__`**            | Restricts instance attributes                |
| **Dataclasses**            | Simpler way to create data objects           |

---

This **OOP Cheatsheet** provides a **quick yet comprehensive** guide to **mastering Python OOP**. 🚀
