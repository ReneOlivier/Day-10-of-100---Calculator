# Day 10 of 100 - Calculator

print("Welcome to the simple calculator!")

# define the four basic functions: multiply, divide, add, and subtract
def multiply(x, y):
    return x * y


def divide(x, y):
    if x == 0 or y == 0:
        return "Error: Division by zero is undefined."
    return x / y


def add(x, y):
    return x + y


def subtract(x, y):
    return x - y


# define our calculator function that takes user input and performs the chosen operation
def calculator():
    x = float(input("First number: "))
    y = float(input("Second number: "))
    operation = input("Choose an operation (multiply, divide, add, subtract): ").strip().lower()
    if operation == "multiply":
        result = multiply(x, y)
    elif operation == "divide":
        result = divide(x, y)
    elif operation == "add":
        result = add(x, y)
    elif operation == "subtract":
        result = subtract(x, y)
    else:
        return "Invalid operation. Please choose from multiply, divide, add, or subtract."
    
    return f"The result of {operation}ing {x} and {y} is: {result}"

# run the calculator function
print(calculator())