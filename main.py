import calculator

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please input a number.")


def get_operation (prompt):
   
    valid_operations = { 
    "add": "+",
    "+": "+",
    "subtract": "-",
    "-": "-",
    "multiply": "*",
    "*": "*",
    "divide": "/",
    "/": "/",
   }
    while True:
        operation  = input(prompt).lower()
        if operation in valid_operations:
             return valid_operations[operation]
        print("Invalid input. Please input valid operation")
    

# Deetermines Inputs and their validity


      
operation = get_operation("Operation: ")
a = get_number("Enter first number: ")
b = get_number("Enter second number: ")





if(operation == "+"):
    print(calculator.add(a,b))
elif (operation == "-"):
    print(calculator.subtract(a,b))
elif (operation == "/"):
    try:
        print(calculator.divide(a,b))
    except ZeroDivisionError:
        print("Cannot divide by zero")
elif (operation == "*"):
    print(calculator.multiply(a,b))
else:
    print("Operation Error") 
