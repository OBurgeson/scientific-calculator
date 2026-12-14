import calculator
import operator

#Functions used in CLI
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
    "**": "**",
    "^": "**",
    "power": "**",
    "modulo": "%",
    "remainder": "%",
    "%": "%"
   }
    while True:
        operation  = input(prompt).lower()
        if operation in valid_operations:
             return valid_operations[operation]
        print("Invalid input. Please input valid operation")

def should_quit(prompt):
    stop = input(prompt).lower()
    return stop == "q"

# Calculator CLI

operations ={
        "+": calculator.add,
        "-": calculator.subtract,
        "*": calculator.multiply,
        "/": calculator.divide,
        "%": calculator.modulo,
        "**":calculator.power
 }

while True:
    operation = get_operation("Operation: ")
    a = get_number("Enter first number: ")
    b = get_number("Enter second number: ")

    try:
        result = operations[operation](a,b)
        print(result)
    except ZeroDivisionError:
        print("Cannot divde by zero")
    if should_quit("q to quit or other input to continue: "):
        break

