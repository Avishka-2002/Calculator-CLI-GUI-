# filepath: calculator-gui/src/Calculator.py
# Declare a list to store calculation history
calculation_history = []

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

def power(a, b):
    return a ** b

def remainder(a, b):
    return a % b

def history():
    if len(calculation_history) == 0:
        print("No past calculations to show")
    else:
        for calc in calculation_history:
            print(calc)

def select_op(choice):
    if choice == '#':
        return -1
    elif choice == '$':
        return 0
    elif choice == '?':
        history()
        return 0
    elif choice in ('+', '-', '*', '/', '^', '%'):
        while True:
            num1s = str(input("Enter first number: "))
            if num1s.endswith('$'):
                return 0
            if num1s.endswith('#'):
                return -1

            try:
                num1 = float(num1s)
                break
            except:
                print("Not a valid number, please enter again")
                continue

        while True:
            num2s = str(input("Enter second number: "))
            if num2s.endswith('$'):
                return 0
            if num2s.endswith('#'):
                return -1
            try:
                num2 = float(num2s)
                break
            except:
                print("Not a valid number, please enter again")
                continue

        # Perform calculation
        try:
            # Calculate result based on operation
            if choice == '+':
                result = add(num1, num2)
            elif choice == '-':
                result = subtract(num1, num2)
            elif choice == '*':
                result = multiply(num1, num2)
            elif choice == '/':
                result = divide(num1, num2)
            elif choice == '^':
                result = power(num1, num2)
            elif choice == '%':
                result = remainder(num1, num2)

            # SUCCESS: Create result string, print it, and add to history
            last_calculation = "{0} {1} {2} = {3}".format(num1, choice, num2, result)
            print(last_calculation)
            calculation_history.append(last_calculation)

        except ZeroDivisionError as e:
            # FAILURE: Print error AND add to history with None result
            print(str(e))
            last_calculation = "{0} {1} {2} = None".format(num1, choice, num2)
            print(last_calculation)
            calculation_history.append(last_calculation)  # ADD TO HISTORY
        except Exception as e:
            print("Something Went Wrong")

    else:
        print("Unrecognized operation")