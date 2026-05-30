import math
import sys

def print_menu():
    print("\n--- Scientific Calculator ---")
    print("Available operations:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Sine (sin) [input in radians]")
    print("6. Cosine (cos) [input in radians]")
    print("7. Tangent (tan) [input in radians]")
    print("8. Degrees to Radians")
    print("9. Radians to Degrees")
    print("10. Square Root (sqrt)")
    print("11. Power (^)")
    print("12. Logarithm (log)")
    print("13. Natural Logarithm (ln)")
    print("14. Value of Pi (π)")
    print("15. Value of e")
    print("0. Exit")
    print("----------------------------")

def main():
    print("Welcome to the Python Scientific Calculator!")
    while True:
        print_menu()
        choice = input("Select operation (0-15): ").strip()
        
        if choice == '0':
            print("Exiting scientific calculator. Goodbye!")
            sys.exit()
            
        # Binary operations
        if choice in ['1', '2', '3', '4', '11']:
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
                
                if choice == '1':
                    print(f"Result: {num1} + {num2} = {num1 + num2}")
                elif choice == '2':
                    print(f"Result: {num1} - {num2} = {num1 - num2}")
                elif choice == '3':
                    print(f"Result: {num1} * {num2} = {num1 * num2}")
                elif choice == '4':
                    if num2 == 0:
                        print("Error: Division by zero is undefined!")
                    else:
                        print(f"Result: {num1} / {num2} = {num1 / num2}")
                elif choice == '11':
                    print(f"Result: {num1} ^ {num2} = {math.pow(num1, num2)}")
            except ValueError:
                print("Error: Invalid input. Please enter numeric values.")
                
        # Unary operations
        elif choice in ['5', '6', '7', '8', '9', '10', '12', '13']:
            try:
                num = float(input("Enter number: "))
                
                if choice == '5':
                    print(f"Result: sin({num}) = {math.sin(num)}")
                elif choice == '6':
                    print(f"Result: cos({num}) = {math.cos(num)}")
                elif choice == '7':
                    print(f"Result: tan({num}) = {math.tan(num)}")
                elif choice == '8':
                    print(f"Result: {num} degrees = {math.radians(num)} radians")
                elif choice == '9':
                    print(f"Result: {num} radians = {math.degrees(num)} degrees")
                elif choice == '10':
                    if num < 0:
                        print("Error: Cannot calculate square root of a negative number in real numbers!")
                    else:
                        print(f"Result: sqrt({num}) = {math.sqrt(num)}")
                elif choice == '12':
                    if num <= 0:
                        print("Error: Logarithm is only defined for positive numbers!")
                    else:
                        base = input("Enter base (press Enter for default base 10): ").strip()
                        if base == "":
                            print(f"Result: log10({num}) = {math.log10(num)}")
                        else:
                            base = float(base)
                            if base <= 0 or base == 1:
                                print("Error: Logarithm base must be positive and not equal to 1!")
                            else:
                                print(f"Result: log_base_{base}({num}) = {math.log(num, base)}")
                elif choice == '13':
                    if num <= 0:
                        print("Error: Natural logarithm is only defined for positive numbers!")
                    else:
                        print(f"Result: ln({num}) = {math.log(num)}")
            except ValueError:
                print("Error: Invalid input. Please enter numeric values.")
                
        # Constants
        elif choice == '14':
            print(f"Value of Pi (π): {math.pi}")
            
        elif choice == '15':
            print(f"Value of Euler's number (e): {math.e}")
            
        else:
            print("Invalid selection. Please enter a number between 0 and 15.")

if __name__ == "__main__":
    main()
