import math

def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    if b == 0:
        raise ZeroDivisionError("Cannot Divide by zero. ")
    return a/b

def power(a,b):
    return a**b

def calculator():
    while True:
        print("\n-----PYTHON CALCULATOR-----")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Power")
        print("6. Square root")
        print("7. Exit")
        
        try:
            choice = input("Choose an operation (1-7)")
            
            if choice == "7":
                print("Bye Bye")
                break
            
            if choice not in ["1", "2", "3", "4", "5", "6"]:
                raise ValueError("Invalid Number!")
            
            a = float(input("Enter first number: "))
            if choice == "6":
                if a < 0:
                    raise ValueError("Cannot calculate sqrt of a number below zero!")
                print("Result:", math.sqrt(a))
                continue
            
            b = float(input("Enter 2nd number: "))
            
            if choice == "1":
                result = add(a,b)
            elif choice == "2":
                result = subtract(a,b)
            elif choice == "3":
                result = multiply(a,b)
            elif choice == "4":
                result = divide(a,b)
            elif choice == "5":
                result = power(a,b)
            
            print("Result: ", result)
            
        except ValueError as e:
            print("Input Error",e)
            
        except ZeroDivisionError as e:
            print("Math Error")
            
        except OverflowError as e:
            print("Error: Number is too large!")
            
        except Exception as e:
            print("Unexpected Error:", e)
            
calculator()
            