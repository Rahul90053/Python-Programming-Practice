
"""A function is a block of code that does something. You can define your own
functions to organize your code and reuse it. Functions help make your code
cleaner and more efficient."""

# Defining a function
def greet(name):
    return f"Hello, {name}!"
# Calling the function
message = greet("Alice")
print(message)
# Example of printing the result of a function call
print("Greeting Message:", greet("Bob"))
# Example of defining and calling a function with multiple parameters
def add(a, b):
    return a + b
sum_result = add(5, 3)
print("Sum Result:", sum_result)    
# Example of printing the result of adding two numbers using the function
print("Adding 10 and 20 gives:", add(10, 20))
# Example of defining and calling a function with default parameters
def multiply(a, b=2):
    return a * b
product_result = multiply(5)
print("Product Result with default b=2:", product_result)
# Example of printing the result of multiplying two numbers using the function
print("Multiplying 4 and 3 gives:", multiply(4, 3))
# Example of defining and calling a function that returns multiple values
def get_name_and_age():
    name = "Charlie"
    age = 30
    return name, age    
name, age = get_name_and_age()
print("Name and Age:", name, age)
# Example of printing the name and age returned by the function 
print("Name:", name)
print("Age:", age)
# Example of defining and calling a recursive function
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1) 
fact_result = factorial(5)
print("Factorial Result of 5:", fact_result)
# Example of printing the factorial of a number using the function
print("Factorial of 6 is:", factorial(6))
# Example of defining and calling a lambda function
square = lambda x: x * x
square_result = square(4)
print("Square Result of 4:", square_result)
# Example of printing the square of a number using the lambda function
print("Square of 7 is:", square(7))
# Example of defining and calling a function with variable-length arguments
def concatenate(*args):
    result = ""
    for string in args:
        result += string
    return result
concat_result = concatenate("Hello, ", "world", "!")
print("Concatenated String:", concat_result)    
# Example of printing the concatenated string using the function
print("Concatenation of 'Python', ' is', ' fun!':", concatenate("Python", " is", " fun!"))
# Note: Functions can be defined with various types of parameters and can return different types of values
"""A function is a block of code that does something. You can define your own
functions to organize your code and reuse it. Functions help make your code 
cleaner and more efficient."""