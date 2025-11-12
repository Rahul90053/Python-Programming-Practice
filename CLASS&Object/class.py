
"""In Python, you can create your own types using classes. A class is like a blueprint
for creating objects. An object is an instance of a class. Classes allow you to group
related data and functions together."""

# Example of defining a simple class
class Dog:
    # Constructor method to initialize the object's attributes
    def __init__(self, name, age):
        self.name = name  # Attribute to store the dog's name
        self.age = age    # Attribute to store the dog's age

    # Method to make the dog bark
    def bark(self):
        return f"{self.name} says Woof!"    
# Creating an instance of the Dog class
my_dog = Dog("Buddy", 3)
# Calling the bark method on the Dog instance
print(my_dog.bark())

# Example of creating another instance of the Dog class 
another_dog = Dog("Max", 5)

# Calling the bark method on the new Dog instance                               
print(another_dog.bark())

# Example of accessing the attributes of the Dog instances
print(f"{my_dog.name} is {my_dog.age} years old.")
print(f"{another_dog.name} is {another_dog.age} years old.")

# Note: Classes can have multiple methods and attributes to represent complex data and behavior
        