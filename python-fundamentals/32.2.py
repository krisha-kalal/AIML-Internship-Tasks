# creating a class
class Cat:
    msg = "a cat meows"
# creating an object from class
c = Cat()
print(c.msg)

# self parameter and __init__ method
class Car:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year
    def display(self):
        print(f"car: {self.brand}, year: {self.year}")
car = Car("toyota", 2020)
car.display()

# polymorphism
class Animal:
    def speak(self):
        pass
class Dog(Animal):
    def speak(self):
        return "woof!"
class Cat(Animal):
    def speak(self):
        return "meow!"
d = Dog()
c = Cat()
print(c.speak())

# encapsulation
class BankAccount:
    def __init__(self, bal):
        self.__bal = bal
    def deposit(self, amt):
        if(amt>0):
            self.__bal += amt
    def get_balance(self):
        return self.__bal
acc = BankAccount(100)
acc.deposit(50)
print(acc.get_balance())  # Output: 150
# print(acc.__bal) # error cause __bal is private   

# single inheritance
class Animal:
    def speak(self):
        print("all animals make a sound")
class Dog(Animal):
    def bark(self):
        print("dog barks")
d = Dog()
d.speak()
d.bark()

# multiple inheritance
class A:
    def a(self):
        print("This is parent class A")
class B:
    def b(self):
        print("This is parent class B")
class C(A,B):
    def c(self):
        print("This is childclass C")
c = C()
c.a()
c.b()  
c.c()

# multilevel inheritance
class A:
    def a(self):
        print("Grandparent A")
class B(A):
    def b(self):
        print("Parent B")
class C(B):
    def c(self):
        print("Child C")
c = C()
c.a()
c.b()
c.c()

# hierarchical inheritance
class A:
    def a(self):
        print("Parent class A")
class B(A):
    def b(self):
        print("Sub class B")
class C(A):
    def c(self):
        print("Sub class C")
c1 = B()
c2 = C()
c1.a()
c1.b()
c2.a()
c2.c()

# abstraction
from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def speak(self):
        pass
class Dog(Animal):
    def speak(self):
        return "woof!"
d = Dog()
print(d.speak())