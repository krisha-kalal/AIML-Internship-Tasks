# Functions, Classes, Objects, Decorators and Modules in Python

## Function

A function is a reusable block of code designed to perform a specific task, taking input through arguments and sending output back through a return value. To define a function, *def* keyword is used. They help organize programs into smaller, manageable pieces and prevent code repetition.

### Parameters and arguments, return value

Parameters are the variables listed inside the parentheses in the function definition (like name), while arguments are the actual values passed into the function when it is called (like "abc").

The result a function sends back to the caller using return statement. Executing return immediately exits the function. If no value is returned, functions typically return a default or empty value such as "None".

All of this comes under a user-defined function

### Lambda function

They are called as anonymous function that are defined without a name. Anonymous functions are defined using the lambda keyword. To require a nameless function for a short period of time. In Python, we generally use it as an argument to a higher-order function (a function that takes in other functions as arguments).

## Class

A class is a blueprint for creating objects. It encapsulates data and functions (methods) that operate on that data. Classes help in organizing code, promoting reusability, and implementing real-world entities in programming.

## Object

An object is an instance of a class. While a class defines a blueprint, an object represents a specific realization of that blueprint. Objects store data (attributes) and behaviors (methods) defined by the class. Each object can have different values for its attributes, making them unique instances of a class.

### Understanding __init__ method and self parameter

- The __init__ method is a special method in Python classes. It is called a constructor because it gets executed when an object is created. It initializes the attributes of the object, ensuring that each instance starts with its own unique data.

- The self parameter represents the instance of the class. It is used to access attributes and methods of the class within the class itself. Every method in a class must have self as its first parameter to access instance attributes.

### Polymorphism

Polymorphism allows methods in different classes to have the same name but different implementations. It enables code reusability and flexibility in object-oriented programming.

### Encapsulation

Encapsulation is the principle of restricting direct access to some of an object’s components, which helps prevent unintended interference and maintains control over data.

### Inheritance

Inheritance is a key feature of OOP that allows a class (child class) to inherit properties and methods from another class (parent class). This promotes code reuse and hierarchy in object-oriented designs.

#### Types of inheritance

1. **Single Inheritance:** A child class inherits from one parent class.
2. **Multiple Inheritance:** A child class inherits from multiple parent classes.
3. **Multilevel Inheritance:** A child class inherits from another child class.
4. **Hierarchical Inheritance:** Multiple child classes inherit from a single parent class.

### Interface for Abstraction

Unlike Java, Python does not have a built-in interface keyword. However, we can implement interfaces using abstract base classes (ABCs). Interfaces define methods that must be implemented by any derived class.

## Decorator

Decorators are flexible way to modify or extend behavior of functions or methods, without changing their actual code. It is essentially a function that takes another function as an argument and returns a new function with enhanced functionality. 

They are often used in scenarios such as logging, authentication and memoization, allowing us to add additional functionality to existing functions or methods in a clean, reusable way.

### Decorators with parameters

Decorators often need to work with functions that have arguments. We use *args and **kwargs so our wrapper can accept any number of arguments.

## Module

A module is simply a Python file with a *.py* extension that can be imported inside another Python program. The name of the Python file becomes the module name. A module contains: 
1. definitions and implementation of classes
2. variables
3. functions that can be used inside another program
- **Types:** Built-in modules like math, os, random, user-defined like .py files, and third-party modules like numpy, pandas installed via pip.
- **Importing:** We use import module_name (access via module_name.item), from module_name import item, or import module_name as alias.

### Package

A package is a directory of related modules (and optional sub-packages) that groups code for larger projects or sharing. A traditional package directory includes an __init__.py file so Python treats it as a package.
- **Importing from a package:** We use dot notation, such as from utils import string_operations or from utils.math_operations import multiply.

### Virtual Environment

A virtual environment is an isolated directory with its own Python interpreter and site-packages folder. It lets Project A use one library version while Project B uses another without breaking either setup.
- **Create:** python -m venv .venv
- **Activate:** .venv\Scripts\activate on Windows
- **Deactivate:** deactivate

---

*Notes | Day 32*