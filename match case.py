'''
def calculate(op, a, b):
    
    match op:
        case '+':
            return a + b
        case '-':
            return a - b
        case '*':
            return a * b
        case '/':
            if b == 0:
                return "Error: Division by zero"
            return a / b
        case _:
            return "Error: Unsupported operator"

op = input("please enter the operator (+, -, *, /): ")
a = int(input("please enter the first number: "))
b = int(input("please enter the second number: "))

result = calculate(op, a, b)
print(f"calculate({op}, {a}, {b}) = {result}")
'''
'''
def parse_command(cmd):
    parts = cmd.split()
    match parts:
        case ["quit"]:
            return "Goodbye!"
        case ["hello"]:
            return "Hello! How can I help?"
        case ["add", x, y]:
            return int(x) + int(y)
        case ["multiply", x, y]:
            return int(x) * int(y)
        case _:
            return "Unknown command"
            '''
