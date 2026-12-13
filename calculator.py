# Simple Calculator - practising functions and if/elif

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: you cannot divide by zero"
    return a / b

def power(a, b):
    return a ** b

print("Simple Calculator")
a = float(input("First number: "))
operation = input("Choose + - * / ^ : ")
b = float(input("Second number: "))

if operation == "+":
    print("Answer:", add(a, b))
elif operation == "-":
    print("Answer:", subtract(a, b))
elif operation == "*":
    print("Answer:", multiply(a, b))
elif operation == "/":
    print("Answer:", divide(a, b))
elif operation == "^":
    print("Answer:", power(a, b))
else:
    print("Invalid operation")
