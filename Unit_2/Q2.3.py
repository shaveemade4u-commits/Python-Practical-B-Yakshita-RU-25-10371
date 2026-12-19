# Name: B Yakshita
# ERP Number: RU-25-10371
# Unit: 2
# Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculate(choice, value1, value2=None):
    if choice == "1":
        return value1 + value2
    elif choice == "2":
        return value1 - value2
    elif choice == "3":
        return value1 * value2
    elif choice == "4":
        return value1 / value2
    elif choice == "5":
        return value1 ** value2
    elif choice == "6":
        if value1 < 0:
            raise NegativeSqrtError("Cannot find real square root of a negative number.")
        return math.sqrt(value1)
    elif choice == "7":
        return math.log(value1)
    elif choice == "8":
        return math.sin(math.radians(value1))
    elif choice == "9":
        return math.cos(math.radians(value1))
    elif choice == "10":
        return math.tan(math.radians(value1))
    else:
        raise ValueError("Invalid operation choice.")

while True:
    print("\n--- SCIENTIFIC CALCULATOR ---")
    print("1.Add 2.Subtract 3.Multiply 4.Divide 5.Power")
    print("6.Square root 7.Natural log 8.Sin 9.Cos 10.Tan 0.Exit")
    choice = input("Choose operation: ")
    if choice == "0":
        break

    try:
        a = float(input("Enter first value: "))
        if choice in ["1", "2", "3", "4", "5"]:
            b = float(input("Enter second value: "))
            result = calculate(choice, a, b)
        else:
            result = calculate(choice, a)
    except ValueError as error:
        print("Value error:", error)
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except OverflowError:
        print("Error: Result is too large.")
    except NegativeSqrtError as error:
        print("Calculation error:", error)
    except (OSError, Exception) as error:
        print("Unexpected calculation error:", error)
    else:
        print("Result:", result)
        history.append((choice, a, result))
    finally:
        print("Audit status: Calculation attempt completed.")

print("\nValid calculation history:")
for item in history:
    print(item)
