import operator

def get_calculator():
    ops = {
        "+": operator.add,
        "-": operator.sub,
        "*": operator.mul,
        "/": operator.truediv
    }
    
    try:
        n1 = float(input("First number: "))
        n2 = float(input("Second number: "))
        n3 = float(input("Third number: "))
        
        op1 = input("First operator (+, -, *, /): ")
        op2 = input("Second operator (+, -, *, /): ")

        if op1 not in ops or op2 not in ops:
            print("Invalid operator selected.")
            return

        step1 = ops[op1](n1, n2)
        
        if op2 == "/" and n3 == 0:
            print("Error: Division by zero is undefined.")
        else:
            result = ops[op2](step1, n3)
            print(f"Result: {result}")

    except ValueError:
        print("Error: Please enter valid numbers.")
    except ZeroDivisionError:
        print("Error: Division by zero occurred in the first step.")

if __name__ == "__main__":
    get_calculator()
