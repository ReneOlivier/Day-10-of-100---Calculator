# Day 10 - Calculator

## Project Overview
A simple command-line calculator application built in Python for the **100 Days of Code** challenge. The calculator performs basic arithmetic operations including addition, subtraction, multiplication, and division with error handling for edge cases.

## Features
- ✅ Four basic arithmetic operations (add, subtract, multiply, divide)
- ✅ Division by zero error handling
- ✅ Input validation for operation selection
- ✅ Clean, modular function design

## How to Run
```bash
python "Day 10 of 100 - Calculator.py"
```

Follow the on-screen prompts to:
1. Enter the first number
2. Enter the second number
3. Select an operation (multiply, divide, add, subtract)

## Skills Learned

### Core Python Concepts
- **Functions**: Defining and calling functions with parameters and return values
- **User Input Handling**: Using `input()` to capture and process user data
- **Type Conversion**: Converting string input to float for numerical operations
- **Conditional Logic**: Using if/elif/else statements to control program flow
- **String Methods**: `.strip()` and `.lower()` for input cleaning and normalization

### Programming Principles
- **Error Handling**: Implementing basic validation (division by zero check)
- **Code Organization**: Separating functionality into distinct functions for maintainability
- **User Experience**: Creating clear prompts and formatted output messages
- **String Formatting**: Using f-strings for dynamic output messages

### Best Practices
- Writing single-responsibility functions
- Adding comments to explain code logic
- Using meaningful variable and function names
- Creating readable and maintainable code structure

## Example Usage
```
First number: 10
Second number: 5
Choose an operation (multiply, divide, add, subtract): add
The result of adding 10.0 and 5.0 is: 15.0
```

## Future Enhancements
- Allow continuous calculations without restarting
- Add more operations (power, modulo, square root, etc.)
- Implement calculation history
- Add graphical user interface (GUI)
- Support for complex numbers
