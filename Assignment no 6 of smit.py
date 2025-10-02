# question no 1
# Write a Python program to create a class representing a Circle. Include methods to calculate its area and perimeter.
class circle ():
    def __init__(self,radius):
        self.radius=radius
    def area (self):
        return 3.141*self.radius**2 
    def perimeter (self):
        return 2*3.141*self.radius
r=float(input("enter the radius:"))
a=circle(r) 
print(a.area())
print(a.perimeter())

# QUESTION NO 2
# Write a Python program to create a person class. Include attributes like name, country and date of birth. Implement a method to determine the person's age.
from datetime import date

class Person:
    def __init__(self, name, country, birth_year):
        self.name = name
        self.country = country
        self.birth_year = birth_year

    def age(self):
        current_year = date.today().year
        return current_year - self.birth_year


# Example usage
name = input("Enter name: ")
country = input("Enter country: ")
birth_year = int(input("Enter birth year: "))

person1 = Person(name, country, birth_year)

print("Name:", person1.name)
print("Country:", person1.country)
print("Age:", person1.age())


# QUESTION NO 3
# Write a Python program to create a calculator class. Include methods for basic arithmetic operations.
class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b != 0:
            return a / b
        else:
            return "Error! Division by zero."


# Example usage
calc = Calculator()

x = float(input("Enter first number: "))
y = float(input("Enter second number: "))

print("Addition:", calc.add(x, y))
print("Subtraction:", calc.subtract(x, y))
print("Multiplication:", calc.multiply(x, y))
print("Division:", calc.divide(x, y))
