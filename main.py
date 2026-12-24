import calculator

#Functions used in CLI
def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please input a number.")


def get_operation (prompt):
   # make sure valid operations are listed in lowercase.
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
    "%": "%",
    "square root":"sqrt",
    "sqrt": "sqrt"

   }
    while True:
        operation  = input(prompt).strip().lower()
        if operation in valid_operations:
             return valid_operations[operation]
        print("Invalid input. Please input valid operation")

def should_quit(prompt):
    stop = input(prompt).lower().strip(' ')
    return stop == "q"

# Calculator CLI

operations ={
        "+": calculator.add,
        "-": calculator.subtract,
        "*": calculator.multiply,
        "/": calculator.divide,
        "%": calculator.modulo,
        "**":calculator.power,
        "sqrt": calculator.square_root
 }

def main():
    while True:
        operation = get_operation("Operation: ")
        a = get_number("Enter first number: ")
        if operation == "sqrt":
            try:
                result = calculator.square_root(a)
                print(result)
            except ValueError:
                print ("Cannot calculate Imaginary roots, please enter a non-negative number.")
        else:
            b = get_number("Enter second number: ")
            try:
                result = operations[operation](a,b)
                print(result)
            except ZeroDivisionError:
                print("Cannot divide by zero")
        if should_quit("q to quit or other input to continue: "):
            break
if __name__ == "__main__":
    main()
